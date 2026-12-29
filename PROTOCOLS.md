# 协议引用（PROTOCOLS）

本仓是 `frontier-watch` 协议体系的**被审计方**，不是协议定义方。协议正文与版本历史在
[frontier-watch](https://github.com/YIMENGLAOSHI/frontier-watch)，本文件只做两件事：声明本仓适用哪些协议、声明本仓对外数字在哪里。

## 1. 适用协议

| 协议 | 名称 | 对本仓的约束力 |
|---|---|---|
| [REPRO-004](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/40-repro-audit.md) | 复现双门 | **强制**。任何"复现/重现"结论须 `reproduced = numeric_match AND execution_audit_passed`；只对数字不对执行，记 `numeric_only`，不得称复现 |
| [STAT-006](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/60-stat-integrity.md) | 统计完整性 | **强制**。多指标对比须报校正方法（Bonferroni/Holm/FDR）；阴性结论须给 MDE；合并结果须报 `I²`；置信度须报 ECE 与分箱 |
| [EVAL-005](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/50-agent-eval.md) | Agent 评估 | **条件强制**。本仓若使用 LLM/Agent 做抽取、判定、评级，须同时报 `pass@k` 与 `pass^k` 及 95% CI |
| [FA-001](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/10-formal-acceptance.md) | 形式化接受 | **条件强制**。本仓若出现形式化验证/机器证明宣称，须给三证与 `trust_anchor` |
| [DATA-003](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/30-synthetic-data-admission.md) | 合成数据准入 | **条件强制**。本仓若引入合成数据，须过六件套准入，禁止未声明用途的合成样本混入评测 |
| [SIM-002](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/20-residual-attribution.md) | 残差三分解 | **条件强制**。本仓若做仿真/外推，须把误差拆为模型形式、参数、状态漂移三层 |

「条件强制」= 触发即强制，未触发须在 `protocols/claims.json` 里显式写 `not_applicable` 及理由；不写视为未声明。

## 2. 对外数字的声明入口

本仓所有对外宣称的量化结论登记在 [protocols/claims.json](protocols/claims.json)。未登记的数字按描述性信息处理，不构成结论。

字段定义见 [docs/90-unified-ci.md](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/90-unified-ci.md)。

## 3. CI 门禁

`.github/workflows/protocols.yml` 在每次 push / PR 时调用 `frontier-watch/tools/protocol_check.py`
校验声明文件。退出码 0 通过、1 有警告、2 存在 unsupported。

本地复现：

```bash
python .frontier-watch/tools/protocol_check.py --claims protocols/claims.json --docs .
```

## 4. 反面证据

本仓若产出了被推翻的宣称，须同时登记到 [counter-evidence](https://github.com/YIMENGLAOSHI/frontier-watch/blob/main/docs/70-counter-evidence.md) 的格式中：具体数字、可追溯来源、明确失效机制。三者缺一不入库。

## 5. 本仓专属条款

本仓的核心结论是「口径决定结论」：算力百分比取决于对照代际，利用率取决于并发数，PUE 取决于柜功率与冷板覆盖率。本节把这三个口径的绑定关系写成硬约束，并固定一条负对照样本。

**5.1 百分比必须绑对照代际与年份。** `325 TFLOPS` 的 `44%` 是相对 `H100`（2022 代际）计算。凡出现百分比，必须同时写对照型号与代际年份；缺任一项不得引用，也不得按总表口径入榜。禁止把以 H100 为基准的比值外推到 H200/B200/B300——已知跨代差 3–5 倍。

**5.2 算力与利用率不得拼接。** `TFLOPS` 与 `MFU` 是两个不同度量。`同表 MFU 86% 反超全部被测 NVIDIA` 只能表述为「在该基准的这一指标上」，不得改写为「整机性能超越」，也不得与 TFLOPS 拼成综合结论。

**5.3 并发数是决定性口径，必须写区间。** `ascend950dt-mfu-31-at-64` 的完整事实是低并发 `94%` → 64 并发 `31%`。禁止只报其一；禁止用低并发值代表实际部署表现，也禁止用 64 并发值否定低并发能力。

**5.4 PUE 必须带功率与覆盖率边界。** `1.130` 对应 `120 kW` 柜、冷板覆盖率由 `70%` 提升到 `100%`，且 `1.235 → 1.130` 是改造前后对比。禁止把 1.130 表述为机房整体 PUE，也不得作为其他功率密度或覆盖率下的预期值；缺任一条件不得引用。

**5.5 「国产卡 ≈H100 的 60–80%」不声明代际即不得入榜。** 该说法按总表第 3 节处理：未声明对照代际与年份不得登记为 claim。已知多数此类说法对照 2022 年 H100，对 H200/B200/B300 差 3–5 倍。此条在本仓固定为负对照样本，禁止后续审计把它当作结论引用。

**5.6 负对照条目不得被读成达成率。** `h100-60-80-without-generation` 的 `value` 为空是设计如此，其内容是口径缺陷示例。任何汇总不得因该条为空而省略它，也不得把它折算为百分比进入统计。
