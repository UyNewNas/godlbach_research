# R35 谱线：八次矩把可付平方尾截断从 49/200 降到 41/200

日期：2026-12-09，Asia/Shanghai。接续联合 R34；旧轮冻结。**本轮没有完成强哥德巴赫猜想的无条件证明。**

## 0. 可直接复核的本轮结果

本轮在 R32–R34 已明确的 canonical matching 基本块内，保持共同非退化窗口 ND、同一固定时间 \(\tau_*\)、原 \(F,Q,Z,\nu\)、真素数标签及近 \(\delta\) 四硬窗不变。

R34 已付的极大平方坏尾选择器用 \(Z_{34}=X^{49/200}\)。本轮把它降低到

\[
\boxed{Z_{35}=X^{41/200}.}
\tag{35.0}
\]

对原正平方删量，以 \(\ell>Z_{35}\) 的删量超过 \(U_i(\tau_*)/8\) 标出的坏高行输出，证明同一原硬配对

\[
\boxed{
|\mathcal G_{E_{35}\leftarrow I_Y,\mathrm{hard}}^{T,M}|
\ll_\epsilon V_\nu^2 X^{159/100+\epsilon}.
}
\tag{35.1}
\]

严格余量仍为 \(8/5-159/100=1/100\)；但被支付的行集合包含 R34 已付集合，且允许额外的更小平方标签造成异常。关键是对真 \(d\) 标签、平方 \(\ell\) 标签分别用**包含模 \(p\) 绕回的八次矩**，对完整 Schwartz \(h\) 权用四次矩。在本轮高平方范围得到每个 \(p\) 一致的异常行数

\[
|\mathcal B_{>X^\beta}(p)|
\ll_\epsilon X^{13/20-2\beta+\epsilon},
\qquad \beta>1/5.
\tag{35.2}
\]

取 \(\beta=41/200\)，行数幂仍是 \(6/25\)。这属于原坏尾输出的一个扩大子扇区；不声称全部坏行消失。

另有一条**明确附加输入下**的迁移：若供应 Dirichlet GRH 对应的非主字符十二次矩，则可用六／六／十二／十二次矩把相同选择器截断降到 \(X^{3/50}\)。该推导在 §6 完整列出，外部 GRH 供应没有在本稿重建，故没有计入本轮自足无条件结论。即使供应接通，较小平方、历史 SOURCE 和其它原门依然开放。

## 1. 固定输入与量词

原参数为

\[
T_i\asymp X^{7/40},\quad M_i\asymp X^{1/2},\quad
B_i=T_iM_i\asymp X^{27/40},
\]
\[
H_i\asymp X^{13/40},\quad p\asymp X^{13/20},
\quad L_i=p/H_i\asymp X^{13/40}.
\tag{35.3}
\]

\(H\) 是物理尺度，\(L\) 是 Poisson 频率尺度。隐常数可依赖固定光滑窗及非退化下界；\(p\) 为原模数窗内的每个素数，不作“几乎所有 \(p\)”替换。所有行选择均在固定 \(\tau_*\) 决定，后续 \(H^1\) 导数不作用于选择器。

单侧真实原子是

\[
z_{i,d,n,h}(\tau)
=\Lambda(d)\mu(n)\rho_i(d/T_i)\eta_i(n/M_i)
\widehat F_i(h/p;dn,\tau).
\]

定义 canonical \(F\) 的预匹配只要求两侧 \(h_i/(d_in_i)\) 在模 \(p\) 同一非零行；不预加近 \(\delta\) 删除。完整匹配质量 \(W_p\asymp B_1B_2\)。写 \(n_0=p-1\)，

\[
F_r=W_p/n_0^2+(1-2/n_0)M_r,\quad
Z_p=\sum_rF_r^{-1},\quad Q_p=I-g_pg_p^*/Z_p,\quad
(g_p)_r=F_r^{-1/2}.
\tag{35.4}
\]

若某原块 \(Q=I\)，下文低模项为零。原权

\[
\varpi_p=\nu(p)/(X\sqrt p),\qquad V_\nu=\sup_p|\varpi_p|
\]

始终保留。原子向量为 \(\varpi_pQ_pe_rb_\alpha/\sqrt{F_r}\)；两侧真实子源逐行 \(C^1\) 正包络各不超过 \(\mathcal K F_r\)，canonical 对象有固定 \(\mathcal K\le4\)。

