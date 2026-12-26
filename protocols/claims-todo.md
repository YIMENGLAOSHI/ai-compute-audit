YIMENGLAOSHI/ai-compute-audit files= 3 candidates= 7

本文件由 `frontier-watch/tools/claim_scan.py` 生成。
**它不是结论，也不判定真伪**——只是把带数字的表述摆出来，让作者决定哪些要登记。

## 为什么要有这一步

`protocols/claims.json` 为空时，CI 门禁必然通过。这意味着**接入不等于受约束**：
真正的约束从第一条 claim 登记开始。本清单是那个起点。

规则：**未登记进 `claims.json` 的量化表述，对外不构成结论。**

## 扫描结果

本仓共扫描 3 个 Markdown 文件，命中 7 条量化表述候选。

| 位置 | 建议 kind | 信号 | 摘录 |
|---|---|---|---|
| `README.md:49` | agent_eval | pct | 1. 昇腾 950PR：BF16 GEMM 325 TFLOPS（H100 44%，2022 代际对照），但 MFU 86% 反超全部被测 NVIDIA； |
| `README.md:50` | stat_test | pct | 2. 线上 950DT：低并发 94% → 64 并发 31%——**并发数是决定性口径**； |
| `docs/benchmark_protocol.md:15` | stat_test | pct | \| 3 \| **单柜功率**（kW） \| 冷板覆盖率随柜功率变化；120kW 柜 70%→100% 覆盖 PUE 1.235→1.130 \| N-16-14 \| |
| `docs/benchmark_protocol.md:16` | stat_test | pct | \| 4 \| **负载率/并发数** \| 昇腾 950DT 低并发 94% → 64 并发 31%，口径不同结论相反 \| N-16-09 \| |
| `docs/benchmark_protocol.md:33` | stat_test | pct | 「国产卡 ≈ H100 的 60–80%」类数字若不声明**对照对象的代际与年份**，不得入榜。 |
| `docs/benchmark_protocol.md:34` | stat_test | mult | 已知事实：多数此类说法对照的是 **2022 年 H100**；对 H200/B200/B300 实际差 3–5 倍量级。 |
| `docs/benchmark_protocol.md:50` | stat_test | pct | - **负对照 2**：用「≈H100 60–80%」不标代际入榜——按第 3 节应拒绝。 |


## 怎么处理每一条

三种处置，选一种写进 `protocols/claims.json`：

| 处置 | 含义 | 示例 |
|---|---|---|
| 登记为 claim | 这是对外结论，需满足协议字段 | `{"id": "...", "kind": "stat_test", "evidence": "docs/RESULTS.md", ...}` |
| 标 `kind: general` | 是描述性数字，不构成结论 | 阈值、预算、参数设定 |
| 从文档删除 | 既不是结论又不该保留 | 无来源的漂亮数字 |

字段要求见 [docs/90-unified-ci.md](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/90-unified-ci.md)，
阈值依据见 [docs/91-field-calibration.md](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/91-field-calibration.md)。

## 建议 kind 的局限

自动给出的 `agent_eval` / `stat_test` 只是按上下文词猜的：

- 猜成 `agent_eval` 但本仓没有 k 次重复试验 → 应改 `stat_test` 或 `general`
- 猜成 `stat_test` 但其实是预注册阈值 → 应改 `general`

## 扫描器的已知漏报与误报

- **漏**：中文数字（"三倍""一半"）、区间表述（"60 到 80"）、表格跨行的数值
- **误**：预注册判据表里的阈值、预算表里的金额、审计判据（如 `≥20%` 是判据不是结果）

清单里出现不等于有问题；清单里不出现也不等于没问题。

**位置带 ⚠ 前缀的**：该路径在仓库文件树里不存在。登记前必须换成仓库内真实路径，否则 `evidence` 会指向不存在的文件，门禁无法核对。

## 当前状态

7 条候选，**均未登记**。在登记之前，本仓的量化结论对外不成立。

## 本轮处置结论

| 项 | 内容 |
|---|---|
| 已登记 claim | ascend950pr-gemm-325 · ascend950dt-mfu-31-at-64 · coldplate-pue-1130（quant_claim）；h100-60-80-without-generation（general 负对照） |
| 不登记及理由 | README 第 33–34、50 行的「不标代际不得入榜」属判据，固化为 general 而非结果 claim |
