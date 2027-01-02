# claims 待登记清单（自动扫描，非结论）

本文件由 `frontier-watch/tools/claim_scan.py` **v0.8.3** 生成，扫描日 2027-01-02。
本次参数：`max_files=14, max_tables=20, schema=on`
**它不是结论，也不判定真伪**——只是把带数字的表述摆出来，让作者决定哪些要登记。

> 版本行的用途：扫描规则变更会改变候选集合（v0.8.2 补量级信号时 13 仓 131 → 160）。
> 清单若由旧版生成，它列出的候选就不完整，而**未列出的数字无法被审阅**。

## 为什么要有这一步

`protocols/claims.json` 为空时，CI 门禁必然通过。这意味着**接入不等于受约束**：
真正的约束从第一条 claim 登记开始。本清单是那个起点。

规则：**未登记进 `claims.json` 的量化表述，对外不构成结论。**

## 扫描范围

本次扫描 3 个 Markdown 文件、2 个表格/JSON 台账文件，共命中 22 条量化表述候选
（Markdown 14 条，台账 8 条）。

台账也算候选，是因为**宣称为不因换了文件格式就不算宣称**。把数字写进 `ledger/*.csv`
或 `registry/*.json` 不会让它消失，只会让只扫 Markdown 的工具漏掉它。

| 位置 | 来源 | 建议 kind | 信号 | 摘录 |
|---|---|---|---|---|
| `README.md:49` | Markdown | agent_eval | pct | 1. 昇腾 950PR：BF16 GEMM 325 TFLOPS（H100 44%，2022 代际对照），但 MFU 86% 反超全部被测 NVIDIA； |
| `README.md:50` | Markdown | stat_test | pct | 2. 线上 950DT：低并发 94% → 64 并发 31%——**并发数是决定性口径**； |
| `docs/benchmark_protocol.md:15` | Markdown | stat_test | pct,magnitude | \| 3 \| **单柜功率**（kW） \| 冷板覆盖率随柜功率变化；120kW 柜 70%→100% 覆盖 PUE 1.235→1.130 \| N-16-14 \| |
| `docs/benchmark_protocol.md:16` | Markdown | stat_test | pct | \| 4 \| **负载率/并发数** \| 昇腾 950DT 低并发 94% → 64 并发 31%，口径不同结论相反 \| N-16-09 \| |
| `docs/benchmark_protocol.md:33` | Markdown | stat_test | pct | 「国产卡 ≈ H100 的 60–80%」类数字若不声明**对照对象的代际与年份**，不得入榜。 |
| `docs/benchmark_protocol.md:34` | Markdown | stat_test | mult | 已知事实：多数此类说法对照的是 **2022 年 H100**；对 H200/B200/B300 实际差 3–5 倍量级。 |
| `docs/benchmark_protocol.md:50` | Markdown | stat_test | pct | - **负对照 2**：用「≈H100 60–80%」不标代际入榜——按第 3 节应拒绝。 |
| `docs/审计报告_v1.md:12` | Markdown | stat_test | pct | 325 TFLOPS = H100 的 44%（2022 代际对照）、B300 的 21%；但计算受限 MFU 中位 86%， |
| `docs/审计报告_v1.md:24` | Markdown | agent_eval | pct | \| 实卡微基准 \| 昇腾 950PR BF16 GEMM \| 325 TFLOPS（H100 44% / B300 21%）；MFU 86% 反超；带宽 1.4TB/s \| E2 \| |
| `docs/审计报告_v1.md:25` | Markdown | stat_test | pct,money | \| 线上真实流量 \| 950DT 并发保持率 \| 低并发 94% → 64 并发 31%；卡时 $17.60 \| E2 \| |
| `docs/审计报告_v1.md:26` | Markdown | stat_test | pct | \| 连续工程实测 \| 冷板 vs 风冷（同机房/同冷源） \| PUE 1.18–1.26 vs 1.42–1.55；吞吐 +18.6%（天翼云） \| E2 \| |
| `docs/审计报告_v1.md:27` | Markdown | stat_test | mult | \| 厂商口径 \| CM384 vs GB200 NVL72 \| 算力 1.7×、功耗 4.1×（每 FLOP 2.5×） \| E1 \| |
| `docs/审计报告_v1.md:29` | Markdown | stat_test | pct | **方法论行**：「国产卡 ≈ H100 60–80%」对照对象多为 2022 年 H100；对 H200/B200/B300 |
| `docs/审计报告_v1.md:30` | Markdown | stat_test | mult | 差 3–5 倍量级（N-16-10）——不标代际的百分比一律不入榜。 |
| `ledger/data_audit.csv:2` | 台账 | agent_eval | pct | record_id=N-16-07 \| category=实卡微基准 \| subject=昇腾 950PR（SemiAnalysis 实卡） \| metric=BF16 GEMM ... |
| `ledger/data_audit.csv:3` | 台账 | stat_test | mult | record_id=N-16-08 \| category=厂商口径/第三方测算 \| subject=CM384（384×910C）vs GB200 NVL72 \| metric=整... |
| `ledger/data_audit.csv:4` | 台账 | stat_test | pct,money | record_id=N-16-09 \| category=线上真实流量 \| subject=昇腾 950DT（DeepSeek 线上） \| metric=推理吞吐保持率 \| va... |
| `ledger/data_audit.csv:5` | 台账 | stat_test | pct,mult | record_id=N-16-10 \| category=方法论 \| subject=“国产卡≈H100 60–80%”说法 \| metric=对照口径 \| value=— \|... |
| `ledger/data_audit.csv:6` | 台账 | stat_test | pct | record_id=N-16-11 \| category=连续工程实测（对照实验） \| subject=风冷 vs 单相浸没（同冷源） \| metric=年均 PUE \| val... |
| `ledger/data_audit.csv:7` | 台账 | stat_test | pct | record_id=N-16-12 \| category=连续工程实测 \| subject=广东 14 个冷板柜（8 个月实测） \| metric=PUE \| value=冷板 ... |
| `ledger/data_audit.csv:8` | 台账 | stat_test | pct,magnitude | record_id=N-16-13 \| category=连续工程实测 \| subject=天翼云 20 台 8 卡 H100 \| metric=改造前后 PUE/吞吐 \| va... |
| `ledger/data_audit.csv:9` | 台账 | stat_test | pct,magnitude | record_id=N-16-14 \| category=模型+测算 \| subject=冷板覆盖率 vs PUE（120kW 柜） \| metric=PUE \| value=覆... |


