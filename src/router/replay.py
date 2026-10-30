"""Paired offline replay of fixed rules over the three measured profiles.

All three candidates were already run on the same queries. This diagnostic
replay excludes model switching and cannot replace a fresh final test set.
"""
from __future__ import annotations

import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from src.router.policy import decide
from src.utils.io import read_jsonl


def split_ids(manifest: dict[str, Any], seed: int, development_fraction: float) -> dict[str, str]:
    if not 0 < development_fraction < 1:
        raise ValueError("development_fraction must be between 0 and 1")
    by_dataset: dict[str, list[str]] = defaultdict(list)
    for query in manifest["queries"]:
        by_dataset[query["dataset"]].append(query["query_id"])
    result = {}
    for dataset, ids in sorted(by_dataset.items()):
        ordered = sorted(ids)
        random.Random(f"{seed}:{dataset}").shuffle(ordered)
        n_dev = round(len(ordered) * development_fraction)
        result.update({query_id: "development" if i < n_dev else "diagnostic_holdout" for i, query_id in enumerate(ordered)})
    return result


def _mean(values: list[float | None]) -> float | None:
    valid = [x for x in values if x is not None]
    return statistics.mean(valid) if valid else None


def _scores(dataset: str, quality: dict[str, Any]) -> dict[str, float | None]:
    if dataset == "squad_v2":
        return {"exact_match": float(quality["exact_match"]), "f1": float(quality["f1"]),
                "no_answer_correct": float(quality["no_answer_correct"])}
    if dataset == "gsm8k":
        return {"numeric_accuracy": float(quality["numeric_correct"]),
                "extraction_success": float(quality["extraction_success"])}
    if dataset == "mbpp":
        status = quality["status"]
        return {"pass_at_1": float(status == "passed"),
                "sandbox_valid": float(status not in {"pending", "sandbox_failure"})}
    raise ValueError(dataset)


def _cost(record: dict[str, Any]) -> dict[str, float | None]:
    active = record.get("active_hardware_measurement") or {}
    cpu = active.get("cpu_package_energy_j")
    gpu = active.get("gpu_device_energy_j")
    return {"latency_s": record.get("latency_s"), "cpu_package_energy_j": cpu,
            "gpu_device_energy_j": gpu,
            "cpu_package_plus_gpu_device_energy_j": cpu + gpu if cpu is not None and gpu is not None else None}


def _summarize(records: list[dict[str, Any]]) -> dict[str, Any]:
    # Aggregate repeats within each unique query first; three repetitions do
    # not create three independent questions for statistical reporting.
    by_id: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in records:
        by_id[r["query_id"]].append(r)
    query_rows = []
    for query_id, reps in by_id.items():
        scored = [{**_scores(r["dataset"], r["quality"]), **_cost(r)} for r in reps]
        query_rows.append({"query_id": query_id, **{k: _mean([x.get(k) for x in scored]) for k in scored[0]}})
    keys = [k for k in query_rows[0] if k != "query_id"] if query_rows else []
    return {"unique_queries": len(query_rows), "requests": len(records),
            **{k: {"mean": _mean([r[k] for r in query_rows]), "n": sum(r[k] is not None for r in query_rows)} for k in keys}}


def replay(config: dict[str, Any], manifest: dict[str, Any], root: Path) -> dict[str, Any]:
    profiles = {}
    for key, run_id in config["profiles"].items():
        path = root / "results" / "evaluations" / run_id / "evaluated_fixed.jsonl"
        rows = read_jsonl(path)
        if not rows:
            raise FileNotFoundError(f"missing evaluated profile: {path}")
        indexed = {(r["query_id"], r["repetition"]): r for r in rows}
        if len(indexed) != len(rows):
            raise ValueError(f"duplicate query/repetition in {path}")
        if any(r["model"] != config["models"][key] for r in rows):
            raise ValueError(f"model identity mismatch in {path}")
        profiles[key] = indexed
    expected = {(q["query_id"], rep) for q in manifest["queries"] for rep in (1, 2, 3)}
    for key, indexed in profiles.items():
        if set(indexed) != expected:
            raise ValueError(f"profile {key} does not cover the same 300 queries x 3 repetitions")
    split = split_ids(manifest, config["seed"], config["development_fraction"])
    selected = {}
    decisions = {}
    for query in manifest["queries"]:
        d = decide(query["prompt"], config)
        if d.task_family != {"squad_v2": "extractive_qa", "gsm8k": "math_reasoning", "mbpp": "code_generation"}[query["dataset"]]:
            raise ValueError(f"task detection failed for {query['query_id']}")
        decisions[query["query_id"]] = d
        selected[query["query_id"]] = d.model_key
    report: dict[str, Any] = {"manifest_checksum": manifest["checksum"], "policy": config["rules"],
        "caveat": "Retrospective diagnostic on previously profiled questions; no model-switch/load cost. A fresh final query set is required for unbiased router claims.",
        "split_counts": dict(Counter(split.values())), "splits": {}}
    for split_name in ("development", "diagnostic_holdout"):
        groups: dict[str, Any] = {}
        for dataset in ("squad_v2", "mbpp", "gsm8k"):
            query_ids = [q["query_id"] for q in manifest["queries"] if q["dataset"] == dataset and split[q["query_id"]] == split_name]
            routes = Counter(selected[qid] for qid in query_ids)
            scenarios = {}
            for scenario in ("router", *config["models"]):
                observations = []
                for qid in query_ids:
                    key = selected[qid] if scenario == "router" else scenario
                    observations.extend(profiles[key][(qid, rep)] for rep in (1, 2, 3))
                scenarios[scenario] = _summarize(observations)
            groups[dataset] = {"routes": dict(routes), "scenarios": scenarios}
        report["splits"][split_name] = groups
    return report
