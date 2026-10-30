"""Paired warm-model benchmark of a routed request versus a direct request.

This isolates rule evaluation from model load. A separate mixed-model pilot is
needed to measure routing-induced switching and cache effects.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
import time
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
import yaml

from src.inference.ollama_client import OllamaClient
from src.measurement.active_meter import ActiveMeter
from src.router.policy import decide
from src.router.residency import acquire_router_lock, loaded_models, plan_unloads, unload_models, verify_single_resident
from src.utils.io import write_json

ROOT = Path(__file__).parents[1]


def _mean(values: list[float]) -> float | None:
    return statistics.mean(values) if values else None


def summarize_pairs(rows: list[dict]) -> dict:
    paired = {}
    for row in rows:
        paired.setdefault(row["pair"], {})[row["path"]] = row
    complete = [v for v in paired.values() if "routed" in v and "direct" in v]
    def difference(field: str) -> list[float]:
        return [v["routed"][field] - v["direct"][field] for v in complete
                if v["routed"].get(field) is not None and v["direct"].get(field) is not None]
    result = {"complete_pairs": len(complete), "response_equal_pairs": sum(v["routed"]["response"] == v["direct"]["response"] for v in complete),
              "warm_pairs": sum(all(v[path].get("ollama_load_s") is not None
                                    and v[path]["ollama_load_s"] < .1
                                    for path in ("routed", "direct")) for v in complete)}
    for field in ("decision_s", "http_latency_s", "user_path_s", "cpu_package_plus_gpu_device_energy_j"):
        values = difference(field)
        result[f"routed_minus_direct_{field}"] = {"n": len(values), "mean": _mean(values),
            "median": statistics.median(values) if values else None,
            "std": statistics.stdev(values) if len(values) > 1 else None,
            "min": min(values) if values else None,
            "max": max(values) if values else None}
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "configs/router.yaml")
    parser.add_argument("--query-id", required=True)
    parser.add_argument("--pairs", type=int, default=3)
    parser.add_argument("--decision-iterations", type=int, default=1000)
    parser.add_argument("--no-energy", action="store_true")
    args = parser.parse_args()
    if args.pairs < 1 or args.decision_iterations < 1:
        parser.error("pairs and decision-iterations must be positive")
    config = yaml.safe_load(args.config.read_text())
    if config.get("residency_policy") != "single_model":
        parser.error("benchmark requires residency_policy: single_model")
    router_lock = acquire_router_lock(ROOT / "results/router/single_model.lock")
    manifest = json.loads((ROOT / "data/manifests/queries.json").read_text())
    query = next((q for q in manifest["queries"] if q["query_id"] == args.query_id), None)
    if query is None:
        parser.error(f"unknown query ID: {args.query_id}")
    prompt = query["prompt"]
    task = query["dataset"]
    selected = decide(prompt, config, task)
    client = OllamaClient(config["ollama_url"], selected.model, config["timeout_s"])
    client.health()
    client.ensure_model()
    existing = loaded_models(config["ollama_url"], config["timeout_s"])
    unload_models(config["ollama_url"], plan_unloads(existing, selected.model, config["models"].values()),
                  config["timeout_s"])
    verify_single_resident(loaded_models(config["ollama_url"], config["timeout_s"]),
                           selected.model, require_selected=False)
    options = {k: config["inference"][k] for k in ("temperature", "num_ctx", "num_predict", "seed")}
    client.warmup({**options, "num_predict": 8})
    verify_single_resident(loaded_models(config["ollama_url"], config["timeout_s"]),
                           selected.model, require_selected=True)
    run_id = time.strftime("%Y%m%dT%H%M%S") + "_" + uuid.uuid4().hex[:8]
    run_dir = ROOT / "results/router/overhead" / run_id
    rows = []
    for pair in range(1, args.pairs + 1):
        # AB/BA ordering reduces systematic bias from cache and thermal drift.
        order = ("routed", "direct") if pair % 2 else ("direct", "routed")
        for path in order:
            decision_s = 0.0
            if path == "routed":
                t0 = time.perf_counter_ns()
                current = decide(prompt, config, task)
                decision_s = (time.perf_counter_ns() - t0) / 1e9
                if current.model != selected.model:
                    raise RuntimeError("router decision changed during a pair")
            meter = None
            if not args.no_energy:
                meter = ActiveMeter(run_dir / f"pair_{pair:02d}" / path, config["measurement"]["gpu_interval_ms"])
                meter.start()
            begin_ns = time.perf_counter_ns()
            try:
                result = client.chat(prompt, options, config["inference"]["think"],
                                     config["inference"]["keep_alive"], retries=0)
            finally:
                end_ns = time.perf_counter_ns()
                energy = meter.stop() if meter else None
            http_s = (end_ns - begin_ns) / 1e9
            cpu_j = energy.cpu_package_energy_j if energy else None
            gpu_j = energy.gpu_device_energy_j if energy else None
            rows.append({"pair": pair, "path": path, "model": selected.model,
                "decision_s": decision_s, "http_latency_s": http_s,
                "user_path_s": decision_s + http_s,
                "ollama_total_s": result.total_duration_s,
                "ollama_load_s": result.load_duration_s,
                "cpu_package_energy_j": cpu_j, "gpu_device_energy_j": gpu_j,
                "cpu_package_plus_gpu_device_energy_j": cpu_j + gpu_j if cpu_j is not None and gpu_j is not None else None,
                "response": result.response,
                "measurement_status": energy.status if energy else "not_requested"})
    decision_times = []
    for _ in range(args.decision_iterations):
        t0 = time.perf_counter_ns()
        decide(prompt, config, task)
        decision_times.append((time.perf_counter_ns() - t0) / 1e9)
    report = {"run_id": run_id, "query_id": args.query_id, "model": selected.model,
        "scope": "warm model, one fixed prompt and model, alternating routed/direct requests; monitoring setup excluded from user_path_s",
        "caveat": "Small paired pilot; GPU samples and background package activity add uncertainty. Decision energy is below this meter's reliable resolution. Model switching is measured separately.",
        "decision_microbenchmark": {"iterations": len(decision_times), "median_s": statistics.median(decision_times),
            "p95_s": sorted(decision_times)[int(.95 * (len(decision_times) - 1))]},
        "summary": summarize_pairs(rows), "observations": rows}
    write_json(run_dir / "report.json", report)
    print(json.dumps({k: report[k] for k in ("run_id", "query_id", "model", "decision_microbenchmark", "summary")}, indent=2))
    print("saved:", run_dir / "report.json")
    router_lock.close()


if __name__ == "__main__":
    main()
