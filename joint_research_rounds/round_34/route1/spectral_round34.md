# R34 谱线：用素数平方四阶能量支付一部分真实坏尾输出

轮次日期：2026-12-09，Asia/Shanghai。R33 冻结不改。**强哥德巴赫猜想仍未证明。**

## 0. 结果与准确范围

本轮继续 `NEXT33-BADLOWMODE`，没有重复 R33 的 cap 插值或小倍增停止。新用途是把真实素数平方标签的少碰撞性质作为四阶乘法能量，控制造成坏行的**极大素数平方删量**。

在 R32/R33 相同的 canonical matching 基本块、共同非退化窗口 ND、原 F/Q/Z、固定时间 \(\tau_*\)、原 \(\nu\) 和近 \(\delta\) 真素数硬来源内，取

\[
Z_1=X^{49/200}.
\]

令 \(E_{\mathrm{hi},p}\) 为原坏高行 E 中，在至少一侧由 \(\ell>Z_1\) 的平方删量超过原阈值八分之一所标出的行。本文证明

\[
|E_{\mathrm{hi},p}|\ll_\epsilon X^{6/25+\epsilon},
\tag{34.0a}
\]
\[
\boxed{
|\mathcal G^{T,M}_{E_{\mathrm{hi}}\leftarrow I_Y,\mathrm{hard}}|
\ll_\epsilon V_\nu^2 X^{159/100+\epsilon}<V_\nu^2X^{8/5}.
}
\tag{34.0b}
\]

这确实支付原坏尾输出的一个新子扇区。实际尾原子仍带原 \(\Lambda(d)\mu(n)\)，没有给它们加 \(\ell^2\mid n\) 条件。该条件只用于 R32 已定义的**辅助正删量**来选择行；若误加到真实尾的 n 上，会使 μ(n)=0，得到的是空源而非本结论。

与 R33 已付好尾输出合并，尾行在 \(G\sqcup E_{\rm hi}\)、主行在原全部高行时，费用仍小于 \(X^{8/5}\)。剩余坏尾行必由 \(X^{1/400}<\ell\le X^{49/200}\) 的中等平方删量超过明确阈值造成，见 §5。

另一项实际改进是保留非主字符后，对原先已经定义的**全部坏行事件**证明 \(|\mathcal B(p)|\ll_\epsilon X^{19/40+\epsilon}\)，不改变 G 或重新归一化 Q。这个行数改进仍不足以支付剩余坏尾低模，见 §6.2。历史完整 SOURCE、上游正质量、其它 \(\delta\) 与完整素数幂硬来源均保持开放。

## 1. 冻结原对象和坏行事件

实读本轮携带的 R33 主稿，SHA256 为
`dde5240102efe82653b765d27989897d21a770a5cab195ac69501d5c16a707c4`，并回读 R32 §§1、3、5–7 与 R30 的原一侧接口。所有推导使用同一个

\[
T_i\asymp X^{7/40},\quad M_i\asymp X^{1/2},\quad
B_i=T_iM_i\asymp X^{27/40},
\]
\[
H_i\asymp X^{13/40},\quad p\asymp X^{13/20},\quad
L_i=p/H_i\asymp X^{13/40}.
\tag{34.1}
\]

H 是物理尺度，L 是 Poisson 频率尺度。\(H_iL_i=p\)；其固定比例均保留。原窗口与 R31/R32 的共同非退化假设 ND 沿用；\(\tau_*\) 在该共同窗口中固定，因此两侧 \(U_i(\tau_*)\asymp B_i\) 的常数统一。本轮不对任意退化 cutoff 声称该下界。

真实单侧系数仍为 R32 (32.2)

\[
z_{i,d,n,h}(\tau)=\Lambda(d)\mu(n)
\rho_i(d/T_i)\eta_i(n/M_i)\widehat F_i(h/p;dn,\tau).
\]

