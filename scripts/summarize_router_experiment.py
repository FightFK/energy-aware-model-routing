"""Summarize a completed live router run and its same-query fixed profiles."""
from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from src.utils.io import read_jsonl, write_json

ROOT = Path(__file__).parents[1]


def numbers(values):
    valid = sorted(float(x) for x in values if isinstance(x, (int, float)) and math.isfinite(x))
    return {"n": len(valid), "mean": statistics.mean(valid) if valid else None,
            "median": statistics.median(valid) if valid else None,
            "p95": valid[math.ceil(.95 * len(valid)) - 1] if valid else None,
            "sum": sum(valid) if valid else None}


def quality(dataset: str, rows: list[dict]) -> dict:
    if dataset == "squad_v2":
        return {key: numbers(r["quality"][key] for r in rows)["mean"]
                for key in ("exact_match", "f1", "no_answer_correct")}
    if dataset == "gsm8k":
        return {key: numbers(float(r["quality"][key]) for r in rows)["mean"]
                for key in ("numeric_correct", "extraction_success")}
    return {"pass_at_1": numbers(float(r["quality"]["status"] == "passed") for r in rows)["mean"],
            "statuses": dict(Counter(r["quality"]["status"] for r in rows))}


def energy(row: dict, component: str) -> float | None:
    measurement = row.get("active_hardware_measurement") or {}
    value = measurement.get(component)
    return value if isinstance(value, (int, float)) and math.isfinite(value) and value >= 0 else None


def both_energy(row: dict) -> float | None:
    cpu = energy(row, "cpu_package_energy_j")
    gpu = energy(row, "gpu_device_energy_j")
    return cpu + gpu if cpu is not None and gpu is not None else None


def summarize(rows: list[dict], *, routed: bool) -> dict:
    report = {"requests": len(rows), "unique_queries": len({r["query_id"] for r in rows}),
              "quality": {dataset: quality(dataset, [r for r in rows if r["dataset"] == dataset])
                          for dataset in ("squad_v2", "mbpp", "gsm8k")},
              "by_dataset": {}}
    for dataset in ("all", "squad_v2", "mbpp", "gsm8k"):
        group = rows if dataset == "all" else [r for r in rows if r["dataset"] == dataset]
        data = {"requests": len(group), "latency_s": numbers(r.get("latency_s") for r in group),
                "cpu_package_energy_j": numbers(energy(r, "cpu_package_energy_j") for r in group),
                "gpu_device_energy_j": numbers(energy(r, "gpu_device_energy_j") for r in group),
                "cpu_package_plus_gpu_device_j": numbers(both_energy(r) for r in group)}
        if routed:
            data.update({
                "model_counts": dict(Counter(r["model"] for r in group)),
                "switches": sum(bool(r.get("unloaded_models")) for r in group),
                "model_loads_over_0_1s": sum((r.get("ollama_load_duration_s") or 0) > .1 for r in group),
                "decision_s": numbers((r.get("timing_breakdown") or {}).get("decision_s") for r in group),
                "unload_s": numbers((r.get("timing_breakdown") or {}).get("switch_unload_s") for r in group),
                "load_s": numbers(r.get("ollama_load_duration_s") for r in group),
                "route_path_with_unload_s": numbers((r.get("timing_breakdown") or {}).get("minimal_route_path_with_unload_s") for r in group),
                "single_resident_valid": sum(r.get("loaded_models_after") == [r["model"]] for r in group),
                "measurement_statuses": dict(Counter((r.get("active_hardware_measurement") or {}).get("status") for r in group)),
            })
        report["by_dataset"][dataset] = data
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path)
    args = parser.parse_args()
    run_dir = args.run_dir.resolve()
    metadata = json.loads((run_dir / "metadata.json").read_text())
    status = json.loads((run_dir / "status.json").read_text())
    if status["state"] != "complete" or status["completed"] != status["planned"]:
        parser.error("run is not complete")
    routed = read_jsonl(run_dir / "evaluated.jsonl")
    if len(routed) != status["planned"] or any(r.get("error") for r in routed):
        parser.error("evaluated rows are missing or contain inference errors")
    config = metadata["config"]
    fixed = {}
    for key, run_id in config["profiles"].items():
        rows = read_jsonl(ROOT / "results/evaluations" / run_id / "evaluated_fixed.jsonl")
        if len(rows) != 900:
            parser.error(f"fixed profile {run_id} is incomplete")
        fixed[key] = rows
    selected = {config["models"][key]: {(r["query_id"], r["repetition"]): r for r in rows}
                for key, rows in fixed.items()}
    response_matches = sum(r["response"] == selected[r["model"]][(r["query_id"], 1)]["response"] for r in routed)
    report = {"run_id": metadata["run_id"], "manifest_checksum": metadata["manifest_checksum"],
              "scope": metadata["scope"],
              "energy_scope": "CPU system package RAPL plus whole NVIDIA GPU; partial hardware total, RAM unavailable; not process energy",
              "comparison_caveat": "Live router has one repetition with switching; fixed profiles have three warm repetitions from earlier runs. Questions are the same and were used to choose rules, so this is diagnostic, not an unbiased final test.",
              "router": summarize(routed, routed=True),
              "fixed_profiles": {key: summarize(rows, routed=False) for key, rows in fixed.items()},
              "response_matches_selected_profile_rep1": response_matches}
    output = run_dir / "comparison_summary.json"
    write_json(output, report)
    print(output)


if __name__ == "__main__":
    main()