R32 已固定 \(Z_0=X^{1/400}\)，原好行满足两侧大平方正删量不超过 \(U_i(\tau_*)/4\)；原坏高行是 \(E=I_Y\setminus G\)，\(I_Y=\{F>X^{1/5}\}\)。本轮不重新定义原 \(G\)。

平方删量是把原正和中的 \(\mu(n)^2\) 移除，改加 \(\ell^2\mid n\) 的辅助量。**它用于选择行；真实尾仍带原 \(\mu(n)\)，没有加平方整除条件。** 把该条件加到真实尾会使 \(\mu(n)=0\)，不能当作支付。

## 2. 两个允许绕回的八次矩

记 \(\mathbb E_\chi=(p-1)^{-1}\sum_{\chi\bmod p}\)，均为全部乘法字符的归一化平均。令

\[
D(\chi)=\sum_{\substack{d\in\mathbb P\\cT\le d\le CT}}
\log d\,\chi(d),\qquad
P_K(\chi)=\sum_{\substack{\ell\in\mathbb P\\K<\ell\le2K}}\chi(\ell^2),
\]

其中 \(CT,2K<p\)。本轮大 \(X\) 一致满足此条件。

### 引理 35.1

\[
\mathbb E_\chi |D(\chi)|^8
\ll_\epsilon (T^4+T^8/p)X^\epsilon,
\qquad
\mathbb E_\chi |P_K(\chi)|^8
\ll K^4+K^8/p.
\tag{35.5}
\]

这里第二式的常数绝对；第一式只需对数损失，写成 \(X^\epsilon\) 便于统一。

**证明。** 展开 \(D^4\)，用 \(A=d_1d_2d_3d_4\) 收集系数 \(a(A)\)。由于四个标签是真素数，同一整数 \(A\) 的有序分解最多 \(4!\) 个，因此

\[
a(A)\le4!(\log CT)^4,\quad A\le (CT)^4,\quad
\sum_Aa(A)=\left(\sum_{d\asymp T}\log d\right)^4\ll T^4.
\]

字符正交给

\[
\mathbb E_\chi|D|^8
=\sum_{A\equiv B\pmod p}a(A)a(B).
\]

固定 \(A\)，区间 \(1\le B\le(CT)^4\) 的同余类至多 \(1+(CT)^4/p\) 个整数。先用每个 \(a(B)\) 的界，再对 \(a(A)\) 求和，得第一式。它没有把 \(A\equiv B\pmod p\) 错写成整数等式。

对 \(P_K^4\)，先收集未平方积 \(A=\ell_1\ell_2\ell_3\ell_4\)，系数 \(c(A)\le4!\)，\(\sum_Ac(A)\ll K^4\)，且 \(A\le(2K)^4\)。字符正交要求

\[
A^2\equiv B^2\pmod p.
\]

因 \(p\) 为素数，此条件等价于 \(B\equiv A\) 或 \(B\equiv-A\pmod p\)。每个符号各有至多 \(1+(2K)^4/p\) 个可能 \(B\)。对系数作同一计算得第二式。正负两支都计入；不要求 \((2K)^4<p\)。证毕。

主字符贡献 \(T^8/(p-1)\) 和平方字符可能造成的 \(K^8/(p-1)\) 都与 (35.5) 相容。不能从这个全字符式子删掉 \(T^8/p,K^8/p\) 两项。

### 引理 35.2：沿用完整 Schwartz 四矩

令

\[
B_h(\chi)=\sum_{\substack{h\in\mathbb Z\\p\nmid h}}
(1+|h|/L)^{-A}\chi(h)
\]

且固定 \(A\) 足够大，\(L\asymp\sqrt p\)。则

\[
\mathbb E_\chi |B_h(\chi)|^4
\ll_\epsilon L^2X^\epsilon.
\tag{35.6}
\]

这是 R34 已证明的引理；本轮不把它当新结果。其自足依据是短区间乘法能量
\(J_p(U)\ll_\epsilon U^{2+\epsilon}+U^{4+\epsilon}/p\)，再对正负 \(h\) 的全部 dyadic 层在字符 \(L^4\) 中用 Minkowski。它包括 \(|h|\ge p\) 的全部 Schwartz 尾，没有有限截断误差。

## 3. 对同一原正删量的新行方差

原 dyadic 删量 \(R_{K,i}(r)\) 由同一固定正主控支配：

