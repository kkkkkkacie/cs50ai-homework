# CS50AI Project 2 — Uncertainty — PageRank

## 题目
给定一组网页及链接关系，计算每个网页的重要性排名。

## 算法
- 转移模型：以阻尼系数 d 按链接跳转；若页面没有外链（dangling），则均匀跳到所有页面。
- 采样法：模拟 n 次随机冲浪，统计访问频率。
- 迭代法：初始化均匀排名，反复用 `PR(p) = (1-d)/N + d * Σ PR(src)/outdeg(src)` 更新，直到变化 < epsilon。

## 运行
```bash
python3 pagerank.py
```
输出示例网页 `1.html`–`4.html` 的排名（含一个 dangling 页面）。

## 文件
- `pagerank.py`：transition_model、sample_pagerank、iterate_pagerank