canonical matching 只预删到 \(h_1/(d_1n_1)=h_2/(d_2n_2)=r\pmod p\)、r 为单位；其定义 F 时未加入近 \(\delta\) 删点。记 n₀=p−1，保持

\[
M_r=\sum_{\alpha:r_\alpha=r}\|b_\alpha\|_{C^1},\quad W_p=\sum_rM_r,
\quad F_r=W_p/n_0^2+(1-2/n_0)M_r,
\]
\[
Z_p=\sum_{r\in U_p}F_r^{-1},\qquad
Q_p=I-g_pg_p^*/Z_p,\quad (g_p)_r=F_r^{-1/2}.
\tag{34.2}
\]

这是 R32 声明的唯一低模投影情形；原块 Q=I 时本轮低模部分本来为零。没有删行重定义 Z。原权为

\[
\varpi_p=\nu(p)/(X\sqrt p),\qquad V_\nu=\sup_p|\varpi_p|.
\]

原子向量为 \(v_\alpha=\varpi_pQ_pe_{r_\alpha}b_\alpha/\sqrt{F_{r_\alpha}}\)。两侧实际子源的逐行 C¹ 正包络各至多 \(\mathcal K F_r\)，其中 \(\mathcal K\le4\) 固定。被估配对保留 R30 的 \(0<|\delta|\le\Delta\)、真素数标签、原内容与四条硬边；不声称已包含其它来源。

R32 的平方删量定义是去掉 μ²、改加 \(\ell^2\mid n\) 的正和。对固定 \(\tau_*\) 及任意 K，令

\[
R_{K,i}(r)=
\sum_{\substack{\ell\in\mathbb P\\K<\ell\le2K}}
\sum_{\substack{d\in\mathbb P,n,h\\\ell^2\mid n\\h\equiv rdn\ (p)}}
\log d\,|\rho_i(d/T_i)\eta_i(n/M_i)
\widehat F_i(h/p;dn,\tau_*)|.
\tag{34.3}
\]

R32 的原固定好行 G 是两侧总量 \(R_{>Z_0,i}\le U_i(\tau_*)/4\) 的交集，其中 \(Z_0=X^{1/400}\)，\(U_i(\tau_*)\asymp B_i\)。原高行集 \(I_Y=\{F>Y\}\)、Y=X^{1/5}，坏高行为 \(E=I_Y\setminus G\)。本文不改变这些集合的既定含义。

## 2. 真实平方标签的四矩和完整 Schwartz 频率

### 引理34.1：有限群的准确四阶限制界

设 \(\mathcal P\) 是不超过 2K 的正素数集合，\(8K^2<p\)。对任意复系数 \(a_\ell\)，乘法字符的归一化平均满足

\[
\boxed{
\frac1{p-1}\sum_{\chi\ (p)}
\left|\sum_{\ell\in\mathcal P}a_\ell\chi(\ell^2)\right|^4
=2\left(\sum_\ell|a_\ell|^2\right)^2-
\sum_\ell|a_\ell|^4.
}
\tag{34.4}
\]

**证明。** 字符正交把左侧展开成 \((\ell_1\ell_2)^2\equiv(\ell_3\ell_4)^2\pmod p\) 的四元组。两个正整数积 A、B 至多4K²，且 A+B<p；故同余只能给 A=B。真素数唯一分解只留下两种配对，四标签完全相同时重复计一次。带复系数展开即得精确公式。证毕。

这把 R33 的大倍增事实用作有限群 \(\Lambda(4)\) 型限制界；没有要求小倍增。特别在 \(|a_\ell|\le1\) 时，归一化四矩为 \(O(K^2)\)。本轮 \(\ell\ll\sqrt M\) 且 M≪p，故大小条件最终一致成立。

### 引理34.2：原 h 权的四矩

若 \(|c_h|\le C_A(1+|h|/L)^{-A}\)，并只取 p∤h，L≈√p，A 足够大的固定常数，则

