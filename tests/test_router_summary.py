import unittest

from scripts.summarize_router_experiment import both_energy, numbers


class RouterSummaryTests(unittest.TestCase):
    def test_missing_component_does_not_become_zero(self):
        row = {"active_hardware_measurement": {"cpu_package_energy_j": 10.0}}
        self.assertIsNone(both_energy(row))
        row["active_hardware_measurement"]["gpu_device_energy_j"] = 5.0
        self.assertEqual(both_energy(row), 15.0)

    def test_summary_reports_valid_denominator_and_p95(self):
        result = numbers([1, 2, 3, 4, 100, None])
        self.assertEqual(result["n"], 5)
        self.assertEqual(result["p95"], 100)
        self.assertEqual(result["sum"], 110)


if __name__ == "__main__":
    unittest.main()
