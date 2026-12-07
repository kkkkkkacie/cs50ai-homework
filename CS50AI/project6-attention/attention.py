"""CS50AI Project 6 — Language — Attention

Scaled dot-product attention and multi-head attention implemented with the
standard library only (matrices are nested lists).

Formula: Attention(Q,K,V) = softmax(Q·Kᵀ / sqrt(d_k)) · V
"""

import math
import random


def matmul(a, b):
    rows, inner = len(a), len(a[0])
    cols = len(b[0])
    return [[sum(a[i][k] * b[k][j] for k in range(inner)) for j in range(cols)]
            for i in range(rows)]


def transpose(a):
    return [list(col) for col in zip(*a)]


def softmax(row):
    m = max(row)
    exps = [math.exp(x - m) for x in row]
    total = sum(exps)
    return [e / total for e in exps]


def scaled_dot_product_attention(Q, K, V, mask=None):
    d_k = len(Q[0])
    scores = matmul(Q, transpose(K))
    scaled = [[s / math.sqrt(d_k) for s in row] for row in scores]
    if mask is not None:
        for i in range(len(scaled)):
            for j in range(len(scaled[i])):
                if mask[i][j]:
                    scaled[i][j] = -1e9
    weights = [softmax(row) for row in scaled]
    return matmul(weights, V), weights


def random_matrix(rows, cols, seed=0):
    rng = random.Random(seed)
    return [[rng.uniform(-0.5, 0.5) for _ in range(cols)] for _ in range(rows)]


class MultiHeadAttention:
    def __init__(self, d_model=4, num_heads=2, seed=0):
        assert d_model % num_heads == 0
        self.d_model = d_model
        self.h = num_heads
        self.d_k = d_model // num_heads
        self.Wq = random_matrix(d_model, d_model, seed)
        self.Wk = random_matrix(d_model, d_model, seed + 1)
        self.Wv = random_matrix(d_model, d_model, seed + 2)
        self.Wo = random_matrix(d_model, d_model, seed + 3)

    def split_heads(self, x):
        """(n, d_model) -> list of h matrices (n, d_k)."""
        heads = []
        for head in range(self.h):
            start = head * self.d_k
            heads.append([row[start:start + self.d_k] for row in x])
        return heads

    def __call__(self, X, mask=None):
        Q, K, V = matmul(X, self.Wq), matmul(X, self.Wk), matmul(X, self.Wv)
        heads = []
        for q, k, v in zip(self.split_heads(Q), self.split_heads(K), self.split_heads(V)):
            out, _ = scaled_dot_product_attention(q, k, v, mask)
            heads.append(out)
        # concatenate heads
        concat = []
        for i in range(len(X)):
            concat.append([val for head in heads for val in head[i]])
        return matmul(concat, self.Wo)


if __name__ == "__main__":
    X = [[1.0, 0.0, 0.5, 0.2],
         [0.0, 1.0, 0.1, 0.3],
         [0.2, 0.2, 1.0, 0.4]]
    out, weights = scaled_dot_product_attention(X, X, X)
    print("Attention weights:")
    for row in weights:
        print(" ", [round(w, 3) for w in row])
    print("Attention output:")
    for row in out:
        print(" ", [round(v, 3) for v in row])
    mha = MultiHeadAttention(d_model=4, num_heads=2)
    print("Multi-head output:")
    for row in mha(X):
        print(" ", [round(v, 3) for v in row])
