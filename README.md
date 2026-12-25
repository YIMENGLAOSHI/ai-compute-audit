# 国产 AI 算力「同口径基准」审计 v1.0

> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

> 状态：**RUNNING（执行线，第一批 S4，降维版）** ｜ 启动：2026-12-22
> 来源：[`garden-feasibility/scouting`](https://github.com/YIMENGLAOSHI/garden-feasibility) 赛道 16 · Score 4 · Rank 2
> 纪律：四项边界声明缺一 → E0 不入榜；四类数据禁止跨栏比较；不申请专利、不持权益。

## 一句话

国产 AI 算力与液冷 PUE 的数字混乱，根源是**测量口径不同**。本项目产出「同口径基准」
方法学 + 已有实测数据的分栏审计 + 两个可机判工具——**不依赖租 GPU** 即可交付。

## 为什么立项（三门已过）

- **证据门**：首次出现第三方实卡实测（SemiAnalysis 昇腾 950PR，N-16-07 E2）与
  真实流量数据（DeepSeek 950DT，N-16-09 E2），审计不再纯空白；
- **缺口门**：真正的缺口是「同口径端到端对比」与「带测量边界声明的 PUE」（N-16-15）；
- **交付门**：降维为方法学 + 数据审计，3 周纯文档交付；实卡 benchmark 留扩展位。

## 交付物

| 路径 | 内容 |
|---|---|
| [`docs/benchmark_protocol.md`](docs/benchmark_protocol.md) | **四项边界声明协议**（本赛道最大公共品）+ 四类分栏 + 对照代际规则 + 负对照 |
| [`docs/审计报告_v1.md`](docs/审计报告_v1.md) | 数据审计总判定与关键量化事实（四类分栏） |
| [`ledger/data_audit.csv`](ledger/data_audit.csv) | N-16-06～16 逐条台账：口径栏、E 级、来源、跨栏禁令 |
| [`data/mlperf_submissions.csv`](data/mlperf_submissions.csv) | MLPerf 提交清单（可机读）：截至 2026-12 数据中心推理国产零提交 |
| [`tools/pue_boundary_checker.py`](tools/pue_boundary_checker.py) | PUE 边界检查器：缺边界 → E0 不可比；自动核对政策红线 1.25/1.20/北京 1.35 |

## 复跑（零依赖）

```bash
# PUE 边界检查（边界齐备 → 可比 + 政策核对）
python tools/pue_boundary_checker.py --pue 1.18 --boundary whole_facility \
    --climate south --rack-power 120 --load 0.9 --coldplate-coverage 0.85 --policy-zone hub

# 缺边界 → E0 不可比（预注册判据）
python tools/pue_boundary_checker.py --pue 1.30

# 测试
python -m unittest discover tests -v
```

要求 Python 3.8+，无第三方依赖。

## 核心结论（详见审计报告）

1. 昇腾 950PR：BF16 GEMM 325 TFLOPS（H100 44%，2022 代际对照），但 MFU 86% 反超全部被测 NVIDIA；
2. 线上 950DT：低并发 94% → 64 并发 31%——**并发数是决定性口径**；
3. MLPerf 数据中心推理：国产零提交（华为唯一提交是 2020 年训练项目）；
4. PUE 分歧（1.02–1.8）主要是测量边界差异，可用检查器机械判可比性。

## 边界

1. v1.0 不含自建 GPU 实测（降维决策，S4 动作书预先声明）；实卡到位后扩展 `gpu_benchmark.py`。
2. 微基准 ≠ 端到端推理；测算 ≠ 实测；媒体转载 ≠ 独立证据。
3. 不构成投资建议或采购结论；政策阈值引用须带日期（2026-12）。
4. 账号统一策略：无偿公开模板，不申请专利、不持权益。
