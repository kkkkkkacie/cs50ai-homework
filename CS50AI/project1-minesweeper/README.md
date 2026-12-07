# CS50AI Project 1 — Knowledge — Minesweeper

## 题目
用逻辑推理玩扫雷：根据已翻开格子周围的数字，找出安全格子和地雷。

## 算法
- 知识库由 `Sentence(cells, count)` 组成：这些格子中恰好有 count 个雷。
- 推理规则：
  - count == 0 → 全部格子安全
  - count == len(cells) → 全部格子是雷
  - 已知某格是雷/安全 → 从所有句子中消去该格并调整 count
- 对单格句子进行子集推理，生成新的约束。

## 运行
```python
from minesweeper import Minesweeper
m = Minesweeper(8, 8, {(1, 2), (5, 5)})
revealed, flags = m.solve((0, 0))
print("revealed:", len(revealed), "flags:", flags)
```

## 文件
- `minesweeper.py`：Sentence、推理、Minesweeper 类