\[
R_{K,i}(r)\le C\mathcal R_{K,i}(r),
\]
\[
\mathcal R_{K,i}(r)=H_i
\sum_{d\asymp T_i,\ d\in\mathbb P}\log d
\sum_{\ell\in(K,2K]\cap\mathbb P}
\sum_{m\le C M_i/K^2}
\sum_{\substack{h\in\mathbb Z,p\nmid h\\h\equiv rd\ell^2m\pmod p}}
(1+|h|/L_i)^{-A}.
\tag{35.7}
\]

\(C,A\) 由固定原窗口给出，和 \(p,r,K,X\) 无关。这里先对真实多变量 Poisson 权作正主控，再分离变量；没有把真实绝对值 Fourier 权假设为乘法可分离。

原支撑使 \(K\ll\sqrt{M_i}\)；无有效标签的层不计。\(d,\ell,m\) 均为模 \(p\) 单位。均值仍为

\[
\overline{\mathcal R}_{K,i}
=(p-1)^{-1}\sum_r\mathcal R_{K,i}(r)\ll B_i/K.
\tag{35.8}
\]

令 \(M_K(\chi)=\sum_{m\le CM_i/K^2}\chi(m)\)。准确减去主字符后，乘法 Parseval 是

\[
\sum_r|\mathcal R_{K,i}(r)-\overline{\mathcal R}_{K,i}|^2
=H_i^2\,\mathbb E_{\chi}
1_{\chi\ne\chi_0}|D(\chi)P_K(\chi)M_K(\chi)B_h(\chi)|^2.
\tag{35.9}
\]

对 \(M_K\) 只用 \(|M_K|\ll M_i/K^2\)。其余三因子使用指数 \(4,4,2\) 的 Hölder：

\[
\mathbb E_{\chi\ne\chi_0}|DP_KB_h|^2
\le(\mathbb E_\chi|D|^8)^{1/4}
(\mathbb E_\chi|P_K|^8)^{1/4}
(\mathbb E_\chi|B_h|^4)^{1/2}.
\]

非主子和扩大到全字符仅发生在这个上界；原中心化式 (35.9) 未变。

### 定理 35.3

对全部有效 \(K\)，有

\[
\frac1{B_i^2}\sum_r|\mathcal R_{K,i}(r)-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon
\frac{H_ip}{K^4}
(T_i^{-1}+p^{-1/4})(K+K^2p^{-1/4})X^\epsilon.
\tag{35.10}
\]

特别是 \(K\ge X^\beta\)、固定 \(\beta>13/80\) 时，因 \(T_i\gg p^{1/4}\)、\(K\gg p^{1/4}\)，得到

\[
\boxed{
\frac1{B_i^2}\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon \frac{H_i\sqrt p}{K^2}X^\epsilon.
}
\tag{35.11}
\]

证明将 (35.5)–(35.6) 代回 (35.9)，使用 \(H_iL_i=p\)、\(B_i=T_iM_i\)；没有其它算术输入。

R34 在相同对象上用平方标签四矩时所得为 \(H_ip/K^3\)。本式与它的比值为 \(K/\sqrt p\ll X^{-3/40}\)（在全部有效 \(K\ll X^{1/4}\) 内），因此确实给出新的幂节省，而非改变名字。

## 4. 异常行与原四硬窗重新结账

取固定 \(\beta\in(1/5,1/4)\)，\(Z=X^\beta\)。仍用原正删量定义

\[
\mathcal B_{>Z,i}(p)
=\{r:R_{>Z,i}(r,\tau_*)>U_i(\tau_*)/8\},\quad
\mathcal B_{>Z}=\mathcal B_{>Z,1}\cup\mathcal B_{>Z,2}.
\]

按 \(K=2^jZ\) 分层，正主控均值总和为 \(O(B_i/Z)=o(B_i)\)。中心行 \(L^2\) 范数用 Minkowski：

\[
\sum_j B_i(H_i\sqrt p)^{1/2}(2^jZ)^{-1}X^\epsilon
\ll B_i(H_i\sqrt p)^{1/2}Z^{-1}X^\epsilon.
\]

固定常数 \(C\) 的支配与 \(U_i(\tau_*)\asymp B_i\) 允许 Chebyshev，因此

\[
|\mathcal B_{>Z}(p)|
\ll_\epsilon (H_1+H_2)\sqrt p\,Z^{-2}X^\epsilon
\ll_\epsilon X^{13/20-2\beta+\epsilon}.
\tag{35.12}
\]

定义 \(E_Z=E\cap\mathcal B_{>Z}\)，主侧继续是原全部高行 \(I_Y\)。原低模绝对价格是 R34 引理 34.5：

