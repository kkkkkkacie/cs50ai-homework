# CS50AI Project 3 — Optimization — Crossword

## 题目
给定网格结构和词表，自动填满填字游戏。

## 算法
- 变量：每个横向/纵向连续格序列（Variable）
- 约束：重叠格字母一致；同一单词不能用于两个不同变量
- AC-3：弧一致性预处理 + 回溯中前向检查
- 回溯启发式：MRV（最少剩余值）、度启发式（邻居最多优先）、最少约束值排序
- 每层递归复制 domains，避免 forward checking 修改污染回溯状态

## 运行
```bash
python3 generate.py structure.txt words.txt
```
示例结构是一个 3×3 的 L 形小网格，词表为 8 个两字母词。

## 文件
- `crossword.py`：Crossword / Variable 数据结构
- `generate.py`：AC-3 + 回溯求解器
- `structure.txt`、`words.txt`：演示数据
