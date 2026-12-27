# A sharp determinant bound for Hilbert bases with two equations

**两条独立等式下的 Hilbert 基精确行列式界** · Puniru · 研究预印稿 v1.0 · 2026-12-27

[英文论文 PDF](papers/two-equations/paper.pdf) · [LaTeX 源码](papers/two-equations/paper.tex) · [核验与编译](verification/README.md) · [引用](CITATIONS.md)

## 两条等式，任意实测试方向

设 A 是秩为 2 的两行整矩阵。取 Ah = 0 的非零非负整数解 h，要求逐坐标介于 0 与 h 之间的整数解只有 0 和 h。令 g(A) 为 A 的全部二阶子式的正最大公因数。给定实数行向量 b，在 A 下方追加 b 得到三行矩阵 B。

> **定理 1**　|bh| ≤ Δ(B) / g(A)，其中 Δ(B) 是 B 的三阶子式绝对值的最大值。

同一个界适用于 A 的全部 Graver 基元素。取 A 的三列为 (1, 0)、(0, 1)、(−1, −1)，各分量均为 1 的 h 和 b 使两边都等于 3。

证明在带有一个循环群分量的群中比较两组前缀和。对同一平移量下的配对按两个区间长度中的较小值加权，再把计数界转化为行列式界。

## 对任意维数的推论

设 U 是有 m 行、d 列的满列秩整矩阵，h 是锥 Ux ≥ 0 的不可分解非零整点。若 **m − d ≤ 2**，则对任意实数行向量 c，|ch| 不超过由 c 和 U 的任意 d−1 个不同行号的行组成的行列式的最大绝对值。

推论 2 允许 U 的列格不饱和。这里限制的是不等式条数与维数之差，维数 d 可以任意大。

## 与已有工作的关系

- [Henk、Kuhlmann 和 Weismantel，定理 1.1](https://arxiv.org/pdf/2110.02893v1#page=4)记载了 m ≤ d+1 时的强版本。他们在[第 12 页](https://arxiv.org/pdf/2110.02893v1#page=12)提出弱猜想。
- [Sissokho](https://arxiv.org/abs/2108.05886)证明了单等式情形的凸包定理。
- [Kuhlmann 和 Xu，引理 4(ii)](https://arxiv.org/pdf/2611.14052v1#page=9)给出了两等式的单坐标界。选取列格基后，单坐标界也可带有分母 g(A)。本文对任意实系数的整个线性组合给出同一个最大子式界。其凸包表示允许余子式向量与 h 异号，因此与该文附录 A 的强共形版本反例相容。

推导、文献核对、内部复核与写作使用了 AI 辅助。本文尚未经过外部同行评审或形式化验证，不主张已确认全球首创。

## English summary

For a rank-two integer matrix with two rows, every real linear functional on a Graver element is bounded in absolute value by the largest absolute three-column determinant after appending the functional, divided by the index of the column lattice. The bound is sharp. It implies the weak Hilbert basis conjecture in every dimension for cones defined by at most two inequalities more than the dimension, including nonsaturated presentations. The proof is analytic. This AI-assisted preprint has not undergone external peer review or formal verification.
