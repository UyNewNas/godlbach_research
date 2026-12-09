# 53.1 谱线：共同真实标签整除频率的混合格子矩

日期 2026-12-09。基线 b6c66c6e77f8f2c94ac5353d69b055a2a9c68fb6。60/40 仅研究重点，非实测算力。其它三线原冻结条件不变。NOT_PROVED。

## 原域与结论

继承 R32 (32.1–4) 完整 canonical 固定可分离光滑窗、共同 ND、真实 Lambda(d)mu(n)、b_alpha=z1 z2/(p tau)、原 F/Q/Z、R42 恢复的 nu_H、R48 互素 Mertens、R49 无额外 log 的大筛。H=X^(13/20), B=X^(27/40), T=X^(7/40), M=X^(1/2), L_f=X^(13/40), L=log X, w=log L，p~H，tau=N/X。各侧固定比例。原相位 e(Nr/p)，外权 nu_H(p)/X。历史完整 SOURCE OPEN。

取原实际非零匹配子源 E：d1|h1,h2（d1 为第一侧原完整 Lambda 标签，允许素数幂）；写 h1=d1 a j,n1=b j,gcd(a,b)=1,b>0,a!=0,j>0，令 K=M/b，要求 K>=exp(w^3)。选择依赖 d1,a,b 而不依赖实际 j；不加额外 s 或 delta cutoff，不要求 d2=d1 或 d2|h2。证明任意固定 A>0，
\[
\sum_{X\le N\le2X}|Z_E(N)|^4\ll_A L^{-A}.
\tag{53.1.1}
\]
这里 Z_E 未投影；原全行 Q 恢复再付 O(X^-1/5)（也可吸收进任意固定 log 节省）。交换两侧同理。各自真实子源的交集不得重复计费；若要并集，只能用保留完整倍数结构的分解或另证交集。本稿只分别给两个方向。

R52 双 K_i>=T 和双 d_i|h_i 域已付，不重计。本轮原 K1~T K，允许第二侧 K2<T 且 d2 不整除 h2，非零本原指标 s 可有自然上界正幂；不证明新增域占全部质量显著比例，也不证明存在某个正幂 s 的渐近正密度。不能从本估计推一般双短、一般自然频率或未知掩码。

## 1. 完整第一侧真实倍数分离

写 h2=d1 v2, D2=d2 n2。第一侧 D1=d1 b j，原匹配行 r=a inverse(b) mod p，第二侧 v2≡(r inverse(d1))D2 mod p。原非零条件
\[
h_1D_2-h_2D_1=d_1j(aD_2-d_1bv_2)\ne0 .
\tag{53.1.2}
\]
固定 d1,a,b,D2,v2,d2,n2 后，与 j 无关；p∤j 由 n1<p 自动。原 mu(bj)=mu(b)mu(j)1_(j,b)=1 的互素指标形式（即 mu(b)mu(j) times indicator gcd(j,b)=1）。原 j~K 的完整光滑和，R48 (48.1.2) 在 K>=exp(w^3) 给任意固定 log 节省。固定 d1 及第一方向，除 Lambda(d1) 与物理 H1 外的第一侧 C1 和
\[
\ll_{A,R} K L^{-A}(1+|a|d_1K/L_f)^{-R}.
\]
原 smooth weight 和时间导数的 j 总变差由 R40/R48 同一 Schwartz/Abel 论证控制。若 b 非平方自由，两边均零。没有把任意 j 耦合掩码塞进此和。

对 J=1,2,4,... 按 max(1+|a|d1 K/L_f,1+|h2|/L_f)~J 分层（第一项用固定 K，而不是实际 j）。在固定第一方向和第二伙伴上这一层与 j 无关，故不破坏相消。两侧 Schwartz 给任意固定 J^-R；原 H1H2/p~1。

## 2. 非退化混合格子伙伴数

固定 p,r,d1,J。所有第二侧约化物理列 (D2,v2) 处在 |D|<<B, |v|<<J L_f/T 的盒及格子 v≡(r/d1)D mod p。第一侧 (D1, h1/d1)=(d1 b j,a j) 在同一盒同一格；若存在原非零配对，盒内确有两个线性独立点。R39 §2 的非退化格点计数给全部候选列
\[
\ll 1+B J L_f/(Tp)\ll TJ.
\]
若无非零配对，对应贡献为零。R38 §5 每物理 D 的完整 Lambda 标签重数 O(1)，故第二侧除 H2 外正 cap O(T J L)，并可在固定第一方向上排除共线伙伴。绝不假设第二侧 mu 相消。