\[
\boxed{
\frac1{p-1}\sum_{\chi\ (p)}
\left|\sum_{h\in\mathbb Z,\ p\nmid h}c_h\chi(h)\right|^4
\ll_\epsilon L^2X^\epsilon.
}
\tag{34.5}
\]

**证明。** 首先对 \(1\le h\le U\) 的有界系数，字符正交和绝对值上界给四矩至多

\[
J_p(U)=\#\{h_1h_2\equiv h_3h_4\pmod p:\ 1\le h_j\le U,\ p\nmid h_j\}.
\]

设 a=h₁h₂、b=h₃h₄。用除子数 \(\tau(a)\ll_\epsilon a^\epsilon\)，并对每个 a 数 \(b\equiv a\pmod p\)、a,b≤U²，得到自足上界

\[
J_p(U)\ll_\epsilon U^{2+\epsilon}+U^{4+\epsilon}/p.
\tag{34.6}
\]

同一界控制子区间及任意模长≤1的系数；负 h 单独变号。按 \(|h|\asymp2^jL\) 分层，在归一化字符 L⁴ 范数中用 Minkowski，每层至多固定倍数

\[
2^{-Aj}(2^jL)^\epsilon
\bigl((2^jL)^{1/2}+2^jL\,p^{-1/4}\bigr).
\]

L≈√p，使两项基准均为 \(O(L^{1/2}X^\epsilon)\)；j 的和在固定 A 足够大时收敛，包括 \(2^jL\ge p\) 的全部远频率。故得到 (34.5)。没有偷偷截去大 h，没有把主字符从此四矩中删除。证毕。

## 3. 大平方删量的真实行方差

为了不把 \(|\widehat F_i|\) 假装成乘法可分离权，先固定正主控。由原窗口的统一 Schwartz 衰减，有固定 C、A，使 (34.3) 至多 C 倍的

\[
\mathcal R_{K,i}(r)=H_i
\sum_{\substack{d\in\mathbb P\\cT_i\le d\le CT_i}}\log d
\sum_{\substack{\ell\in\mathbb P\\K<\ell\le2K}}
\sum_{1\le m\le CM_i/K^2}
\sum_{\substack{h\in\mathbb Z,p\nmid h\\h\equiv rd\ell^2m\ (p)}}
\beta_i(h),
\quad \beta_i(h)=(1+|h|/L_i)^{-A}.
\tag{34.7}
\]

常数只依赖固定原窗口；n=ℓ²m 的原支撑已作合法正扩大。m<p、d<p、ℓ<p，对大 X 均为 p 的单位。只需 K≤C√M；没有有效原平方标签的层不计。

### 定理34.3：均值和中心行二矩

令 \(\overline{\mathcal R}_{K,i}=(p-1)^{-1}\sum_r\mathcal R_{K,i}(r)\)。则

\[
\overline{\mathcal R}_{K,i}\ll B_i/K,
\tag{34.8}
\]
\[
\boxed{
\sum_{r\in U_p}
|\mathcal R_{K,i}(r)-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon \frac{H_i p B_i^2}{K^3}X^\epsilon.
}
\tag{34.9}
\]

**证明。** 每组 d,ℓ,m,h 只确定一个单位行 r，所以均值为四个正总权的乘积乘 H_i/(p−1)。用 \(\sum_{d\in\mathbb P,d\asymp T_i}\log d\ll T_i\)、标签数≤2K、m 数≤CM_i/K²、\(\sum\beta_i\ll L_i\)，及 H_iL_i=p，得到 (34.8)。

对乘法字符定义

\[
D(\chi)=\sum_{d\in\mathbb P,d\asymp T_i}\log d\,\chi(d),\quad
P_K(\chi)=\sum_{\ell\in\mathbb P,K<\ell\le2K}\chi(\ell^2),
\]
\[
M_K(\chi)=\sum_{m\le CM_i/K^2}\chi(m),\qquad
B_h(\chi)=\sum_{p\nmid h}\beta_i(h)\chi(h).
\]

行的乘法 Fourier 变换为这些因子的乘积（分母因子取共轭），因此完整 Parseval 在减去准确主字符后给

