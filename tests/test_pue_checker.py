# -*- coding: utf-8 -*-
"""pue_boundary_checker 单元测试（零依赖）"""
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(HERE), "tools")
sys.path.insert(0, TOOLS)

from pue_boundary_checker import check_pue  # noqa: E402


class TestPueChecker(unittest.TestCase):
    def test_full_boundary_comparable(self):
        r = check_pue(1.18, boundary="whole_facility", climate="south",
                      rack_power_kw=120, load_rate=0.9,
                      coldplate_coverage=0.85, policy_zone="hub")
        self.assertTrue(r["comparable"])
        self.assertEqual(r["policy_check"]["verdict"], "PASS")

    def test_missing_boundary_is_e0(self):
        r = check_pue(1.30)
        self.assertFalse(r["comparable"])
        self.assertIn("E0", r["evidence_grade"])
        self.assertTrue(any("不得入榜" in v for v in r["violations"]))

    def test_policy_fail(self):
        r = check_pue(1.26, boundary="whole_facility", climate="north",
                      rack_power_kw=60, load_rate=0.8, policy_zone="large")
        self.assertEqual(r["policy_check"]["verdict"], "FAIL")

    def test_beijing_surcharge(self):
        r = check_pue(1.40, boundary="whole_facility", climate="north",
                      rack_power_kw=40, load_rate=0.7, policy_zone="beijing")
        self.assertEqual(r["policy_check"]["verdict"], "SURCHARGE")

    def test_coldplate_coverage_note(self):
        r = check_pue(1.22, boundary="whole_facility", climate="south",
                      rack_power_kw=120, load_rate=0.9, coldplate_coverage=0.70)
        self.assertTrue(any("冷板覆盖率" in n for n in r["notes"]))

    def test_cli(self):
        out = subprocess.run(
            [sys.executable, os.path.join(TOOLS, "pue_boundary_checker.py"),
             "--pue", "1.18", "--boundary", "whole_facility", "--climate", "south",
             "--rack-power", "120", "--load", "0.9", "--policy-zone", "hub"],
            capture_output=True, text=True, check=True)
        data = json.loads(out.stdout)
        self.assertTrue(data["comparable"])


if __name__ == "__main__":
    unittest.main()
