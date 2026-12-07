# CS50AI Project 6 — Language — Attention

## 题目
实现 Transformer 的核心：缩放点积注意力与多头注意力。

## 算法
- `Attention(Q,K,V) = softmax(QKᵀ / √d_k) V`
- 多头：分别用 Wq/Wk/Wv 投影到 h 个头，每头独立做注意力，拼接后用 Wo 投影回原维度。
- 纯 Python 实现矩阵乘法、转置、softmax，无第三方依赖。

## 运行
```bash
python3 attention.py
```

## 文件
- `attention.py`：scaled_dot_product_attention、MultiHeadAttention
