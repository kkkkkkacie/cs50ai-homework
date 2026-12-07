# CS50AI Project 2 — Uncertainty — Heredity

## 题目
根据一个家族中谁表现出某遗传特征，推断每个人的基因拷贝数（0/1/2）及是否表现特征的联合概率。

## 算法
- 基因先验：0 份 0.96、1 份 0.03、2 份 0.01；突变率 0.01。
- 父母传递概率：0 份→突变率；1 份→0.5；2 份→1−突变率。
- 特征概率由基因数决定：0→1%，1→50%，2→99%。
- 枚举所有基因数与特征指派，计算联合概率，过滤与证据不符者，归一化得后验。

## 运行
```bash
python3 heredity.py
```

## 文件
- `heredity.py`：joint_probability、update、normalize、inference
