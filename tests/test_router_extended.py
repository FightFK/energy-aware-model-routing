from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from scripts.run_router_experiment import ordered_queries
from src.utils.io import sha256, write_json


ROOT = Path(__file__).parents[1]


class ExtendedRouterTests(unittest.TestCase):
    def test_fresh_400_question_manifest(self):
        old = json.loads((ROOT / "data/manifests/queries.json").read_text())
        fresh = json.loads((ROOT / "data/manifests/router_eval_400_20261030.json").read_text())
        self.assertEqual(fresh["checksum"], sha256({k: v for k, v in fresh.items() if k != "checksum"}))
        self.assertEqual(Counter(q["dataset"] for q in fresh["queries"]),
                         {"squad_v2": 400, "mbpp": 400, "gsm8k": 400})
        self.assertEqual(Counter(q["answerable"] for q in fresh["queries"] if q["dataset"] == "squad_v2"),
                         {True: 200, False: 200})
        old_ids = {q["query_id"] for q in old["queries"]}
        fresh_ids = {q["query_id"] for q in fresh["queries"]}
        self.assertEqual(len(fresh_ids), 1200)
        self.assertFalse(old_ids & fresh_ids)

    def test_query_order_repeats_with_same_seed(self):
        rows = [{"query_id": str(i)} for i in range(12)]
        self.assertEqual(ordered_queries(rows, 42, 1), ordered_queries(rows, 42, 1))
        self.assertNotEqual(ordered_queries(rows, 42, 1), ordered_queries(rows, 42, 2))

    def test_quality_evaluation_can_resume_without_duplicate_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = root / "manifest.json"
            results = root / "results.jsonl"
            output = root / "evaluated.jsonl"
            write_json(manifest, {"queries": [{"dataset": "squad_v2", "query_id": "q1",
                                                "references": ["Paris"], "answerable": True}]})
            results.write_text(json.dumps({"dataset": "squad_v2", "query_id": "q1",
                                           "repetition": 1, "scenario": "small", "response": "Paris"}) + "\n")
            command = [sys.executable, str(ROOT / "scripts/evaluate_results.py"),
                       str(results), "--manifest", str(manifest), "--output", str(output)]
            subprocess.run(command, cwd=ROOT, check=True, capture_output=True)
            subprocess.run(command, cwd=ROOT, check=True, capture_output=True)
            self.assertEqual(len(output.read_text().splitlines()), 1)


if __name__ == "__main__":
    unittest.main()