\[
\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
=\frac{H_i^2}{p-1}\sum_{\chi\ne\chi_0}
|D(\chi)P_K(\chi)M_K(\chi)B_h(\chi)|^2.
\tag{34.10}
\]

先只对真实 d 权和 m 取一致界
\(|D|\ll T_i\)、\(|M_K|\ll M_i/K²\)。随后在字符平均中对 P_K、B_h 用 Cauchy 和两个四矩，允许把非主字符子和扩大到全体：

\[
\text{右边}\ll_\epsilon
H_i^2T_i^2(M_i/K^2)^2\,(K^2L_i^2)^{1/2}X^\epsilon
=H_i^2B_i^2L_iK^{-3}X^\epsilon.
\]

用 H_iL_i=p 即为 (34.9)。主字符已在 (34.10) 精确剥离，最后四矩含主字符只是合法上界，不是遗漏均值。证毕。

整个证明只用于坏行事件的固定 \(\tau_*\)。原普通时间导数不进入这个事件；若换成任意固定阶原导数的正上包络，同一 Schwartz 论证也适用，但本文没有重新选取导数依赖的好坏行。

### 推论34.4：真正的极大平方异常行

令 \(R_{>Z_1,i}\) 是原正删量在 \(\ell>Z_1\) 的和，而非换成包络后的新定义。取

\[
\mathcal B_{\rm hi,i}(p)=
\{r:R_{>Z_1,i}(r,\tau_*)>U_i(\tau_*)/8\},
\qquad \mathcal B_{\rm hi}=\mathcal B_{\rm hi,1}\cup\mathcal B_{\rm hi,2}.
\tag{34.11}
\]

其中 \(Z_1=X^\beta\)、0<β<1/4 固定。按 K=2^jZ₁ 分层直到最大有效平方标签，每层使用 (34.7) 的同一固定正主控。均值和是 O(B_i/Z₁)=o(B_i)。中心 L² 范数用 Minkowski，\(\sum_j(2^jZ_1)^{-3/2}\ll Z_1^{-3/2}\)。于是对大 X，原事件蕴含正主控相对其均值偏离至少固定倍数 B_i，Chebyshev 给

\[
\boxed{
|\mathcal B_{\rm hi,i}(p)|
\ll_\epsilon H_i p\,Z_1^{-3}X^\epsilon,
\qquad
|\mathcal B_{\rm hi}(p)|
\ll_\epsilon X^{39/40-3\beta+\epsilon}.
}
\tag{34.12}
\]

这不是“平均素数 p”结论，而对每个原 p 一致。平均的是实际剩余行 r；真正用于选择行的正删量没有更改。β=49/200 给指数6/25。

## 4. 接回原硬配对：只支付同一个 Z 的低模

### 引理34.5：稀疏尾输出的原低模绝对价格

设 I、J 为固定于时间的原行集。对任意模长≤1的原子配对掩码，包括原四硬窗，秩一低模的实际绝对值至多

\[
\boxed{
2\mathcal K^2\sum_p|\varpi_p|^2\frac{|I_p||J_p|}{Z_p}.
}
\tag{34.13}
\]

**证明。** 原 Gram 中低模准确为
\(-1/(Z_pF_rF_s)\)。每个原子 \(\|b_\alpha\|_{H^1}\le\sqrt2\|b_\alpha\|_{C^1}\)。先对真实 H¹ 配对用 Cauchy，再将掩码绝对值上界为1，按两端行分别求原子正包络。每行各至多 \(\mathcal KF\)，从而得 \(2\mathcal K^2|I||J|/Z\)。这里付的是 \(\mathcal K^2\)，而非单侧能量接口的线性 \(\mathcal K\)；本 canonical 对象中它为固定常数。原 \(\nu\) 权平方和完整 Z 均未改变。证毕。

