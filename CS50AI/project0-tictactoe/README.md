# CS50AI Project 0 — Search — Tic-Tac-Toe

## 题目
实现一个永不失败的井字棋玩家。

## 算法
- 极小化极大（minimax）：X 最大化效用，O 最小化效用。
- Alpha-beta 剪枝：当 `beta <= alpha` 时停止扩展后续分支。
- 效用：X 胜 +1，O 胜 -1，平局 0。

## 运行
```bash
python3 play.py          # 在终端与 AI 对弈
python3 -c "import tictactoe as t; print(t.minimax(t.initial_state()))"
```

## 文件
- `tictactoe.py`：完整状态 API（initial_state / player / actions / result / winner / terminal / utility / minimax）
- `play.py`：命令行对弈界面