第一侧用较小格子
\[
S_r(J)=\#\{(n,v):1\le n\le C M,\quad 0<|v|\le C J L_f/T,\quad v\equiv rn\bmod p,\ p\nmid nv\}.
\]
C 足够大的固定常数，包含各侧固定比例窗。第一侧每本原方向计数权 K=M/b 可由其扩展完整整数倍数个数 O(K) 且下界 >>K 控制：取整数 j in [K,2K]，点 (bj,aj) 在扩展盒中，p∤j 因 2M<p；方向间点不交。K>=exp(w^3) 避免小 K 取整。故 sum_{first directions} K<< S_r(J)，未要求这些扩大后的点是真实 mu 支持。

对 d1 用真实 Chebyshev sum Lambda(d1)<<T，第二标签 O(L) 由任意 log 节省吸收，得到真实慢行
\[
\|C_{pr,J}\|_{C^1}\ll_{A,R}T^2 J^{1-R} L^{-A} S_r(J).
\tag{53.1.3}
\]

## 3. 小格子的二阶矩

由每点唯一单位行及盒体积，sum_r S_r(J)<< M J L_f/T ~pJ。对 sum_r S_r(J)^2 分成有序非共线与共线对。非共线存在的行其盒内全部点 O(1+M J L_f/(Tp))=O(J)，故总非共线对数 O(pJ²)。共线对按 primitive (a,b) 唯一分组，n>0, v!=0。每方向的倍数上界 K'=min(CM/b,CJ L_f/(T|a|))<=CM。按 K'~2^k 层，候选方向数 << M J L_f/(T(2^k)^2)，每方向配对数 O((2^k)^2)。对 O(log X) 层求和为 O(pJ L)。因此
\[
\sum_r S_r(J)^2\ll p(J^2+JL).
\tag{53.1.4}
\]
此证明不把有许多共线点的退化行误作非退化盒。J 可任意大，第一坐标 n<p，倍数尺度仍 O(M)，故共线 log 层数不随 J 增长。所有高频尾由 J^-R 完整结算。

由 (53.1.3–4) 和 Minkowski 对 J 求和，任意固定 A 得
\[
\sum_r\|C_{pr}\|_{C^1}\ll_A pT^2 L^{-A},\qquad
\sum_r\|C_{pr}\|_{C^1}^2\ll_A pT^4 L^{-A}.
\]
R42 原权 sup nu_H<<1/H，sum_prime nu_H<<1/L, sum_prime nu_H²<<1/(HL)，无重新归一化。pT²~X，故点值任意 log 节省。R49 计数大筛与慢系数 C1 分解给二阶 << (H²/X²)(HL)^-1 H T^4 L^-A，因 H²T^4=X² 同样任意 log 节省。点值平方乘二阶得 (53.1.1)。原固定好坏行可在聚合后、Q 前乘选择器，不增上述矩。原 Q 全行恢复的常值低模由 R39/R42 Ramanujan 消费者 O(X^-1/5)；不在恢复后另删 r。

## 4. 一般主体接入失败与停止

检索 Kowalski–Michel–Sawin, Bilinear forms with Kloosterman sums and applications (Annals 2017, https://annals.math.princeton.edu/2017/186-2/p02) 及 2026 Kloosterman fractions arXiv:2601.00292 的摘要/索引（非完整定理审查）。一般原匹配 h1D2≡h2D1(p) 把两侧标签与频率共同约束，未获得合法的独立系数双线性逆元核或足够计数四阶消费者；不能把任意乘积型系数的估计免费用于这个耦合支持。仅新增上述真实混合格子子源。保持 R45–52 全部停止/重启条件；不围绕共同整除或内容阈值反复微调。一般双短自然频率、真实双 Mobius 相关、历史同源/外部条件仍 OPEN。有限诊断只检验整数恒等式和二阶计数分区，无 Lean、独立审查或同行评审。