取 \(I_p=E_{\mathrm{hi},p}:=E_p\cap\mathcal B_{\rm hi}(p)\)、\(J_p=I_{Y,p}\)。R32 的原质量 \(W_p\asymp B_1B_2\) 与 Jensen 给 \(Z_p\gg p^2/W_p\)，因此低模费用保留权时为

\[
\ll\mathcal K^2\sum_p|\varpi_p|^2
\frac{W_p}{p}|E_{\rm hi,p}|
\ll_\epsilon\mathcal K^2X^\epsilon
\sum_p|\varpi_p|^2\frac{W_p(H_1+H_2)}{Z_1^3}.
\tag{34.14}
\]

再为统一核算使用 Vν、原模数数目 O(X^{13/20})，得到

\[
\boxed{\text{该低模硬配对}\ll_\epsilon
\mathcal K^2V_\nu^2X^{93/40-3\beta+\epsilon}.}
\tag{34.15}
\]

本步骤直接在硬窗上作原子绝对估计；没有使用 Fourier 逐壳绝对和，故没有新增 \(\theta^{-5/2}\) 或自由模式上确界费用。原 Fourier/Mellin 输入只在下面的恒等部分沿冻结接口使用。

原 Q 的恒等部分要求两端同一行，因 J=I_Y 包含 I，它等于 Q=I 的尾—主硬配对、两端行都选 I。R30 的原固定模式平均和薄边图对任意时间固定选择器适用，故该部分仍为

\[
\ll_\epsilon V_\nu^2X^{763/480+\epsilon}.
\tag{34.16}
\]

没有把整个 Q 替换成 I；只是按原准确的恒等项与秩一项分别估计。故一般固定

\[
\frac{29}{120}<\beta<\frac14
\]

时，(34.15) 与 (34.16) 均有相对8/5的严格幂余量。取 β=49/200，低模主幂为159/100，得 (34.0b)。这个结果同时包括原 \(E_{\rm hi}\leftarrow G\) 和 \(E_{\rm hi}\leftarrow E\) 两类主侧输入。

## 5. 仍剩哪些坏行：阈值和支集不改名

令

\[
R_{\rm mid,i}=R_{Z_0<\ell\le Z_1,i},\qquad
E_{\rm rem}=E\setminus\mathcal B_{\rm hi}.
\]

对于每个 \(r\in E_{\rm rem}\)，原坏行定义保证至少一个 i 满足
\(R_{>Z_0,i}(r,\tau_*)>U_i(\tau_*)/4\)；而 r 不在两侧高平方异常集合中，故对同一个 i 有
\(R_{>Z_1,i}\le U_i/8\)。准确相减得到

\[
\boxed{
E_{\rm rem}\subseteq
\bigcup_{i=1}^2\{r:R_{\rm mid,i}(r,\tau_*)>U_i(\tau_*)/8\}.
}
\tag{34.17}
\]

这是行选择的必要条件，不是说真实尾原子的 n 含中等平方。真实尾仍保留原 μ 和原重复标签结构；辅助正删量中 μ² 被移除，二者不可混同。

将 R33 好尾输出界与本轮新扇区相加，尾行在 \(G\sqcup E_{\rm hi}\)、主行在原全部高行的硬配对价格为 \(V_\nu^2X^{159/100+\epsilon}\)。尚未支付 \(E_{\rm rem}\leftarrow G\) 与 \(E_{\rm rem}\leftarrow E\)。所有选行均由既定 \(\tau_*\) 决定，未使 H¹ 的导数作用于移动掩码。

## 6. 其它机制的准入与停止

本节继续核查自归一化、停止时间及相关文献；本轮的实际新支付不依赖这些候选。

### 6.1 自归一化不能免费中心化真实坏行逆权和

de la Peña–Klass–Lai 的原假设是对所有实 λ，
\(\mathbb E\exp(\lambda A-\lambda^2B^2/2)\le1\)，或相应适应过程为超鞅。原 Lemma 1.4 以条件对称性供应该假设；Theorem 2.1 在它之上给混合指数界。

