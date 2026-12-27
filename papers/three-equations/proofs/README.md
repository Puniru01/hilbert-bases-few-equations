# 三等式的证明附件

[英文主稿](../paper.pdf) · [有限计算及复现](../checks/README.md) · [两等式论文](https://github.com/Puniru01/hilbert-bases-few-equations/blob/v1.0/papers/two-equations/paper.pdf)

These chapters supply the detailed proofs for the large determinant argument and the equality cases used in the finite search. Start with S17 for the former and S02 for the latter.

## 阅读顺序

1. [S17 第一节](S17.md) 的定理 1 给出统一的大行列式结论。先在列格中取基，才能把这里的最大子式与主稿的 D 对应。第二节调用 [T03](T03.md) 的高频集中、[T04](T04.md) 的保秩情形和 [T05](T05.md) 的降秩结构。
2. S17 第 3 至 5 节把问题化为余项估计 (7)，其中 [S05](S05.md) 处理收缩。第 6 至 8 节先处理有界投影、保秩和一维情形。第 9 至 15 节完成二维投影降秩的论证。[S15](S15.md) 是两次使用的循环群配平引理。T06 至 T09 保留较早的分层论证，统一版本以 S17 为准。
3. 小 D 的终点判定和大 D 中的提升都需要取等信息。参见 [S02](S02.md)、[A01 第 5 节](A01.md) 和 [B08 式 (30)](B08.md)。[五维稿定理 1 和 2](https://github.com/Puniru01/weak-hilbert-basis-higher-dimensions/blob/v1.0/papers/dimension-five/paper.pdf) 覆盖 S02 所用的全正容量低维结论。为保留逐节引用，[T20](T20.md) 收录两等式证明的中文版本，第 2、3、4 节分别对应两等式论文的引理 3、引理 4、命题 5。

章号保留自两轮研究。T、S 分别为第一、二轮标准型，B、A 分别为第一、二轮主线。无前缀的章号通常指本系列，记号和公式编号在各章内使用。正文附带的有限计算只覆盖主稿给出的小 D 范围。

## 分章索引

- [S17　17　三等式的大行列式精确界与高频列的余维](S17.md)
- [S15　15　用单列或双列配平一个循环群](S15.md)
- [S05　05　幺模矩阵中收缩一个正回路的测试估计](S05.md)
- [T03　标准型最坏比值的渐近递推](T03.md)
- [T04　高频核心不降秩时的精确排除](T04.md)
- [T05　降秩后高频列张满的精确界](T05.md)
- [T07　自由投影无界时的共同归约](T07.md)
- [T09　第二次归一化降秩](T09.md)
- [S02　02　等式秩二取等的整性](S02.md)
- [B08　八　等号时的整性提升](B08.md)
- [B26　二十六　三行标准型的坐标界、取等和整数规划的一个推论](B26.md)
- [T01　标准型中的多类行列式与最小零和序列](T01.md)
- [T06　自由投影一维且有界的精确界](T06.md)
- [T08　第二次归一化保持秩](T08.md)
- [T20　等式秩二的精确弱界](T20.md)
- [A01　二次接续一　前缀铺满和取等时的整数测试](A01.md)
