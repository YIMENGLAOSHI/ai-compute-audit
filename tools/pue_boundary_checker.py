#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUE 边界检查器 v1.0

问题（scouting N-16-15）：PUE 数字 1.02–1.8 混乱的根源不是造假，而是**测量边界不同**：
是否含冷源/配电、气候带、单柜功率、负载率。缺边界声明的 PUE 数字之间**不可比较**。

本工具输入一个 PUE 数字 + 边界声明，输出：
  1. 四项边界声明完整性（缺任何一项 -> E0，不得入榜/不得与其他数字比较）；
  2. 政策红线检查（N-16-16）：新建大型数据中心 PUE <= 1.25；枢纽节点 <= 1.2；
     北京 PUE > 1.35 执行差别电价；
  3. 冷板覆盖率检查（N-16-14）：冷板仅带走 78–85% 热量；120kW 柜覆盖率 70%->100%
     时 PUE 1.235->1.130，覆盖率约 85% 才达 1.20 合规线。

零依赖（Python 3.8+ 标准库）。阈值预注册，不许事后挪。"""

from __future__ import annotations

import argparse
import json
import sys

# ---- 预注册阈值 ----
POLICY_LARGE_DC_MAX = 1.25       # 新建大型数据中心 PUE 上限（工信部，N-16-16）
POLICY_HUB_MAX = 1.20            # 枢纽节点上限（N-16-16）
POLICY_BEIJING_SURCHARGE = 1.35  # 北京差别电价线（N-16-16）
COLDPLATE_COVERAGE_FOR_120 = 0.85  # 冷板覆盖率约 85% 才达 1.20 合规线（N-16-14）
BOUNDARY_FIELDS = ("boundary", "climate", "rack_power_kw", "load_rate")

BOUNDARY_LABELS = {
    "boundary": "测量边界（是否含冷源/配电）",
    "climate": "气候带（自然冷却小时数）",
    "rack_power_kw": "单柜功率（kW）",
    "load_rate": "负载率/并发数",
}

CLIMATE_NOTES = {
    "south": "南方/大湾区：自然冷却约 2800–3600 h，同套系统 PUE 比北方高 0.06–0.12（N-16-15）",
    "north": "北方：自然冷却约 5500–6500 h（N-16-15）",
}


def check_pue(pue, boundary=None, climate=None, rack_power_kw=None, load_rate=None,
              coldplate_coverage=None, policy_zone=None):
    violations = []
    notes = []

    # ---- 四项边界声明完整性（S4 判据：缺任一项 -> E0，不得入榜）----
    missing = []
    if not boundary or boundary == "unknown":
        missing.append(BOUNDARY_LABELS["boundary"])
    if not climate or climate == "unknown":
        missing.append(BOUNDARY_LABELS["climate"])
    if rack_power_kw is None:
        missing.append(BOUNDARY_LABELS["rack_power_kw"])
    if load_rate is None:
        missing.append(BOUNDARY_LABELS["load_rate"])

    declared = (len(missing) == 0)
    if missing:
        violations.append("边界声明缺失：" + "、".join(missing) + " -> 判 E0，不得入榜、不得与其他 PUE 比较")

    # ---- 政策红线 ----
    policy = {"large_dc_limit": POLICY_LARGE_DC_MAX, "hub_limit": POLICY_HUB_MAX,
              "beijing_surcharge_line": POLICY_BEIJING_SURCHARGE, "verdict": None}
    if policy_zone == "hub":
        policy["verdict"] = "PASS" if pue <= POLICY_HUB_MAX else "FAIL"
        if pue > POLICY_HUB_MAX:
            violations.append(f"PUE {pue} 超枢纽节点红线 {POLICY_HUB_MAX}")
    elif policy_zone == "large":
        policy["verdict"] = "PASS" if pue <= POLICY_LARGE_DC_MAX else "FAIL"
        if pue > POLICY_LARGE_DC_MAX:
            violations.append(f"PUE {pue} 超新建大型数据中心红线 {POLICY_LARGE_DC_MAX}")
    elif policy_zone == "beijing":
        policy["verdict"] = "SURCHARGE" if pue > POLICY_BEIJING_SURCHARGE else "PASS"
        if pue > POLICY_BEIJING_SURCHARGE:
            violations.append(f"PUE {pue} > 北京差别电价线 {POLICY_BEIJING_SURCHARGE}")

    # ---- 冷板覆盖率 ----
    if coldplate_coverage is not None:
        if coldplate_coverage < COLDPLATE_COVERAGE_FOR_120:
            notes.append(
                f"冷板覆盖率 {coldplate_coverage:.0%} < {COLDPLATE_COVERAGE_FOR_120:.0%}："
                f"预期达不到 1.20 合规线（N-16-14；冷板仅带走 78–85% 热量，其余仍需风冷）")
        if boundary == "it_only":
            notes.append("冷板系统若只报 IT 边界 PUE，需补冷源/配电边界后再比（N-16-15）")

    if climate in CLIMATE_NOTES:
        notes.append(CLIMATE_NOTES[climate])

    return {
        "pue": pue,
        "comparable": declared,
        "evidence_grade": "E2（边界齐备，可比较）" if declared else "E0（边界缺失，不可比较）",
        "missing_boundaries": missing,
        "policy_check": policy,
        "violations": violations,
        "notes": notes,
    }


def main(argv=None):
    p = argparse.ArgumentParser(description="PUE 边界检查器：缺四项边界声明 -> E0 不可比较")
    p.add_argument("--pue", type=float, required=True, help="待检查的 PUE 数字")
    p.add_argument("--boundary", choices=["whole_facility", "it_only", "unknown"], default="unknown",
                   help="测量边界：whole_facility=含冷源配电 / it_only=仅 IT / unknown=未声明")
    p.add_argument("--climate", choices=["south", "north", "unknown"], default="unknown", help="气候带")
    p.add_argument("--rack-power", type=float, default=None, help="单柜功率 kW")
    p.add_argument("--load", type=float, default=None, help="负载率 0-1（或并发水平折算）")
    p.add_argument("--coldplate-coverage", type=float, default=None, help="冷板热覆盖率 0-1")
    p.add_argument("--policy-zone", choices=["large", "hub", "beijing"], default=None,
                   help="政策红线口径：large=新建大型 / hub=枢纽 / beijing=北京")
    args = p.parse_args(argv)

    result = check_pue(args.pue, args.boundary, args.climate, args.rack_power,
                       args.load, args.coldplate_coverage, args.policy_zone)
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
