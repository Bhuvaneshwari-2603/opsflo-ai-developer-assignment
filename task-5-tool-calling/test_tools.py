"""Offline tests: python -m unittest -v"""
import unittest

from executor import execute


class ToolTests(unittest.TestCase):
    def test_downtime(self):
        out = execute("calculate_downtime", '{"hours": 5, "cost_per_hour": 2000}')
        self.assertEqual(out["result"]["total_cost"], 10000)

    def test_repair(self):
        out = execute("estimate_repair_cost", '{"parts_cost": 5000, "labor_cost": 3000}')
        self.assertEqual(out["result"]["total_cost"], 8000)

    def test_rejected_inputs(self):
        for args in ('{"hours": -1, "cost_per_hour": 10}',
                     '{"hours": "5", "cost_per_hour": 10}',
                     '{"hours": 5}', 'not json',
                     '{"hours": 1, "cost_per_hour": 1, "extra": 1}'):
            self.assertEqual(execute("calculate_downtime", args)["status"], "error", args)

    def test_unknown_tool(self):
        self.assertEqual(execute("delete_all", "{}")["status"], "error")


if __name__ == "__main__":
    unittest.main()