若尝试令 R 在有限原行上均匀，且
\[
A(R)=\operatorname{Re}\left(e^{i\phi}
1_E(R)C_T(R)/F_R\right),
\]
原有限值情形允许在 λ=0 求导；上述两侧 λ 假设必然推出 \(\mathbb EA=0\)。对所有 φ 使用则已要求原坏行复低模和的均值为零。原 μ 符号、正包络 F 和平方删量选行没有供应这种条件对称性。

可以人为给原子加独立 Rademacher 符号；因 F 使用绝对 C¹ 范数而不变，新的随机对象确实易于满足条件对称性，但其和不再是原实际 Möbius 和。也可以对抽样量减去其条件均值形成鞅差；被减去的漂移正是尚未估计的原逆权和。该迁移目前未准入，不能把概率浓缩对新对象的结论记为坏输出抵消。

这项停止针对精确的自归一化接法，不否定有真实算术中心化或可控漂移的将来应用。

### 6.2 中等平方：两种额外四矩分配和准确的非主修正

本节始终使用 (34.7) 的同一正主控、(34.10) 的准确中心化，以及原 \(U_i(\tau_*)\asymp B_i\) 阈值。令 \(K=X^\beta\)、\(m_K=\lfloor CM_i/K^2\rfloor\)，下式中的小幂吸收固定窗口与对数费用。

**第一种：把真 d 标签与素数平方标签一起放入四矩。** 若 \(T_i^2K^4\ll p\)，即固定 \(\beta<3/40\)，则所有四变量积均小于 p。同余
\(d_1d_2\ell_1^2\ell_2^2\equiv d_3d_4\ell_3^2\ell_4^2\pmod p\)
因而是整数等式。d 与 ℓ 的素数窗渐近不交，唯一分解分别保留无序 d 对和无序 ℓ 对。原 \(\log d\) 权通过 \(\sum_{d\asymp T_i}(\log d)^2\ll T_i\log T_i\) 支付，得到

\[
\frac1{p-1}\sum_\chi|D(\chi)P_K(\chi)|^4
\ll_\epsilon T_i^2K^2X^\epsilon.
\tag{34.18}
\]

此时仍对 m 用一致界，对 h 用 (34.5)。代入原 Parseval 给

\[
\frac1{B_i^2}\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon \frac{H_ip}{T_iK^3}X^\epsilon
=X^{4/5-3\beta+\epsilon}.
\tag{34.19}
\]

在所需无绕回范围内，这个指数严格大于23/40，未到直接原低模绝对费用需要的1/4。

**第二种：把 m 与 h 放入四矩。** 暂只用自足的全字符除子界 (34.6)，对 d 与 ℓ 取一致界。字符 Cauchy 给

\[
\frac1{B_i^2}\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon
\left(\frac{H_ip}{M_i}+\frac{H_i\sqrt p}{K^2}\right)X^\epsilon.
\tag{34.20}
\]

这里用的是
\(m_K^2+m_K^4/p\) 与 \(L_i^2\) 两个四矩；开根号后为
\(L_i(m_K+m_K^2/\sqrt p)\)。若 \(\beta\ge7/80\)，第一项主导，坏行幂为19/40。对全部 \(K\ge Z_0\) 作中心 L² Minkowski，可先得到粗的原坏行数
\[
|\mathcal B(p)|\ll_\epsilon
\left(\frac{H_ip}{M_i}\log^2X+\frac{H_i\sqrt p}{Z_0^2}\right)X^\epsilon
\ll_\epsilon X^{129/200+\epsilon};
\tag{34.21}
\]
两侧 i 的有限和省略在常数中。这已经改进 R32 的259/400，但仍非最终可得的行数。

**非主字符修正不可遗漏。** Ayyad–Cochrane–Zheng 的原 Theorem 2(i) 对任意整数 a、B>0 给
\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\left|\sum_{a<n\le a+B}\chi(n)\right|^4
\ll B^2\log^2p.
\tag{34.22}
\]
这里的非主条件是实质条件；不能将它改成包括主字符的式子。本文实际只需要 a=0、\(B=m_K<p\)。作者原文 p.2 给准确陈述，pp.4–9 用有限 Fourier、整数格点计数和 cube bound 完成证明；已实读这些页。见 §8 的版本与来源记录。

