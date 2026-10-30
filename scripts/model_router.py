"""Rule-based model selection, offline replay, and one live routed request."""
from __future__ import annotations

import argparse
import json
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
import yaml

from src.inference.ollama_client import OllamaClient
from src.measurement.active_meter import ActiveMeter
from src.router.policy import Decision, TASKS, decide, infer_task
from src.router.replay import replay
from src.router.residency import acquire_router_lock, loaded_models, plan_unloads, unload_models, verify_single_resident
from src.utils.io import sha256, write_json

ROOT = Path(__file__).parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "configs/router.yaml")
    parser.add_argument("--manifest", type=Path, default=ROOT / "data/manifests/queries.json")
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("replay", help="compare fixed rules with always using each model")
    for action in ("decide", "chat"):
        p = sub.add_parser(action)
        source = p.add_mutually_exclusive_group(required=True)
        source.add_argument("--prompt", help="question or complete prompt text")
        source.add_argument("--query-id", help="use a prompt from the immutable manifest")
        p.add_argument("--task", choices=["extractive_qa", "math_reasoning", "code_generation", "squad_v2", "gsm8k", "mbpp"],
                       help="task type; otherwise detected from the prompt")
        if action == "chat":
            p.add_argument("--force-model-key", choices=["small", "medium", "large"],
                           help="fixed-model baseline; bypass rule selection")
    args = parser.parse_args()
    config = yaml.safe_load(args.config.read_text())
    manifest = json.loads(args.manifest.read_text())
    if args.action == "replay":
        report = replay(config, manifest, ROOT)
        path = ROOT / "results/router/replay.json"
        write_json(path, report)
        print(path)
        for split_name, datasets in report["splits"].items():
            print(split_name)
            for dataset, info in datasets.items():
                selected = info["scenarios"]["router"]
                metric = {"squad_v2": "exact_match", "gsm8k": "numeric_accuracy", "mbpp": "pass_at_1"}[dataset]
                print(dataset, "routes", info["routes"],
                      "quality", round(selected[metric]["mean"], 3),
                      "latency_s", round(selected["latency_s"]["mean"], 3),
                      "cpu_plus_gpu_j", round(selected["cpu_package_plus_gpu_device_energy_j"]["mean"], 2))
        return
    query_id = args.query_id
    if query_id:
        query = next((q for q in manifest["queries"] if q["query_id"] == query_id), None)
        if query is None:
            parser.error(f"unknown query ID: {query_id}")
        prompt = query["prompt"]
    else:
        prompt = args.prompt
    task = args.task if args.task else (query["dataset"] if query_id else None)
    route_started_ns = time.perf_counter_ns()
    if args.action == "chat" and args.force_model_key:
        family = TASKS.get(task, task) if task else infer_task(prompt)
        key = args.force_model_key
        decision = Decision(family, key, config["models"][key], "fixed-model baseline", {})
    else:
        decision = decide(prompt, config, task)
    decision_ended_ns = time.perf_counter_ns()
    decision_s = (decision_ended_ns - route_started_ns) / 1e9
    if args.action == "decide":
        print(json.dumps({**decision.to_dict(), "decision_s": decision_s}, indent=2, ensure_ascii=False))
        return
    if config.get("residency_policy") != "single_model":
        raise ValueError("live routing requires residency_policy: single_model")
    router_lock = acquire_router_lock(ROOT / "results/router/single_model.lock")
    preflight_started_ns = time.perf_counter_ns()
    client = OllamaClient(config["ollama_url"], decision.model, config["timeout_s"])
    client.health()
    client.ensure_model()
    before = loaded_models(config["ollama_url"], config["timeout_s"])
    to_unload = plan_unloads(before, decision.model, config["models"].values())
    preflight_ended_ns = time.perf_counter_ns()
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "_" + uuid.uuid4().hex[:8]
    raw_dir = ROOT / "results/router/live" / run_id
    meter = ActiveMeter(raw_dir / "active_hardware", config["measurement"]["gpu_interval_ms"])
    meter_setup_started_ns = time.perf_counter_ns()
    meter.start()
    meter_setup_ended_ns = time.perf_counter_ns()
    started = None
    request_started_ns = None
    request_ended_ns = None
    after_unload = None
    result = None
    error = None
    unload_started_ns = time.perf_counter_ns()
    unload_ended_ns = None
    try:
        unload_models(config["ollama_url"], to_unload, config["timeout_s"])
        after_unload = loaded_models(config["ollama_url"], config["timeout_s"])
        verify_single_resident(after_unload, decision.model, require_selected=False)
        unload_ended_ns = time.perf_counter_ns()
        started = datetime.now(timezone.utc).isoformat()
        request_started_ns = time.perf_counter_ns()
        options = {k: config["inference"][k] for k in ("temperature", "num_ctx", "num_predict", "seed")}
        result = client.chat(prompt, options, config["inference"]["think"],
                             config["inference"]["keep_alive"], retries=0)
    except Exception as exc:
        error = repr(exc)
    finally:
        ended = datetime.now(timezone.utc).isoformat() if request_started_ns is not None else None
        request_ended_ns = time.perf_counter_ns() if request_started_ns is not None else None
    meter_finalize_started_ns = time.perf_counter_ns()
    energy = meter.stop()
    meter_finalize_ended_ns = time.perf_counter_ns()
    postflight_started_ns = time.perf_counter_ns()
    after = loaded_models(config["ollama_url"], config["timeout_s"])
    postflight_ended_ns = time.perf_counter_ns()
    if result is not None:
        try:
            verify_single_resident(after, decision.model, require_selected=True)
        except RuntimeError as exc:
            error = repr(exc)
    request_s = (request_ended_ns - request_started_ns) / 1e9 if request_started_ns is not None else None
    unload_s = (unload_ended_ns - unload_started_ns) / 1e9 if unload_ended_ns is not None else None
    load_s = result.load_duration_s if result else None
    ollama_total_s = result.total_duration_s if result else None
    timing = {
        "decision_s": decision_s,
        "preflight_health_model_residency_s": (preflight_ended_ns - preflight_started_ns) / 1e9,
        "measurement_setup_s": (meter_setup_ended_ns - meter_setup_started_ns) / 1e9,
        "switch_unload_s": unload_s,
        "request_wall_s": request_s,
        "ollama_load_s": load_s,
        "ollama_total_s": ollama_total_s,
        "ollama_after_load_s": max(0.0, ollama_total_s - load_s) if ollama_total_s is not None and load_s is not None else None,
        "http_minus_ollama_s": max(0.0, request_s - ollama_total_s) if ollama_total_s is not None and request_s is not None else None,
        "measurement_finalize_s": (meter_finalize_ended_ns - meter_finalize_started_ns) / 1e9,
        "postflight_residency_s": (postflight_ended_ns - postflight_started_ns) / 1e9,
        "observed_decision_to_response_s": (request_ended_ns - route_started_ns) / 1e9 if request_ended_ns is not None else None,
        "minimal_hot_route_path_s": decision_s + request_s if request_s is not None else None,
        "minimal_route_path_with_unload_s": decision_s + unload_s + request_s if unload_s is not None and request_s is not None else None,
    }
    record = {"run_id": run_id, "query_id": query_id, "prompt": prompt, "decision": decision.to_dict(),
              "policy_checksum": sha256(config["rules"]),
              "manifest_checksum": manifest["checksum"] if query_id else None,
              "residency_policy": "single_model", "unloaded_models": to_unload,
              "request_start": started, "request_end": ended, "loaded_models_before": before,
              "loaded_models_after_unload": after_unload,
              "loaded_models_after": after, "measurement": energy.to_dict(),
              "timing_breakdown": timing,
              "model_was_loaded_before": decision.model in before,
              "response": result.response if result else None,
              "latency_s": result.latency_s if result else None,
              "ollama_load_duration_s": result.load_duration_s if result else None,
              "ollama_total_duration_s": result.total_duration_s if result else None,
              "prompt_tokens": result.prompt_eval_count if result else None,
              "output_tokens": result.eval_count if result else None,
              "attempt": result.attempt if result else None,
              "error": error}
    write_json(raw_dir / "result.json", record)
    print(json.dumps(record, indent=2, ensure_ascii=False))
    print("saved:", raw_dir / "result.json")
    if error:
        raise SystemExit(1)
    router_lock.close()


if __name__ == "__main__":
    main()