\[
|\text{低模硬配对}|
\le 2\mathcal K^2\sum_p|\varpi_p|^2\frac{|E_Z||I_Y|}{Z_p}.
\]

由 \(|I_Y|\le p\)、\(Z_p\gg p^2/W_p\)，得到

\[
|\text{低模硬配对}|
\ll_\epsilon \mathcal K^2\sum_p|\varpi_p|^2
W_p(H_1+H_2)p^{-1/2}Z^{-2}X^\epsilon.
\tag{35.13}
\]

最后仅为统一价格使用模数数量 \(O(X^{13/20})\) 和 \(V_\nu\)，得到

\[
\boxed{
|\text{低模硬配对}|
\ll_\epsilon \mathcal K^2V_\nu^2X^{2-2\beta+\epsilon}.
}
\tag{35.14}
\]

原 \(Q\) 的恒等部分仍在同一行；用 R30 已准入的固定选择器接口，其价格为 \(V_\nu^2X^{763/480+\epsilon}\)。本轮没有重证该上游接口，也没有免除其来源范围。取 \(\beta=41/200\)，有 \(2-2\beta=159/100>763/480\)，于是 (35.1) 成立。选最终 \(\epsilon<1/100\) 可保留严格幂余量。

原 \(E_{34}=E\cap\{R_{>X^{49/200},i}>U_i/8\text{ 对某 }i\}\) 包含于本轮 \(E_{35}\)，因为降低下截点只增加正删量。故本轮不是以新集合替换掉旧义务，而是给原坏输出的一个更大子集付费。

## 5. 精确余项及无条件停止信号

令 \(E_{\rm rem,35}=E\setminus\mathcal B_{>Z_{35}}\)。在该集合的每一行，某一侧总大平方删量超过 \(U_i/4\)，而同一侧 \(\ell>Z_{35}\) 删量不超过 \(U_i/8\)。故

\[
\boxed{
E_{\rm rem,35}\subseteq
\bigcup_{i=1}^2
\left\{r:R_{Z_0<\ell\le X^{41/200},i}(r,\tau_*)>U_i(\tau_*)/8\right\}.
}
\tag{35.15}
\]

原全部坏行计数 \(X^{19/40+\epsilon}\) 没有被这个局部结果改成 \(X^{6/25+\epsilon}\)。本轮新的 \(6/25\) 只适用于 \(\mathcal B_{>Z_{35}}\)。

用当前八／八／四次矩和同一低模绝对价格，在 \(\beta=1/5\) 时恰为 \(X^{8/5+\epsilon}\)，没有严格余量；\(\beta<1/5\) 的价格更大。**停止的是这套明确矩分配加绝对低模的估计，不是原算术命题被证明不可能。** 重启需要例如：

- 原非主混合矩比 (35.11) 有进一步幂节省，并且在所需更小 \(K\) 一致；
- 原中等平方事件与 \(F^{-1}\) 的联合估计；
- 保留原硬窗、原 \(\Lambda/\mu\)、固定选择器及 Fourier/Mellin 费用的实际有符号低模控制。

不能通过丢掉 (35.5) 的模绕回项或主字符项，把现有证明延伸到不合法范围。

## 6. 外部高矩的准确迁移：只列供应依赖，不混入无条件账

新查到的 Dong–Wang–Zhang–Zhao，arXiv:2612.04883v1，Theorem 1.1 对满足明确乘法接近条件的 \(f\) 给 GRH 下高矩；本文仅用其 \(f=1\) 特例。为避免依赖新的推广，另直接核对原来源 Szabó，arXiv:2303.14561v1，Theorem 3（PDF p.3）：对于本轮素数 \(p\)，非主字符恰是本原字符；在相关 Dirichlet GRH 下，固定 \(k>2\) 有

\[
\mathbb E_{\chi\ne\chi_0}\left|\sum_{n\le U}\chi(n)\right|^{2k}
\ll_k U^k(\log p)^{(k-1)^2},\qquad 1\le U\le p.
\tag{35.HM}
\]

小 \(U\) 由平凡界补齐。外定理没有说任意原 \(\mu\)、素数指示或相关多变量权都满足此式；本节不会这样使用。

