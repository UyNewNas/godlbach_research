# 主攻方向 2：Goldbach 专项 Ratios — 研究轮次索引

> **来源**：[研究原稿](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（2026-11-26 至 2026-11-29，第 1–31 轮）。  
> **归档方式**：以原始研究页为基准，按轮次边界切分正文，尽量保留完整数学推导、公式、注释与文献链接；第一轮为原稿顶部至第二轮前的正文，统一成果状态表独立归档。  
> **证明状态**：工作草稿；不得把「无条件推导」「依赖 GRH / Ratios 假设」「待证充分目标」混为已验证定理；未解决强哥德巴赫猜想，且未进行形式化验证。

## 逐轮全文

- [Round 01 — 固定权重及 Ratios 初始判据](./round_01.md)
- [Round 02 — 无条件短除子主项与有限长除子目标](./round_02.md)
- [Round 03 — 平方根附近的截断、交叉项消去与二次长尾](./round_03.md)
- [Round 04 — 完全互素归约、近对角消去与谱核检查](./round_04.md)
- [Round 05 — 无条件有限零点公式与 GRH 下的短谱窗口](./round_05.md)
- [Round 06 — 奇偶公共项消去、零点自配对常数与异标签相关下界](./round_06.md)
- [Round 07 — 低阶特征标消去与三重对数高度窗口](./round_07.md)
- [Round 08 — 中心零点消去、负层积分界与例外集之外的正余量](./round_08.md)
- [Round 09 — 正紧支撑标量核、精确自对角与短区间正余量](./round_09.md)
- [Round 10 — 单个有限 Ratios 积分与统一主弧正余量](./round_10.md)
- [Round 11 — 有限 Ratios 模型的完整校准](./round_11.md)
- [Round 12 — 真实正除子权相关、微位移障碍与完整局部中心化](./round_12.md)
- [Round 13 — 完成权的二点下界与 1/log N 尺度的原始 Ratios](./round_13.md)
- [Round 14 — 交叉下界与实际相关的统一量级](./round_14.md)
- [Round 15 — 非单位删除与固定正位移夹逼](./round_15.md)
- [Round 16 — 平方因子删除、真实 Liouville 分块与负移位零谱](./round_16.md)
- [Round 17 — 固定正移位窗重建素数权与共同短窗 Ratios](./round_17.md)
- [Round 18 — 固定四节点对角 Ratios 与真实 Euler 密度中的奇偶质量](./round_18.md)
- [Round 19 — 真实 Euler 曲率增强与复合数亏损的定量定位](./round_19.md)
- [Round 20 — 复位移有限 Ratios 桥梁与正因子单纯形中的奇偶自由度](./round_20.md)
- [Round 21 — 真实素数行的一阶亏损、对数导数 Ratios 与线性筛奇偶剖面](./round_21.md)
- [Round 22 — 正对数标记的实际评价与素数行密度定位](./round_22.md)
- [Round 23 — 小余因子排除与双长相关的定位](./round_23.md)
- [Round 24 — 中央薄层的增长素因子数截断与临界余因子层](./round_24.md)
- [Round 25 — 全中央薄层的总变差消去与标记区间推进至平方根附近](./round_25.md)
- [Round 26 — 实际剩余块的短 Möbius 化与唯一大素因子归约](./round_26.md)
- [Round 27 — 平方根临界边带的实际评价与短 Selberg 平方主界](./round_27.md)
- [Round 28 — 平方差正卷积与指数精度的临界窗口](./round_28.md)
- [Round 29 — 临界余因子的超平方根分布与实际筛上界](./round_29.md)
- [Round 30 — 倒数 Ratios 奇偶投影、实际平方因子误差与一级筛法的定量障碍](./round_30.md)
- [Round 31 — 倒数 Ratios 的精确卷积指数、有限 Mangoldt 层与阶乘尾](./round_31.md)

## 核心尚未完成的目标

按第 28–31 轮，继续估计完整实际带奇偶信息的剩余二次型，而非只计算模型最小值：

```math
(\lambda^{(0)})^{\mathsf T}\mathsf B_{N,J_*}\lambda^{(0)}
\le \frac{r_N}{2}+\frac{r_N(J_*+1)-1/12}{t},
\quad J_* =\lceil4\log t+4\log\log t\rceil.
```

该界尚未证明。详见 [STATUS.md](./STATUS.md) 与后续轮次，不应视作已证结论。

## 第 30 轮新增的审查说明

原 [Fouvry–Radziwiłł Theorem 1.1](https://arxiv.org/html/1811.08672) 的剩余类假设为 \(|a|\le X/3\)。第 29 轮研究稿对本题 \(a=N\) 的中心支撑推广 \(H_{FR}^{shift}\) 仍须独立验证。因此 66/17 只列为**在该推广完整成立时的条件性推论**；无需该推广的基础上界为 4。第 30 轮的倒数 Ratios 逐整数奇偶身份及平方幂替换另列，二者不依赖该推广。

## 第 31 轮进展

在原始实际短窗 `d <= N^(v/t)` 上，倒数 Ratios 系数被精确展开为 `B_delta = exp_*(-c_delta)`，其中 `c_delta(p^k)=(1-p^(-k delta))/k`。按素数幂标记数展开的前 `K=O_A(log t/loglog t)` 层提供任意 `t^(-A)` 精度的真实有符号相关近似。每层保留 `p+q*r_1*...*r_j=N` 与所有 Mangoldt 权；**实际单边相关上界仍未证明**。详见 [Round 31](round_31.md)。

