# CS50AI Project 6 — Language — Parser

## 题目
用上下文无关文法判断句子是否属于该语言，并输出语法树。

## 算法
- 文法需转为 CNF（每条规则为 A→BC 或 A→"word"）。
- CYK 动态规划：`table[(i,j)]` 存所有能生成 `words[i:j]` 的非终结符。
- 对每种分割 k，若 `table[(i,k)]` 与 `table[(k,j)]` 中有满足 A→BC 的组合，则 A 加入 `table[(i,j)]`。
- 最终 `S ∈ table[(0,n)]` 表示句子合法；用 back 指针重建语法树。

## 运行
```bash
echo 'the dog chases the cat' | python3 parser.py rules.txt
```
`rules.txt` 是随附的小型 CNF 示例文法。

## 文件
- `parser.py`：规则加载、CYK、语法树输出
- `rules.txt`：示例文法
