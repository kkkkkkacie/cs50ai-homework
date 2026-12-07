# CS50AI Project 4 — Learning — Nim

## 题目
Nim 游戏：若干堆石子，两人轮流从某一堆取走至少一个；取走最后一个者胜。用强化学习训练 Agent。

## 算法
- 状态：各堆剩余数量的元组
- 动作：(堆编号, 取走数量)
- 自对弈 Q-learning：终局给胜者 +1、负者 -1，回溯更新所有经过的 (s,a)
- `optimal_move()` 用 Nim-sum（异或）实现最优策略，用于测试学习效果

## 运行
```bash
python3 nim.py
```

## 文件
- `nim.py`：游戏逻辑 + Q-learning + 最优对手测试