## 怎么处理每一条

三种处置，选一种写进 `protocols/claims.json`：

| 处置 | 含义 | 示例 |
|---|---|---|
| 登记为 claim | 这是对外结论，需满足协议字段 | `{"id": "...", "kind": "stat_test", "evidence": "docs/RESULTS.md", ...}` |
| 标 `kind: general` | 是描述性数字，不构成结论 | 阈值、预算、参数设定 |
| 从文档删除 | 既不是结论又不该保留 | 无来源的漂亮数字 |

字段要求见 [docs/90-unified-ci.md](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/90-unified-ci.md)，
阈值依据见 [docs/91-field-calibration.md](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/91-field-calibration.md)。

**来自台账的候选**多一道工序：台账是自有权威记录，`protocols/claims.json` 只是门禁桥接。
桥接时不要复制台账全文，只登记那些**对外会被人引用**的行；台账其余行留在原地，
但它们同样受这条约束：未桥接 = 对外不构成结论。

## 建议 kind 的局限

自动给出的 `agent_eval` / `stat_test` 只是按上下文词猜的：

- 猜成 `agent_eval` 但本仓没有 k 次重复试验 → 应改 `stat_test` 或 `general`
- 猜成 `stat_test` 但其实是预注册阈值 → 应改 `general`

## 扫描器的已知漏报与误报

- **漏**：中文数字（"三倍""一半"）、区间表述（"60 到 80"）、表格跨行的数值
- **漏**：纯数值列（如 `energy_density_wh_kg=400`）没有百分号或倍数时抓不到，需人工看台账
- **误**：预注册判据表里的阈值、预算表里的金额、审计判据（如 `≥20%` 是判据不是结果）
- **误**：`data/*.json` 类原始采集数据里的统计量，不是本仓宣称

清单里出现不等于有问题；清单里不出现也不等于没问题。

**位置带 ⚠ 前缀的**：该路径在仓库文件树里不存在。登记前必须换成仓库内真实路径，否则 `evidence` 会指向不存在的文件，门禁无法核对。

## 当前状态

22 条候选，**均未登记**。在登记之前，本仓的量化结论对外不成立。

