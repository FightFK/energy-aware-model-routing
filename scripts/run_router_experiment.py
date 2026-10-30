"""Run the live single-model router over the original 300-question manifest.

Each query is checkpointed immediately. Quality evaluation starts only after
all inference and energy windows have closed.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
import yaml

from src.utils.io import append_jsonl, canonical_json, read_jsonl, sha256, write_json

ROOT = Path(__file__).parents[1]


def ordered_queries(queries: list[dict], seed: int, repetition: int) -> list[dict]:
    ordered = list(queries)
    random.Random(seed + repetition).shuffle(ordered)
    return ordered


def status_file(run_dir: Path, *, state: str, planned: int, rows: list[dict],
                phase: str | None = None, error: str | None = None) -> None:
    write_json(run_dir / "status.json", {
        "state": state, "updated_at": datetime.now(timezone.utc).isoformat(),
        "planned": planned, "completed": len(rows),
        "successful": sum(row.get("error") is None for row in rows),
        "failed": sum(row.get("error") is not None for row in rows),
        "by_dataset": dict(Counter(row["dataset"] for row in rows)),
        "by_scenario": dict(Counter(row["scenario"] for row in rows)),
        "phase": phase,
        "error": error,
    })


def run_one(query: dict, repetition: int, position: int, run_id: str,
            manifest_checksum: str, scenario: str, manifest_path: Path,
            config_path: Path) -> dict:
    start = datetime.now(timezone.utc).isoformat()
    cmd = [sys.executable, str(ROOT / "scripts/model_router.py"),
           "--config", str(config_path), "--manifest", str(manifest_path),
           "chat", "--query-id", query["query_id"]]
    if scenario != "router":
        cmd += ["--force-model-key", scenario]
    process = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    saved = re.search(r"^saved: (.+/result\.json)$", process.stdout, re.M)
    live_path = Path(saved.group(1)) if saved else None
    live = json.loads(live_path.read_text()) if live_path and live_path.exists() else {}
    error = live.get("error") or (f"router exit {process.returncode}: {process.stderr[-2000:]}"
                                   if process.returncode else None)
    if not live and error is None:
        error = "router exited without saving a live result"
    return {
        "run_id": run_id, "experiment_id": run_id,
        "scenario": scenario, "manifest_checksum": manifest_checksum, "dataset": query["dataset"],
        "query_id": query["query_id"], "repetition": repetition,
        "query_order": position, "started_at": start,
        "finished_at": datetime.now(timezone.utc).isoformat(),
        "model": (live.get("decision") or {}).get("model"),
        "decision": live.get("decision"), "response": live.get("response"),
        "latency_s": live.get("latency_s"),
        "prompt_tokens": live.get("prompt_tokens"),
        "output_tokens": live.get("output_tokens"),
        "ollama_load_duration_s": live.get("ollama_load_duration_s"),
        "ollama_total_duration_s": live.get("ollama_total_duration_s"),
        "loaded_models_before": live.get("loaded_models_before"),
        "loaded_models_after": live.get("loaded_models_after"),
        "unloaded_models": live.get("unloaded_models"),
        "timing_breakdown": live.get("timing_breakdown"),
        "active_hardware_measurement": live.get("measurement"),
        "raw_live_result": str(live_path) if live_path else None,
        "error": error,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--config", type=Path, default=ROOT / "configs/router.yaml")
    parser.add_argument("--manifest", type=Path, default=ROOT / "data/manifests/queries.json")
    parser.add_argument("--repetitions", type=int, default=1)
    parser.add_argument("--scenarios", nargs="+", choices=["small", "medium", "large", "router"],
                        default=["router"], help="run in the exact order listed")
    parser.add_argument("--limit", type=int, default=None, help="small smoke test only")
    args = parser.parse_args()
    if args.repetitions < 1 or (args.limit is not None and args.limit < 1):
        parser.error("repetitions and limit must be positive")
    if len(set(args.scenarios)) != len(args.scenarios):
        parser.error("scenarios must not repeat")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.run_id):
        parser.error("run-id may contain only letters, numbers, underscore, and hyphen")
    cfg = yaml.safe_load(args.config.read_text())
    if cfg.get("residency_policy") != "single_model":
        parser.error("router must use single_model residency")
    manifest = json.loads(args.manifest.read_text())
    if manifest.get("checksum") != sha256({k: v for k, v in manifest.items() if k != "checksum"}):
        parser.error("manifest checksum mismatch")
    if len({q["query_id"] for q in manifest["queries"]}) != len(manifest["queries"]):
        parser.error("manifest contains duplicate query IDs")
    queries = manifest["queries"][:args.limit] if args.limit else manifest["queries"]
    run_dir = ROOT / "results/router/experiments" / args.run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    results_path = run_dir / "results.jsonl"
    metadata_path = run_dir / "metadata.json"
    metadata = {"run_id": args.run_id, "manifest": str(args.manifest.resolve()),
                "manifest_checksum": manifest["checksum"], "config_checksum": sha256(cfg),
                "config": cfg, "repetitions": args.repetitions, "limit": args.limit,
                "scenarios": args.scenarios,
                "planned": len(queries) * args.repetitions * len(args.scenarios),
                "scope": ("fresh held-out evaluation" if manifest.get("purpose") == "fresh_router_evaluation"
                          else "live inference on original profiling questions; diagnostic only")}
    if metadata_path.exists():
        if json.loads(metadata_path.read_text()) != metadata:
            parser.error("existing run metadata differs; use another run-id")
    else:
        write_json(metadata_path, metadata)
    rows = read_jsonl(results_path)
    done = {(row.get("scenario", "router"), row["query_id"], row["repetition"]) for row in rows}
    if len(done) != len(rows):
        parser.error("duplicate checkpoint entries")
    planned = metadata["planned"]
    status_file(run_dir, state="running", planned=planned, rows=rows)
    try:
        consecutive_failures = 0
        for scenario in args.scenarios:
            for repetition in range(1, args.repetitions + 1):
                for position, query in enumerate(ordered_queries(queries, cfg["seed"], repetition), 1):
                    if (scenario, query["query_id"], repetition) in done:
                        continue
                    record = run_one(query, repetition, position, args.run_id,
                                     manifest["checksum"], scenario,
                                     args.manifest.resolve(), args.config.resolve())
                    append_jsonl(results_path, record)
                    rows.append(record)
                    done.add((scenario, query["query_id"], repetition))
                    status_file(run_dir, state="running", planned=planned, rows=rows, phase=scenario)
                    print(f"{len(rows)}/{planned} {scenario} {query['dataset']} {query['query_id']} "
                          f"{record['model']} error={record['error']}", flush=True)
                    consecutive_failures = consecutive_failures + 1 if record["error"] else 0
                    if consecutive_failures >= 3:
                        raise RuntimeError("three consecutive inference requests failed; stopping the run")
            status_file(run_dir, state="phase_complete", planned=planned, rows=rows, phase=scenario)
        status_file(run_dir, state="inference_complete", planned=planned, rows=rows)
        for scenario in args.scenarios:
            successful = [row for row in rows if row["scenario"] == scenario and row["error"] is None]
            if not successful:
                continue
            filtered = run_dir / f"successful_{scenario}.jsonl"
            if len(read_jsonl(filtered)) != len(successful):
                temporary = filtered.with_suffix(".jsonl.tmp")
                with temporary.open("w", encoding="utf-8") as stream:
                    for row in successful:
                        stream.write(canonical_json(row) + "\n")
                temporary.replace(filtered)
            evaluated = run_dir / f"evaluated_{scenario}.jsonl"
            if len(read_jsonl(evaluated)) != len(successful):
                status_file(run_dir, state="evaluating", planned=planned, rows=rows, phase=scenario)
                subprocess.run([sys.executable, str(ROOT / "scripts/evaluate_results.py"),
                                str(filtered), "--manifest", str(args.manifest),
                                "--output", str(evaluated)], cwd=ROOT, check=True)
            if len(read_jsonl(evaluated)) != len(successful):
                raise RuntimeError(f"quality evaluation incomplete for {scenario}")
        final_state = "complete" if not any(row["error"] for row in rows) else "complete_with_errors"
        status_file(run_dir, state=final_state, planned=planned, rows=rows)
        if final_state == "complete" and args.scenarios == ["small", "medium", "large", "router"]:
            subprocess.run([sys.executable, str(ROOT / "scripts/summarize_extended_eval.py"),
                            str(run_dir)], cwd=ROOT, check=True)
        if final_state == "complete":
            (run_dir / "completed.marker").write_text("complete\n")
    except Exception as exc:
        status_file(run_dir, state="failed", planned=planned, rows=rows, error=repr(exc))
        raise
    print("saved:", results_path, flush=True)


if __name__ == "__main__":
    main()