为使这里所用的 \(X^\epsilon\) 版不依赖引用细节，给出独立证明。对 \(1\le U<p\)，定义 \(I_U=1_{[1,U]}\)。当 \(U\le\sqrt p\) 时 (34.6) 已给全字符四矩 \(\ll_\epsilon U^2p^\epsilon\)。当 \(U>\sqrt p\) 时，对每个非主字符使用 Gauss 和完成式
\[
\sum_{m\le U}\chi(m)
=\frac{\tau(\chi)}p
\sum_{0<|v|\le(p-1)/2}\overline{\chi(v)}\widehat I_U(v),
\qquad |\tau(\chi)|=\sqrt p,
\tag{34.23}
\]
其中 \(\widehat I_U(v)=\sum_{m\le U}e_p(-mv)\)，故
\(|\widehat I_U(v)|\ll\min(U,p/|v|)\)。从 \(V_0=p/U\) 起对正负 v 分层，在每个字符 L⁴ 范数中用 Minkowski，再把非主子和扩大为全字符和。层长 \(V\asymp2^j p/U\) 的贡献由 (34.6) 控制为
\[
\ll_\epsilon p^{-1/2}U2^{-j}
\bigl(V^{1/2}+Vp^{-1/4}\bigr)p^\epsilon
\ll_\epsilon
\bigl(U^{1/2}2^{-j/2}+p^{1/4}\bigr)p^\epsilon.
\]
第一项几何可和；第二项只出现 O(log p) 层，且 \(p^{1/4}\le U^{1/2}\)。调整小幂，即得
\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\left|\sum_{m\le U}\chi(m)\right|^4
\ll_\epsilon U^2p^\epsilon.
\tag{34.24}
\]
式 (34.23) 不对主字符使用，故没有把其 \(U^4/p\) 贡献藏进误差。任意 m 相关权不能无条件替换这里的完整初区间；正包络 (34.7) 恰好供应所需初区间。h 端仍用 §2.2 的完整 Schwartz 四矩，不宣称 (34.22) 自动允许任意 Schwartz 或原多变量权。

在准确的 (34.10) 中，现对 m 与 h 的**非主**四矩用 Cauchy；h 子和仍可扩大到全字符。由于 d、ℓ 的一致界不变，得
\[
\boxed{
\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon \frac{H_ip B_i^2}{M_i}X^\epsilon,
\qquad Z_0\le K\ll\sqrt {M_i}.
}
\tag{34.25}
\]
对全部 dyadic K 用 Minkowski，只有 O(log X) 层；这些正主控的均值和仍为 \(O(B_i/Z_0)=o(B_i)\)。因此对 R32 已固定的
\(\mathcal B_i(p)=\{R_{>Z_0,i}>U_i/4\}\)、\(\mathcal B=\mathcal B_1\cup\mathcal B_2\) 有
\[
\boxed{\quad
|\mathcal B(p)|\ll_\epsilon
\sum_i\frac{H_ip}{M_i}X^\epsilon
\ll_\epsilon X^{19/40+\epsilon}.
\quad}
\tag{34.26}
\]
这是**同一原坏行事件**的更强估计；没有把包络定义的另一个坏集合充当原 G 的补集，没有改变 F、Z、Q 或固定 \(\tau_*\)。证明用正主控包含原事件，所得上界对原事件成立。

