# CS50AI Project 1 — Knowledge — Knights

## 题目
岛上的人要么是骑士（永远说真话），要么是骗子（永远说假话）。根据若干“A 说 ……”的陈述，判断每个人的身份。

## 算法
- 为每个符号 `X_is_knight` 建模。
- 对每条“S 说 P”：加入 `S_is_knight ↔ P`（骑士说真话，骗子说假话）。
- 用 `model_check` 穷举所有真值指派，检查 KB 是否蕴含 `X_is_knight` 或其否定。

## 运行
```bash
python3 knights.py puzzle.txt
# 或交互式
python3 knights.py
```
输入格式示例：
```
A says I am a knight
B says A is a knave
```

## 文件
- `logic.py`：命题逻辑表达式与 model_check
- `knights.py`：解析陈述、构造 KB、求解
