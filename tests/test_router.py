from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import yaml

from src.router.policy import decide, infer_task
from src.router.replay import _cost, _summarize, split_ids
from src.router.residency import acquire_router_lock, plan_unloads, unload_models, verify_single_resident
from scripts.benchmark_router_overhead import summarize_pairs


ROOT = Path(__file__).parents[1]
CONFIG = yaml.safe_load((ROOT / "configs/router.yaml").read_text())


class RouterTests(unittest.TestCase):
    def test_task_detection_prioritizes_code_over_math_words(self):
        prompt = "Write executable Python code.\n\nTask:\nWrite a function to calculate electricity bill."
        self.assertEqual(infer_task(prompt), "code_generation")
        self.assertEqual(decide(prompt, CONFIG).model_key, "medium")

    def test_qa_and_math_rules_use_only_prompt_features(self):
        short_qa = "Context:\nSmall passage.\nQuestion:\nWhat happened?"
        long_qa = "Context:\n" + "word " * 150 + "\nQuestion:\nWhat happened?"
        self.assertEqual(decide(short_qa, CONFIG).model_key, "small")
        self.assertEqual(decide(long_qa, CONFIG).model_key, "large")
        self.assertEqual(decide("How many apples are 2 plus 3?", CONFIG).model_key, "medium")
        self.assertEqual(decide("How many apples are 2 plus 3 plus 4 plus 5?", CONFIG).model_key, "large")

    def test_split_keeps_repetitions_together_and_is_reproducible(self):
        manifest = {"queries": [
            {"dataset": dataset, "query_id": f"{dataset}_{i}"}
            for dataset in ("squad_v2", "gsm8k", "mbpp") for i in range(10)
        ]}
        a = split_ids(manifest, 42, .7)
        self.assertEqual(a, split_ids(manifest, 42, .7))
        for dataset in ("squad_v2", "gsm8k", "mbpp"):
            self.assertEqual(sum(a[f"{dataset}_{i}"] == "development" for i in range(10)), 7)

    def test_energy_scope_and_query_level_denominator(self):
        sample = {"dataset": "gsm8k", "query_id": "gsm8k_1", "quality":
            {"numeric_correct": True, "extraction_success": True}, "latency_s": 2.0,
            "active_hardware_measurement": {"cpu_package_energy_j": 10.0, "gpu_device_energy_j": 20.0}}
        self.assertEqual(_cost(sample)["cpu_package_plus_gpu_device_energy_j"], 30.0)
        summary = _summarize([sample, {**sample, "latency_s": 4.0}])
        self.assertEqual(summary["unique_queries"], 1)
        self.assertEqual(summary["requests"], 2)
        self.assertEqual(summary["latency_s"]["mean"], 3.0)
        missing = {**sample, "active_hardware_measurement": {"cpu_package_energy_j": 10.0}}
        self.assertIsNone(_cost(missing)["cpu_package_plus_gpu_device_energy_j"])

    def test_paired_overhead_uses_routed_minus_direct(self):
        rows = [
            {"pair": 1, "path": "direct", "decision_s": 0.0, "http_latency_s": 2.0,
             "user_path_s": 2.0, "cpu_package_plus_gpu_device_energy_j": 20.0, "response": "x"},
            {"pair": 1, "path": "routed", "decision_s": .01, "http_latency_s": 2.1,
             "user_path_s": 2.11, "cpu_package_plus_gpu_device_energy_j": 21.0, "response": "x"},
        ]
        report = summarize_pairs(rows)
        self.assertEqual(report["complete_pairs"], 1)
        self.assertEqual(report["response_equal_pairs"], 1)
        self.assertEqual(report["warm_pairs"], 0)
        self.assertAlmostEqual(report["routed_minus_direct_user_path_s"]["mean"], .11)
        self.assertEqual(report["routed_minus_direct_cpu_package_plus_gpu_device_energy_j"]["mean"], 1.0)

    def test_single_model_residency_plan_and_verification(self):
        managed = ["small", "medium", "large"]
        self.assertEqual(plan_unloads(["small", "medium"], "large", managed), ["small", "medium"])
        self.assertEqual(plan_unloads(["medium"], "medium", managed), [])
        with self.assertRaises(RuntimeError):
            plan_unloads(["foreign"], "large", managed)
        verify_single_resident([], "large", require_selected=False)
        verify_single_resident(["large"], "large", require_selected=True)
        with self.assertRaises(RuntimeError):
            verify_single_resident(["small", "large"], "large", require_selected=True)
        with self.assertRaises(RuntimeError):
            verify_single_resident([], "large", require_selected=True)

    def test_unload_uses_ollama_unload_request_only(self):
        class Response:
            def raise_for_status(self):
                pass

        class Session:
            calls = []

            def post(self, url, **kwargs):
                self.calls.append((url, kwargs))
                return Response()

        session = Session()
        unload_models("http://127.0.0.1:11434", ["small"], 3, session)
        self.assertEqual(session.calls, [("http://127.0.0.1:11434/api/generate",
                                          {"json": {"model": "small", "keep_alive": 0, "stream": False},
                                           "timeout": 3})])

    def test_router_lock_prevents_overlapping_runs(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "single_model.lock"
            first = acquire_router_lock(path)
            try:
                with self.assertRaisesRegex(RuntimeError, "another router request"):
                    acquire_router_lock(path)
            finally:
                first.close()
            second = acquire_router_lock(path)
            second.close()


if __name__ == "__main__":
    unittest.main()
