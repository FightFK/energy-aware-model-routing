"""Prepare 300 new, disjoint questions for the router's live evaluation."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from datasets import load_dataset
from huggingface_hub import HfApi

from src.datasets import gsm8k, mbpp, squad
from src.utils.io import sha256, write_json

ROOT = Path(__file__).parents[1]


def select_disjoint(dataset, prepare, old_ids: set[str], seed: int, count: int,
                    *, balanced: bool = False):
    selected = []
    seen = set(old_ids)
    counts = {True: 0, False: 0}
    source_revision = None
    for offset in range(100):
        candidates, source_revision = prepare(dataset, seed + offset)
        for query in candidates:
            if query["query_id"] in seen:
                continue
            if balanced and counts[query["answerable"]] >= count // 2:
                continue
            selected.append(query)
            seen.add(query["query_id"])
            if balanced:
                counts[query["answerable"]] += 1
            if len(selected) == count:
                return selected, source_revision
    raise RuntimeError(f"could only sample {len(selected)} disjoint questions")


def build_manifest(old: dict, datasets: dict, seed: int, count: int,
                   dataset_revisions: dict[str, str]) -> dict:
    old_ids = {q["query_id"] for q in old["queries"]}
    all_rows = []
    versions = {}
    for name, prepare, balanced in (("squad_v2", squad.prepare, True),
                                    ("mbpp", mbpp.prepare, False),
                                    ("gsm8k", gsm8k.prepare, False)):
        rows, versions[name] = select_disjoint(datasets[name], prepare, old_ids,
                                              seed, count, balanced=balanced)
        all_rows.extend(rows)
    if len(all_rows) != 3 * count or len({q["query_id"] for q in all_rows}) != 3 * count:
        raise RuntimeError(f"router evaluation manifest must have {3 * count} unique queries")
    manifest = {"purpose": "fresh_router_evaluation", "seed": seed,
                "excluded_manifest_checksum": old["checksum"],
                "dataset_revisions": dataset_revisions, "dataset_versions": versions,
                "dataset_fingerprints": {name: getattr(dataset, "_fingerprint", None)
                                         for name, dataset in datasets.items()},
                "queries": all_rows}
    manifest["checksum"] = sha256(manifest)
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=ROOT / "data/manifests/router_eval_400_20261030.json")
    parser.add_argument("--seed", type=int, default=20261030)
    parser.add_argument("--count-per-dataset", type=int, default=400)
    args = parser.parse_args()
    if args.count_per_dataset < 1 or args.count_per_dataset % 2:
        parser.error("count-per-dataset must be a positive even number for balanced SQuAD")
    if args.output.exists():
        parser.error(f"manifest already exists; refusing to overwrite: {args.output}")
    old = json.loads((ROOT / "data/manifests/queries.json").read_text())
    sources = {"squad_v2": "rajpurkar/squad_v2",
               "mbpp": "google-research-datasets/mbpp", "gsm8k": "openai/gsm8k"}
    api = HfApi()
    revisions = {name: api.dataset_info(source).sha for name, source in sources.items()}
    datasets = {
        "squad_v2": load_dataset(sources["squad_v2"], split="validation", revision=revisions["squad_v2"]),
        "mbpp": load_dataset(sources["mbpp"], split="test", revision=revisions["mbpp"]),
        "gsm8k": load_dataset(sources["gsm8k"], "main", split="test", revision=revisions["gsm8k"]),
    }
    manifest = build_manifest(old, datasets, args.seed, args.count_per_dataset, revisions)
    write_json(args.output, manifest)
    print(args.output, manifest["checksum"], "queries", len(manifest["queries"]))


if __name__ == "__main__":
    main()