用 (34.26) 直接重估全部坏输出的秩一绝对配对，仅得到
\[
V_\nu^2 X^{27/20+19/40+\epsilon}
=V_\nu^2X^{73/40+\epsilon},
\tag{34.27}
\]
仍超过8/5。它也没有排除 R33 cap 插值的抽象饱和轮廓：其坏支撑量级 \(X^{3/8}\) 小于本轮允许的 \(X^{19/40}\)。这一比较只限制已分析的估计方法，不能当作原 Λ/μ 序列的下界。极大平方的 \(39/40-3\beta\) 行数在 \(\beta>1/6\) 反而更强，所以本轮真正已付的新硬扇区仍是 §§3–5，而非把 (34.26) 误记为全坏输出闭合。

## 7. 停止与重开条件

| 节点 | 已得到的内容 | 仍需的输入 |
|---|---|---|
| S34-SQUARE-L4 | 真素数平方的准确四矩、完整 Schwartz h 四矩 | 不重复把这一身份列为新候选 |
| S34-HI-ROWS | 每个 p 的极大平方异常行数 (34.12) | 中等平方区域不由这个幂次自动控制 |
| S34-HI-BAD-OUTPUT | 同一原 F/Q/Z 下新坏输出硬扇区，159/100 | 只限本稿原近 δ 真标签基本块；保留 Vν |
| S34-ALL-BAD-COUNT | 原全坏集合行数19/40，准确去主字符 | 绝对低模仍为73/40；不能代替剩余有符号或逆权联合估计 |
| S34-MID-OUTPUT | 原剩余坏行满足 (34.17) | 真实中等平方删量与坏逆权尾和的联合估计或有符号平均 |
| S34-SELF-NORMALIZED | 条件对称性/漂移门明确；尚未准入 | 原对象的算术中心化，而非人工随机符号 |
| S34-SOURCE | 历史完整来源仍开放 | 原子、F、Q、ν 及全部删点的完整对应 |

上游 \(\sum_{p,r}F^2\gg X^{27/10}/\log X\)、其它 δ、完整素数幂硬来源与逐偶数正性继续保留。本文没有为导子总账新增数值价格，没有修改旧轮、远程项目或 Lean。

## 8. 一手来源、适用量词与修正检索

1. A. Ayyad, T. Cochrane, Z. Zheng, *The congruence \(x_1x_2\equiv x_3x_4\pmod p\), the equation \(x_1x_2=x_3x_4\), and mean values of character sums*, **Journal of Number Theory 59 (1996), 398–413**, DOI [10.1006/jnth.1996.0105](https://doi.org/10.1006/jnth.1996.0105)。实读作者提供的 [14页全文](https://www.math.k-state.edu/~cochrane/research/xyuvmodp.pdf) 中 pp.1–9，特别 Theorem 2(i)、有限 Fourier 主字符分离及 §3 cube proof。初始检索将期刊写为 Acta Arithmetica，随后以作者出版目录和出版商记录纠正为 Journal of Number Theory。外定理本身给任意平移初区间的非主四矩及 log²p；本文的实际新应用只需未平移初区间，并另给 (34.23)–(34.24) 的自足小幂证明。

2. V. H. de la Peña, M. J. Klass, T. L. Lai, *Self-normalized processes: exponential inequalities, moment bounds and iterated logarithm laws*, **Annals of Probability 32 (2004), 1902–1933**, DOI [10.1214/009117904000000397](https://doi.org/10.1214/009117904000000397)。实读 [作者全文](https://sites.stat.columbia.edu/vp/selfnormalized.pdf) §1 的 canonical exponential assumption、Lemma 1.4 与 Theorem 2.1 及其 Gaussian-mixture 证明。本文仅借它精确检查自归一化的中心化输入；没有在原确定性 Möbius 行上供应条件对称性，因此未准入为新估计。

本轮反向检索包括上述 self-normalized 论文的 erratum/correction，以及 ACZ 作者/年份加 correction 的查询。检索结果未提供足以改变这里已读定理的修正；这只是本次检索覆盖，不声称证明不存在任何勘误。来源卡记录具体 URL、网页 ref、实际阅读范围及准入结论。有限证书只检查本轮新有限群恒等式、均值/方差归一化、原低模代数与有理指数；不将有限检验替代渐近证明。
