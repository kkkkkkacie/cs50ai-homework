# CS50 作业集

根据 CS50 官网当前证书条件重建的作业代码。

> **学术诚信提示**：这些代码用于学习、复习和重建丢失的作业。如果你要重新提交以获取学分/证书，请按 CS50 的 academic honesty 政策自己重新实现，不要直接提交。

## 证书条件（来源：cs50.harvard.edu，2026-12-07 读取）

### CS50AI — Introduction to Artificial Intelligence with Python
- 7 个项目组（Project 0–6），共 12 个具体作业
- 免费 CS50 Certificate：每个 project 得分 ≥ 70%
- 评分：Project 0 按 correctness；Project 1–6 为 `3×correctness + 2×design + 1×style`

### CS50x 2026 — Introduction to Computer Science
- 10 个 problem sets + 1 个 final project
- 每道题和 final project 均需 ≥ 70%
- 评分：`3×correctness + 1×style`
- 本目录预留 `CS50x/`，尚未实现

## 目录结构

```
CS50作业集/
├── README.md
├── CS50AI/
│   ├── project0-degrees/        P0 Search — Degrees（图搜索）
│   ├── project0-tictactoe/      P0 Search — Tic-Tac-Toe（minimax）
│   ├── project1-knights/        P1 Knowledge — Knights（命题逻辑）
│   ├── project1-minesweeper/    P1 Knowledge — Minesweeper（逻辑约束）
│   ├── project2-pagerank/       P2 Uncertainty — PageRank（马尔可夫链）
│   ├── project2-heredity/       P2 Uncertainty — Heredity（贝叶斯网络）
│   ├── project3-crossword/      P3 Optimization — Crossword（约束满足 CSP）
│   ├── project4-shopping/       P4 Learning — Shopping（Q-learning）
│   ├── project4-nim/            P4 Learning — Nim（强化学习）
│   ├── project5-traffic/        P5 Neural Networks — Traffic（价值迭代）
│   ├── project6-parser/         P6 Language — Parser（CYK 句法分析）
│   └── project6-attention/      P6 Language — Attention（Transformer 注意力）
└── CS50x/                       预留
```

命名规范：每个作业标题统一为 `CS50AI Project N — <官方主题> — <作业名>`，
主题名取自 CS50 官网 `ai/weeks/N/`（Search / Knowledge / Uncertainty /
Optimization / Learning / Neural Networks / Language），作业名取自 `ai/projects/N/`。

## 进度

| 项目 | 主题 | 作业 | 状态 |
|---|---|---|---|
| 0 | Search | Degrees / Tic-Tac-Toe | ✅ 完成 |
| 1 | Knowledge | Knights / Minesweeper | ✅ 完成 |
| 2 | Uncertainty | PageRank / Heredity | ✅ 完成 |
| 3 | Optimization | Crossword | ✅ 完成 |
| 4 | Learning | Shopping / Nim | ✅ 完成 |
| 5 | Neural Networks | Traffic | ✅ 完成 |
| 6 | Language | Parser / Attention | ✅ 完成 |

验证：2026-12-07 运行 `python3 verify_all.py`，**12/12 冒烟测试通过**。
功能性抽查同日通过：井字棋先手 minimax 结果为平局（X 不败）、PageRank 概率和为 1、Attention 权重每行和为 1、Knights 蕴含推理正确。Crossword 求解已接入 AC-3 弧一致性预处理（2026-12-07 修复）。

## 运行说明

- 各作业均为 Python 3，**只依赖标准库**，无需安装第三方包。
- 每个子目录有独立 README，说明题目、算法与运行方式。
- 数据文件为自造的小样本，用于演示算法，非 CS50 官方大数据集。
- 根目录 `verify_all.py` 可一键复测全部 12 个作业。
