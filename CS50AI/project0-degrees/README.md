# CS50AI Project 0 — Search — Degrees

## 题目
给定两位演员的 ID，找出连接他们的最短“六度分隔”路径，路径上每一步是一部两人共同出演的电影。

## 算法
- 图：演员为节点，若两人同演一部电影则有一条边，边标签为电影名。
- BFS：从 source 开始逐层扩展，首次到达 target 即为最短路径。
- 用 `parent` 字典记录来路，到达目标后回溯得到演员序列和电影序列。

## 运行
```bash
python3 make_sample_db.py                  # 生成演示用 small.db
python3 degrees.py . 1 6                   # Kevin Bacon -> Brad Pitt
python3 degrees.py .                       # 交互式，按名字输入
```

## 文件
- `degrees.py`：BFS 主体
- `make_sample_db.py`：生成小样本数据库
- `small.db`：运行上述命令后生成
