# CS50AI Project 5 — Neural Networks — Traffic

## 题目
网格世界中自动驾驶：某些格子是终点并带奖励/惩罚，其余格子每步 -1。求每个位置的最优驾驶方向。

## 算法
- MDP：状态为可通行格子；动作 N/E/S/W。
- 转移：80% 按意图移动，10% 左偏，10% 右偏；撞墙或出界则留在原地。
- 价值迭代：`V(s) = max_a Σ p·(R(s') + γV(s'))`，直到变化 < epsilon。
- 由收敛价值提取贪心策略。

## 运行
```bash
python3 traffic.py                 # 内置示例网格
python3 traffic.py grid.txt        # 自定义网格
```
网格用 `_` 表示普通格、`#` 表示墙、数字表示终点奖励。

## 文件
- `traffic.py`：价值迭代 + 策略提取
