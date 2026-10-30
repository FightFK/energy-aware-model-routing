"""Summarize the four-scenario, fresh-question router evaluation."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from scripts.summarize_router_experiment import summarize
from src.utils.io import read_jsonl, write_json


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path)
    args = parser.parse_args()
    run_dir = args.run_dir.resolve()
    metadata = json.loads((run_dir / "metadata.json").read_text())
    status = json.loads((run_dir / "status.json").read_text())
    scenarios = ["small", "medium", "large", "router"]
    if metadata["scenarios"] != scenarios or status["state"] != "complete" or status["failed"]:
        parser.error("four-scenario experiment is incomplete or has failures")
    rows = {scenario: read_jsonl(run_dir / f"evaluated_{scenario}.jsonl")
            for scenario in scenarios}
    expected = {(row["query_id"], row["repetition"]) for row in rows["router"]}
    if len(expected) != len(rows["router"]):
        parser.error("router evaluation contains duplicate query/repetition records")
    for scenario, values in rows.items():
        if {(row["query_id"], row["repetition"]) for row in values} != expected or len(values) != len(expected):
            parser.error(f"scenario {scenario} does not cover the same questions")
        if any(row.get("error") or row["loaded_models_after"] != [row["model"]] for row in values):
            parser.error(f"scenario {scenario} has errors or multiple resident models")
    report = {"run_id": metadata["run_id"], "manifest_checksum": metadata["manifest_checksum"],
              "scenario_order": scenarios, "questions_per_scenario": len(expected),
              "scope": "fresh questions disjoint from profiling; each scenario uses the same randomized query order",
              "energy_scope": "CPU system package RAPL plus whole NVIDIA GPU; partial hardware total, RAM unavailable; not process energy",
              "caveat": "One sequential phase per scenario; phase order is fixed and hardware/time drift can affect comparisons. Model-load energy is included in request windows; quality evaluation is outside those windows.",
              "scenarios": {scenario: summarize(values, routed=True) for scenario, values in rows.items()}}
    output = run_dir / "comparison_summary.json"
    write_json(output, report)
    print(output)


if __name__ == "__main__":
    main()
