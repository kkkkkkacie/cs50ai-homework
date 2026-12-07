# CS50AI Project 4 — Learning — Shopping

## 题目
购物场景中，Agent 依次遇到商品，可选择购买（花钱、获得价值）或跳过，目标是最大化总收益。

## 算法
- 状态：(当前商品序号, 剩余预算)
- 动作：buy / skip
- Q-learning：`Q(s,a) ← Q(s,a) + α [r + γ·max Q(s',a') − Q(s,a)]`
- ε-greedy 探索，训练后输出贪心策略。

## 运行
```bash
python3 shopping.py
```

## 文件
- `shopping.py`：ShoppingEnvironment + QLearningAgent