取 \(k=6\)。对本稿正主控的完整初区间 \(m\)，(35.HM) 直接适用。对 \(B_h\)，用单调正权的 Abel 求和以及非主字符整周期和为零：初和 \(S_\chi(U)\) 可化成余长小于 \(p\)，在字符 \(L^{12}\) 中有
\(\|S_\chi(U)\|_{12}\ll \min(U,p)^{1/2}(\log p)^{25/12}\)。
Minkowski 与 \(\int_0^\infty |((1+t/L)^{-A})'|\min(t,p)^{1/2}dt\ll L^{1/2}\)，给

\[
\mathbb E_{\chi\ne\chi_0}|M_K|^{12}
\ll_\epsilon (M_i/K^2)^6X^\epsilon,\qquad
\mathbb E_{\chi\ne\chi_0}|B_h|^{12}
\ll_\epsilon L_i^6X^\epsilon.
\tag{35.16}
\]

负 \(h\) 单独乘 \(\chi(-1)\)，费用固定。此证明保留全部 Schwartz 频率。

另一方面，\(T_i^3\ll p\)；若固定 \(\beta<13/60\) 且 \(K\ll X^\beta\)，则 \(K^3\ll p\)。真素数唯一分解与平方积的正负判别给全字符六次矩

\[
\mathbb E_\chi|D|^6\ll_\epsilon T_i^3X^\epsilon,\qquad
\mathbb E_\chi|P_K|^6\ll K^3.
\tag{35.17}
\]

在准确非主 Parseval 中对四因子用 Hölder 指数 \(3,3,6,6\)，得到

\[
\boxed{
\frac1{B_i^2}\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon\frac{H_ip}{B_iK}X^\epsilon
\ll_\epsilon X^{3/10}K^{-1}X^\epsilon.
}
\tag{35.18}
\]

这里只对非主 \(m,h\) 用高矩。\(D,P_K\) 的全字符六矩可用作较大上界，不能把 \(P_K(\chi)\) 当成对所有非主 \(\chi\) 的普通初区间和（例如 \(\chi^2=\chi_0\) 时会出错）。

选择 \(\beta_*=3/50\)、上截点 \(X^{41/200}<X^{13/60}\)。对 \(X^{\beta_*}<\ell\le X^{41/200}\) 的 dyadic 层用 (35.18)，高于后者用无条件 (35.11)，阈值分配与 Minkowski 同 §4。于是**在 (35.HM) 供应下**，

\[
|\mathcal B_{>X^{3/50}}(p)|\ll_\epsilon X^{6/25+\epsilon},
\]

同一低模价格仍是 \(159/100\)。一般门槛是 \(\beta_*>1/20\)，因为 \(27/20+3/10-\beta_*=33/20-\beta_*<8/5\)。

这是一项真实适配的条件迁移，不等于证明全部平方尾。更不意味着“GRH 自动推出 Goldbach”。本线没有运行 Alpöge–Claude 的证明、核对其完整声明闭包或把其验证公告当作本线已执行的验收。由根线决定是否另行接入已有外部证明供应；在此之前单独登记依赖。

## 7. 跨领域工具准入与 Shoal 更新

### 7.1 有限群 Hölder–Brascamp–Lieb 的使用边界

实读 Michael Christ，arXiv:1307.8442v1，Definitions 1.1–1.3、Theorem 1.1、Lemma 2.1、Lemma 3.1。它把有限阿贝尔群的多线性范数常数写成子群极值。映射到本轮乘法字符群并取所有同态为恒等映射、指数 \((1/4,1/4,1/2)\)，得到的恰是归一化 Hölder，常数为1。

有用的迁移是把每个标签的可证矩当作不同的范数预算，改用八／八／四分配，实际产生 §§2–4 的节省。仅由有限群结构不能再附送 \(p^{-\eta}\)：三个函数全为1就使归一化不等式取等号。本轮节省全部来自真实标签乘积计数，不来自把字符值当作独立随机变量。

这项审查同时给出停止：若只换一个更强名字的普适多线性不等式，仍没有新的算术矩，就不能删除其常数的子群障碍。本文的八次矩及新支付均另有自足证明，不依赖完整 HBL 定理。

### 7.2 Shoal 归约更新与本项目的映射缺口

实读 Shoal PR #229、#241 的原讨论及维护者验收记录：它们在 FamilyGRH 下把 S-3 的密度一判据归约到一个带符号左—左块的截断平均；#241 的合并记录为 0146f0f，验收 head 为 6651f62。该单个平均仍开放。这里没有自行运行其 Lean 或 Comparator，也没有读取到全部实现文件，因此不声称完成独立形式化复核。

“尝试让混合块从一个主块推出”值得借鉴，但不能直接把本文坏尾输出从已付好尾输出推出。一个直接的正性障碍如下：

原四硬窗掩码在原子对 \((\alpha,\alpha)\) 上为零，因为 \(h_iD_i-h_iD_i=0\)。若某个非对角硬配对不为零，那么其 Hermitian 二行压缩形如

\[
\begin{pmatrix}0&z\\\overline z&0\end{pmatrix},\qquad z\ne0,
\]

特征值为 \(\pm|z|\)。因此即使未掩码的 \(Q\)-Gram 正半定，硬窗后的非零核也不再正半定。不能直接用正块矩阵的混合块支配原则；需要针对原带符号掩码证明新的具体恒等式或估计。

这个反例审查只否决“把我们硬窗核免费当成正 Gram”的迁移，没有宣称 Shoal 自己用了这一步，也没有反驳其已记录的密度一归约。

## 8. 验证、来源与剩余清单

配套纯标准库脚本用整数／有理数检查：

1. 八次矩的有限群乘积计数，含真正模绕回及平方的正负分支；
2. 有理正权行和的准确均值、中心二矩，以及八／八／四 Hölder 的整数幂形式；
3. 原固定 \(Z\) 低模稀疏价格与所有有理指数；
4. 四硬窗零对角导致的正性障碍。

有限证书不证明任意大 \(X\) 的估计；一般证明在本文。未重编旧 Lean，未修改前轮。

主要原始来源：

- [R34 主稿，固定提交 ec256c41](https://github.com/UyNewNas/godlbach_research/blob/ec256c41eb9e0136901d3029aa2e7b66d47bccbe/joint_research_rounds/round_34/route1/spectral_round34.md)，连同 R32、R33；本轮实际回读全文相关证明。
- Michael Christ, *The optimal constants in Hölder–Brascamp–Lieb inequalities for discrete Abelian groups*, [arXiv:1307.8442v1](https://arxiv.org/html/1307.8442v1)，用于有限群范数及子群障碍审查。
- Barnabás Szabó, *High moments of theta functions and character sums*, [arXiv:2303.14561v1](https://arxiv.org/pdf/2303.14561)，Theorem 3 与 §2 的证明机制；期刊版 Mathematika 70 (2024), e12242，[DOI](https://doi.org/10.1112/mtk.12242)。本轮仅将其明确 GRH 输入下的初区间高矩用于 §6。
- Dong–Wang–Zhang–Zhao, *High moments of character sums and zeta sums with multiplicative weights*, [arXiv:2612.04883v1](https://arxiv.org/html/2612.04883v1)，实读 Theorem 1.1、Proposition 1.8 及来源。它提示新的检索入口；不把其任意权推广当作本稿已满足。
- [Shoal PR #229](https://shoal.club/shoal/goldbach-spectral-bridge/pull/229)、[PR #241](https://shoal.club/shoal/goldbach-spectral-bridge/pull/241)，外部验收状态及量词范围；剩余平均未证。

执行了关于 HBL、高矩论文的 correction/erratum 反向检索。没有检得改变本文所读陈述的原始勘误；这只是检索结果，不证明不存在其它修正。OpenAI 全库及 Alpöge 外部证明的统一刷新由根线记录，本线不重复声称全面扫描。

| 节点 | 本轮状态 | 下一条停止／重开条件 |
|---|---|---|
| S35-WRAPPED-L8 | 已证两类包含绕回的八次矩 | 不能删除主字符与平方字符允许的绕回价格 |
| S35-EXPANDED-HI | 原坏输出已付集合从截点 49/200 降到 41/200；总价仍159/100 | 仅 canonical / ND / 原近 \(\delta\) 真标签块 |
| S35-MID-OUTPUT | \(Z_0<\ell\le X^{41/200}\) 的异常仍开放 | 新非主混合矩、逆权联合信息或真实带符号估计 |
| S35-HM12-TRANSFER | GRH 供应下可降到3/50，完整推导已写 | 外部证明供应独立接通前不计自足无条件账 |
| S35-HARD-PSD | 免费正块支配不准入 | 针对原带符号硬窗的新恒等式或控制 |
| S35-SOURCE | 历史完整来源仍开放 | 原子／预删点／F／Q／\(\nu\) 的完整同源表 |

上游 \(\sum_{p,r}F^2\gg X^{27/10}/\log X\) 费用、其它 \(\delta\)、完整素数幂硬来源、\(V_\nu\) 供应及逐偶数素数对正性全部保留。**无条件全局结论未闭合。**

