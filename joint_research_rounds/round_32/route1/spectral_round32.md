# R32 谱线：匹配频率内部的正质量、真素数格点平均与低模缺口

日期：2026-12-08，Asia/Shanghai。R31 全部冻结。**强哥德巴赫未证明。**

## 0. 问题、对象与当前结论

本轮直接进入 R31 的预匹配掩码内部。先限制两侧 Poisson 频率的剩余行相同，再逐原子中心化；不把完整未删频率块的正质量除以保留比例。对明确声明的 R39 分离基本块，本文证明内部正质量

\[
W_{\rm mat}\asymp B_1B_2,\qquad
\sum_{\alpha\in\rm mat}\|b_\alpha\|_{C^j}\ll_j B_1B_2.
\tag{32.0}
\]

真实 Λ 的素数幂和 μ 的平方自由支持均保留。关键是对真素数标签作二维格点平均：只有少数素数标签可对应短对偶向量；余下标签允许一致 Poisson 求和。先用全行密度大于1/2与逐行上界支付两侧严格正重叠，不假定两侧行独立；再用小素数平方并集估计和大平方尾的全行质量，得到除 \(O(pX^{-\zeta})\) 行之外的真实逐行下界，其中任意固定 \(0<\zeta<1/120\) 均可。

这支付了一个此前未支付的**匹配内部质量门**，并把保留完整 Q 归一化的好行低模费用降到常数。在既定近 δ、真素数标签硬尾—主子源中，好—好扇区据此得到 \(V_\nu^2X^{763/480+\epsilon}\) 的费用。其余行与非对称交叉仍未支付。匹配正矩阵变为对角矩阵，低模精确由其行缺口决定；本文给出可达的坏分布及一个可以继续攻击的大素数平方尾门。历史原 F 的同源等式仍未恢复；本轮对象不能直接代替旧包络。

## 1. 原基本块、预匹配与精确低模

继承 R31 已冻结的明确自由变量基本块。固定正比例尺度

\[
T_i\asymp X^{7/40},\quad M_i\asymp X^{1/2},\quad
B_i=T_iM_i\asymp X^{27/40},\quad
H_i\asymp X/B_i\asymp X^{13/40},\quad
p\asymp X^{13/20}.
\tag{32.1}
\]

记频率尺度 \(L_i=p/H_i\asymp X^{13/40}\)，与物理尺度 H_i 区别。所有隐常数可依赖固定比例和固定光滑窗口。

取正实轴固定紧支撑的光滑复值函数 \(\rho_i,\eta_i,\chi_i,f_i\)，定义

\[
F_i(k;dn,\tau)=\chi_i(k/H_i)f_i(dnk/(X\tau)),
\quad
z_{i,d,n,h}(\tau)=\Lambda(d)\mu(n)
\rho_i(d/T_i)\eta_i(n/M_i)\widehat F_i(h/p;dn,\tau).
\tag{32.2}
\]

时间 \(\tau\in[1,2]\)，Fourier 约定为 \(\widehat f(\xi)=\int f(x)e(-x\xi)dx\)。外部相位 \(e(Nr/p)\) 不参与普通时间微分。大 X 时正支撑内 d,n 均小于 p，故 p 不整除 dn。

令 \(s_i=h_i\overline{d_in_i}\pmod p\)，只保留 \(p\nmid h_i\)。**本轮预匹配掩码准确为** \(s_1=s_2\)。它之外没有预先加入近 δ、内容、方向或其它频率删点。随后被估计子源可以再选，但不能将那些额外删点带进本文的质量下界。

对匹配原子 \(\alpha\)，置

\[
b_\alpha(\tau)=\frac{z_{1,\alpha_1}(\tau)z_{2,\alpha_2}(\tau)}{p\tau},
\quad \omega_\alpha=\|b_\alpha\|_{C^1[1,2]},\quad
M_r=\sum_{\alpha:s_1=s_2=r}\omega_\alpha,\quad W=\sum_rM_r.
\tag{32.3}
\]

采用 \(\|b\|_{C^j}=\sum_{\ell\le j}\|b^{(\ell)}\|_\infty\)。这个原子范数约定固定不变。以下 n=p−1 不再表示 Möbius 标签。

预匹配之后按原 \(c_r(s)=1_{r=s}-1/n\) 中心化，正包络精确为

\[
\boxed{
F_r^{\rm mat}=\sum_s c_r(s)^2M_s
=\frac W{n^2}+\left(1-\frac2n\right)M_r.
}
\tag{32.4}
\]

它具有全部 n 个活跃行，只要 W>0。未中心化匹配子源仍满足
\(F_r^{\rm match}\le(n/(n-1))^2F_r^{\rm mat}\)。若原高谱投影只删除这个全行算子的唯一最低模，则

\[
Q=I-gg^*/Z,\qquad g_r=F_r^{-1/2},\qquad Z=\sum_rF_r^{-1}.
\]

写 \(m_r=M_r/W\)、\(t_r=n^2F_r/W=1+n(n-2)m_r\)，则

\[
\sum_rt_r=n(n-1),\quad t_r\ge1,
\qquad
\boxed{w_r=\frac{t_r^{-1}}{\sum_st_s^{-1}}.}
\tag{32.5}
\]

w 是这个一维低模的杠杆分数，准确等于 \(|g_r|^2/Z\)。原 R30 加权算子仍为

\[
B(I)=PF^{-1/2}QPF^{1/2}=P(I-w\mathbf1^T)P.
\tag{32.6}
\]

这里 P 必须是原先固定、与 τ 无关的行选择器。没有通过矩阵缩放重新选择 Q。

## 2. 真素数标签的短对偶向量只有少数例外

本节引理独立于 μ，也独立于 Goldbach。它将用于正权上界；μ² 的真实保留另在 §3 求平均并证明重叠。

### 引理32.1：二维本原方向的角序计数

设 p 为素数、r 为单位。矩形 \(|A|\le A_0,|B|\le B_0\) 内满足
\(rA\equiv B\pmod p\)、\(\gcd(A,B)=1\) 的非零整数点数至多

\[
2+\frac{8A_0B_0}{p}.
\tag{32.7}
\]

**证明。** 所有点及其相反点同时在矩形内。同一正射线上至多一个本原点。若全体共线，至多2点。否则按极角排列，连续两点的行列式为正且是 p 的非零倍数，所以每个由原点和连续两点形成的三角形面积至少 p/2。这些三角形内部不交，且都在凸矩形内，总面积至多4A₀B₀，得到所述界。此证明没有对全部格点误用本原点计数。

### 引理32.2：短对偶向量的真素数例外集

设 d 取固定区间 \([cT,CT]\) 内的真素数。给定 U,V,R≥1，假设

\[
RV<cT,\qquad CTRU<p,
\tag{32.8}
\]

且 \(\log(CTRU)/\log(cT)\) 有固定上界。称 d 为坏标签，若存在非零整数对 (v,u)，使

\[
rdv\equiv u\pmod p,\qquad |v|\le RU,\quad |u|\le RV.
\]

则

\[
\boxed{\#\{d\ \mathrm{bad}\}\ll1+\frac{TUVR^2}{p}.}
\tag{32.9}
\]

**证明。** 由 (32.8)，见证中的 u,v 均非零。把 (dv,u) 除以其整数 gcd，得到本原点 (A,B)。被除去的 gcd 不超过 |u|<p，故仍满足 rA≡B(p)。因 |u|<d 且 d 为素数，约分不会删去 A 的因子 d。该点落在 \(|A|\le CTRU,|B|\le RV\) 中。每个本原 A 至多有固定个不小于 cT 的素因子，因此 (32.7) 给 (32.9)。真素数假设在“约分后 d 仍整除 A”处确实使用；素数幂随后单独处理。

在本轮尺度取

\[
U=p/L=H,\qquad V=p/M,\qquad R=X^\sigma,
\quad 0<\sigma<1/80.
\tag{32.10}
\]

则 \(TUV/p=TH/M\asymp1\)，(32.8) 成立，坏标签数为 O(R²)。

### 引理32.3：在真素数标签上统一的二维 Poisson 求和

设 \(\Phi(u,v,y)\) 在 u,v 上固定紧支撑，v 的支持位于正实轴，在 y 上为 Schwartz；其固定阶导数范数一致有界。定义

\[
\mathcal P_r[\Phi]
=H\sum_{d\in\mathbb P}\log d
\sum_{\substack{n,h\in\mathbb Z\\h\equiv rdn\ (p)}}
\Phi(d/T,n/M,h/L),\qquad HL=p.
\]

则对任意固定 A>0，

\[
\boxed{
\mathcal P_r[\Phi]
=M\sum_{d\in\mathbb P}\log d
\iint\Phi(d/T,v,y)\,dvdy
+O_{A,\Phi}(BR^{-A}+pR^2\log X).
}
\tag{32.11}
\]

此式对所有 r∈U_p 一致，允许 \(\Phi\) 属于导数一致有界的固定参数族。

**证明。** 固定 d，格子 \(\Lambda_{rd}=\{(n,h):h\equiv rdn\pmod p\}\) 的行列式为 p。其对偶是 \((a/p,b/p)\)，满足 \(a+rdb\equiv0\pmod p\)。二维 Poisson 的零向量项为 \((ML/p)\iint\Phi\)。

对好标签，没有非零对偶点落在 \(|a|\le Rp/M,|b|\le Rp/L\)。在归一化坐标 \((Ma/p,Lb/p)\) 中，任意两点之差仍是对偶点，所以点间 ℓ∞ 距离大于 R。用互不相交的小正方形覆盖计数，半径2^jR的环内点数为 O(2^(2j))。Fourier 的固定阶 Schwartz 衰减给全部非零项 O_A(R^(−A))。乘 H 后每个好标签误差为 O_A(MR^(−A))；对 log d 求和给第一误差。

对坏标签，只作正绝对值上界。正支撑的 n 区间直径小于 p；d,r 是单位，因此每个 h 对应至多一个支持内 n。由 Schwartz 包络，单个 d 的原和绝对值至多 \(CH\sum_h(1+|h|/L)^{-3}\ll p\)。其零向量主项也至多 O(M)。用 (32.9) 和 log d 费用得到第二误差。证毕。

因为 B/p≈X^(1/40)，只要2σ<1/40，第二误差就是o(B)。这解释了本轮真实尺度中的严格余量。

对非负连续权（包括绝对值及固定时间区间上的有限阶导数上确界），只要有一致 Schwartz 主控和一致连续性，先用固定光滑正上、下近似，再令 X 增长，最后令近似误差趋零，即得 (32.11) 的 o(B) 版本。该次序不令光滑阶数随 X 增长；所用后续结论不声称已经优化出这一连续权版本的有效幂次误差。

## 3. 真实 μ² 标签下的两侧重叠，及 Λ 素数幂费用

### 3.1 单侧正频率行的准确上界与全行平均

由 k=H_i z 换元，写

\[
\widehat F_i(h/p;dn,\tau)
=H_i\widehat g_i(h/L_i;d/T_i,n/M_i,\tau),
\quad
g_i(z;u,v,\tau)=\chi_i(z)f_i((B_iH_i/X)uvz/\tau).
\]

令

\[
\Phi_i(u,v,y;\tau)
=|\rho_i(u)\eta_i(v)\widehat g_i(y;u,v,\tau)|,
\quad
U_i(\tau)=M_i\sum_{d\in\mathbb P}\log d
\iint\Phi_i(d/T_i,v,y;\tau)\,dvdy.
\tag{32.12}
\]

这里 d 仍取真实标签支撑内的真素数。定义其实际 μ² 正频率行

\[
A_i^{P}(r,\tau)
=\sum_{\substack{d\in\mathbb P,n,h\\h\equiv rdn\ (p)}}
\log d\,\mu(n)^2
|\rho_i(d/T_i)\eta_i(n/M_i)\widehat F_i(h/p;dn,\tau)|.
\tag{32.13}
\]

不含 μ² 的相同正和记作 \(A_i^{0,P}\)。由 (32.11) 及连续权近似，

\[
0\le A_i^P(r,\tau)\le A_i^{0,P}(r,\tau)
=U_i(\tau)+o(B_i)
\tag{32.14}
\]

对 r、τ 一致。没有把 μ² 当光滑函数送入 Poisson。

在所有非零 r 上求和，则每个合法 n,h 出现恰好一次，故普通平方自由加权计数和 h 的 Riemann 求和给

\[
\boxed{
\sum_{r\in U_p}A_i^P(r,\tau)
=\delta pU_i(\tau)+o(pB_i),\qquad
\delta=\frac6{\pi^2}>\frac12.
}
\tag{32.15}
\]

说明：\(\sum_{n\le y}\mu(n)^2=\delta y+O(\sqrt y)\) 给固定连续权的加权极限，且对本文紧参数族一致；h/L 的网格宽度趋零。被排除的 p 倍 h，其单侧总量为 O(H_iB_i)，相对于 pB_i 为o(1)。对 d 的和只使用真实正 log d 权，\(\sum_{d\in P}\log d\ll T_i\)。这些都是全行平均，尚无 μ² 的逐行下界。

沿用 R31 的**共同固定非退化窗口 ND**：存在共同 τ₀∈(1,2) 及每侧正点 (u_i,v_i,z_i)，使
\(\rho_i(u_i)\eta_i(v_i)\chi_i(z_i)f_i((B_iH_i/X)u_iv_iz_i/\tau_0)\ne0\)。比例变化时要求同一窗口、同一正下界一致。由连续性与普通素数定理，存在固定闭区间 J⊂(1,2)，使 \(U_i(\tau)\asymp B_i\) 在 J 上成立。仅在这样的 J 上，(32.15) 才可改写为相对误差 \((\delta+o(1))pU_i\)；在其它可能退化的时间参数上保留所写的加性误差。

### 3.2 密度大于1/2支付两侧重叠

对任何 0≤a,b≤1，有 ab≥a+b−1。将 (32.14) 以 \((1+o(1))U_i\) 归一化，再用 (32.15)，得

\[
\boxed{
\sum_{r\in U_p}A_1^P(r,\tau)A_2^P(r,\tau)
\ge(2\delta-1+o(1))(p-1)U_1(\tau)U_2(\tau)
\gg pB_1B_2\quad(\tau\in J).
}
\tag{32.16}
\]

这是两个有上界的边际质量的确定性重叠不等式；没有假定它们在剩余行上独立，也没有把两侧平均直接相乘。

于是按真实匹配原子及 (32.3)，

\[
W\ge\frac1p\int_J\tau^{-1}
\sum_r A_1^P(r,\tau)A_2^P(r,\tau)\,d\tau
\gg B_1B_2.
\tag{32.17}
\]

完整 Λ 源包含真素数子集，因此这个正质量下界允许保留素数幂；不是将它们从原和中删除。

### 3.3 任意固定阶导数上界与素数幂保留

对固定 j，将单个 \(\widehat F_i\) 换成其 C^j 范数，定义正行 \(A_i^{P,(j)}\) 及素数幂部分 \(E_i^{(j)}\)。固定时间导数的 Schwartz 主控允许再次用 (32.11)，给

\[
\|A_i^{P,(j)}\|_\infty\ll_j B_i,\qquad
\|A_i^{P,(j)}\|_1\ll_j pB_i,\qquad
\|A_i^{P,(j)}\|_2^2\ll_j pB_i^2.
\tag{32.18}
\]

对真正素数幂 d=ℓ^a、a≥2，不使用 (32.9)。其 log 权总和为 \(O(\sqrt{T_i}\log^2 X)\)。每个固定 d 仍有原行注入上界O_j(p)，全行总量则为 O_j(pM_i)。所以

\[
\|E_i^{(j)}\|_\infty\ll_j p\sqrt{T_i}\log^2 X,
\quad
\|E_i^{(j)}\|_1\ll_j pM_i\sqrt{T_i}\log^2 X,
\]
\[
\boxed{\|E_i^{(j)}\|_2^2\ll_j p^2M_iT_i\log^4 X
=pB_i^2\,\frac p{B_i}\log^4 X=o(pB_i^2).}
\tag{32.19}
\]

这里使用本轮严格比例 p/B_i≈X^(−1/40)。Leibniz 展开和行 Cauchy 给

\[
\sum_{\alpha\in\rm mat}\|b_\alpha\|_{C^j}
\ll_j\frac1p\|A_1^{P,(j)}+E_1^{(j)}\|_2
\|A_2^{P,(j)}+E_2^{(j)}\|_2
\ll_j B_1B_2.
\tag{32.20}
\]

结合 (32.17)，证明了 (32.0)。至少一侧为素数幂的正包络总量还有 \(O_j(B_1B_2X^{-1/80}\log^C X)\) 的上界。这只是本文匹配基本块的正包络结账，并未支付原物理硬窗中全部素数幂来源。

## 4. 匹配内部插值的准确收益与仍剩的低模门

R31 的固定阶复值时间插值现在可以**直接在 matching 掩码内部**使用，因为 (32.20) 给 \(W_{s+1}\ll_s W\)。其误差不再携带完整未删块与 matching 之间的质量比。

但节点主控变为对角正矩阵 \(\operatorname{diag}(A_{1,r}A_{2,r})\)，而非完整两侧的秩一矩阵。把它嵌回 (32.4) 不能自动获得 R31 的低秩平方根和界；对角掩码的费用仍在。以下直接保留准确低模概率 (32.5)，不把这个缺口藏进插值常数。

由 (32.0) 和 (32.4)，本轮匹配包络的地板和平均分别为

\[
F_r\ge W/n^2\asymp X^{1/20},\qquad
\frac1n\sum_rF_r\asymp X^{7/10}.
\tag{32.21}
\]

因此原 R29 切点 Y=X^(1/5) 处于两者之间，不能沿用 R31 完整包络“最终全部行高”的结论。

### 4.1 杠杆概率的准确费用与高行上界

记 \(\kappa_I^2=|I|\sum_{r\in I}w_r^2\)。由 (32.6)，

\[
\|B(I)\|_{\infty\to2}
\le\sqrt{|I|}\,(1+\kappa_I).
\tag{32.22}
\]

当 |I|≥2，取 I 上和为零的单位复相位向量，得到范数下界√|I|；再取全1向量，因 \(\sum_I w\le1\)，得到

\[
\frac{\|B(I)\|_{\infty\to2}}{\sqrt{|I|}}
\ge\max\left(1,\sqrt{(\kappa_I^2-1)_+}\right).
\tag{32.23}
\]

因此这里只知道 w 是概率向量不够，必须控制它的二次集中。全行时，所需有效支撑量为 \((\sum w_r^2)^{-1}\)，不是正行质量 M 的普通平均。

固定一行 \(t_r=t\)。对其它 n−1 行作 Jensen，得到尖锐单行界

\[
w_r\le\frac{n(n-1)-t}{n(n-1)+n(n-2)t}.
\tag{32.24}
\]

等号可由其它 t 完全相等取得。另一方面，\(\sum t_r^{-1}\ge n/(n-1)\)。对原高行 I={F>Y}，令 \(t_0=n^2Y/W\)，便有

\[
\kappa_I^2\le |I|/t_0,\qquad
\mathcal L_X\ll1+\sqrt{n/t_0}
\ll X^{1/4},\quad Y=X^{1/5}.
\tag{32.25}
\]

这里使用了本轮已经证明的 W≈X^(27/20)，所以 \(t_0\asymp X^{3/20}\)。这个上界优于任意概率向量的最坏费用，但仍不满足 R30 的 χ<1/80 门。

### 4.2 高行缺口反模型：普通平坦性仍不足

不能使用 M=0 的单行例子来否决高行方法，因为该行可能在 Y 以下。改取整数 2≤k≤n/4，定义

\[
t_r=k\quad(1\le r\le k),\qquad
t_r=\frac{n(n-1)-k^2}{n-k}\quad(k<r\le n).
\tag{32.26}
\]

准确有 t≥1、Σt=n(n−1)，所以它来自合法非负匹配对角质量
\(m_r=(t_r-1)/(n(n-2))\)。取 k≈2t₀，所有行均在 Y 之上；并且

\[
\max_rm_r\le2/n,\qquad
\sum_r|m_r-1/n|\le2k/n\longrightarrow0
\quad(k=o(n)).
\]

但 \(\sum t^{-1}\le2\)，前 k 行每个 w≥1/(2k)，故

\[
\kappa_{\rm all}^2\ge n/(4k),\qquad
\mathcal L_X\ge\sqrt{n/(4k)-1}\asymp X^{1/4}.
\tag{32.27}
\]

这说明 (32.25) 的主幂在这些已证明的正质量约束内可以达到，甚至在普通行质量趋于均匀时也能发生。它是抽象匹配包络反模型，**没有声称存在相应的真实 Λ／μ 原子族**。它仅禁止由总质量、单侧 cap 或普通正矩平坦度直接推出所需低模界。

## 5. 真正处理小素数平方：在匹配掩码内获得大多数行的下界

继续只对真素数 d 部分作正计数；完整 Λ 仍由 §3.3 保留。取

\[
R=X^\sigma,\quad Z_0=X^\zeta,\qquad
\sigma,\zeta>0,\qquad 2\sigma+3\zeta<1/40.
\tag{32.28}
\]

例如 σ=ζ=1/400 合法。任意固定 ζ<1/120 均可选择正 σ；这些指数在取 X→∞之前固定。

### 引理32.4：小素数平方的逐行并集上界

令 \(A_i^{[\ell^2]}(r,\tau)\) 表示 (32.13) 中去掉 μ²、改加 \(\ell^2\mid n\) 的正和。对全部素数 ℓ≤Z₀，

\[
\boxed{
\sum_{\ell\le Z_0,\ \ell\in\mathbb P}
A_i^{[\ell^2]}(r,\tau)
\le U_i(\tau)\sum_{\ell\le Z_0,\ \ell\in\mathbb P}\ell^{-2}
+o(B_i),
}
\tag{32.29}
\]

对 r、τ 一致。这里是平方除数的并集上界，允许重复计数。

**证明。** 写 n=ℓ²m，m 的尺度为 M_i/ℓ²。固定 ℓ 后，将引理32.2 的 r 换成 rℓ²、V 换成 ℓ²V；坏真素数 d 的数量为 O(1+ℓ²R²)。条件 \(RZ_0^2V<cT\) 由 (32.28) 保证，且其它短向量条件不变。二维 Poisson 主项准确为 U_i/ℓ²，每个坏 d 仍有 O(p) 行上界。对小素数 ℓ 求和，光滑权版本的总误差为

\[
O_{A,\Phi}\left(B_iR^{-A}+pR^2Z_0^3\log X\right)=o(B_i).
\tag{32.30}
\]

实际绝对值权用固定光滑正上近似；主项近似误差乘 \(\sum\ell^{-2}\ll1\)，因此不会额外乘 Z₀。先取 X 极限、再令近似误差趋零，得到 (32.29)。证毕。

这里明确计入了坏 d 的并集成本。只靠此证明，允许的小平方截断上限是任意 ζ<1/120；不能免费把 Z₀升到任意大幂。

### 引理32.5：大素数平方尾的全行质量和例外行数

令

\[
\mathcal R_{>Z_0,i}(r,\tau)
=\sum_{\ell>Z_0,\ \ell\in\mathbb P}A_i^{[\ell^2]}(r,\tau).
\tag{32.31}
\]

因为 n 在固定正比例 M_i 区间内，
\(\sum_{n\asymp M_i}\sum_{\ell>Z_0,\ell^2\mid n}1\ll M_i/Z_0+\sqrt{M_i}\ll M_i/Z_0\)。全 h 正质量至多 O(p)，所以

\[
\boxed{\sum_{r\in U_p}\mathcal R_{>Z_0,i}(r,\tau)
\ll pB_i/Z_0.}
\tag{32.32}
\]

这只是全行上界，不能写成逐行小量。

固定一个共同 ND 区间内的时间 τ*，并**此后不再随 τ 改变行选择器**。定义

\[
\mathcal B_i(p)
=\{r:\mathcal R_{>Z_0,i}(r,\tau_*)>U_i(\tau_*)/4\},
\quad\mathcal B(p)=\mathcal B_1(p)\cup\mathcal B_2(p),
\quad\mathcal G(p)=U_p\setminus\mathcal B(p).
\tag{32.33}
\]

由 U_i(τ*)≈B_i 和 Markov，不作任何独立性假设即有

\[
\boxed{|\mathcal B(p)|\ll p/Z_0.}
\tag{32.34}
\]

为保留明确常数，可用初等界

\[
\sum_{\ell\in\mathbb P}\ell^{-2}
\le \frac14+\frac19+
\sum_{n\ge5,(n,6)=1}n^{-2}
=\frac23\zeta(2)-\frac{23}{36}
<\frac{17}{36}.
\tag{32.35}
\]

最后一步仅需 \(\zeta(2)<5/3\)，例如前5项加积分余项即可验证；不依赖一个未经证明的素数平方和数值。

逐点不等式 \(\mu(n)^2\ge1-\sum_{\ell^2\mid n,\ell\in P}1\)，结合 (32.14)、(32.29)、(32.33)，在 r∈𝒢(p) 上给

\[
A_i^P(r,\tau_*)
\ge\left(1-\frac{17}{36}-\frac14+o(1)\right)U_i(\tau_*)
=\left(\frac5{18}+o(1)\right)U_i(\tau_*)
\ge\frac14U_i(\tau_*).
\tag{32.36}
\]

所以原匹配正行质量有真正的逐行下界

\[
\boxed{M_r\ge cB_1B_2/p\quad(r\in\mathcal G(p)),
\qquad |U_p\setminus\mathcal G(p)|\ll pX^{-\zeta}.}
\tag{32.37}
\]

证明是把每个 C¹ 原子范数在同一个 τ* 处取值，再对两侧实际正频率行相乘。这里只在已冻结的 τ* 处使用好行条件，不会对 H¹ 求导产生移动行掩码。

## 6. 原低模在大多数真实行上已付，例外与交叉仍须计费

### 定理32.6：保留全行归一化的好行低模界

仍用完整匹配 F 和其原 Q，不删行重定义低模。由 (32.4)、(32.0)，

\[
\sum_rF_r=(1-1/n)W\asymp B_1B_2,
\quad
Z=\sum_rF_r^{-1}\ge\frac{n^2}{\sum_rF_r}
\gg p^2/(B_1B_2).
\]

而 (32.37) 给好行 F_r≳B₁B₂/p。因此

\[
\boxed{w_r\ll1/p\quad(r\in\mathcal G(p)).}
\tag{32.38}
\]

对任意固定 I⊂𝒢(p)，

\[
\kappa_I^2=|I|\sum_Iw_r^2
\ll |I|/p\le C,
\qquad
\boxed{\|PF^{-1/2}QPF^{1/2}\|_{\infty\to2}\ll\sqrt{|I|}.}
\tag{32.39}
\]

完整 Λ 的素数幂始终保留在 F、Z、Q 中。证明使用的是完整正质量上界和真素数子源的行下界，没有根据素数幂总质量小而擅自断言 Q 稳定。

在本轮 canonical matching 基本块中，好行最终满足 F≫X^(7/10)>Y。因此可取实际高行与𝒢(p)的交集；该选择器与 τ 无关。对 R30 已准入的近 δ、真素数标签硬尾—主子源，K≤4、(32.39) 给 𝓛=O(1)，故

\[
\boxed{\left|\mathcal G_{\mathrm{hard},\mathcal G}^{T,M}\right|
\ll_\varepsilon V_\nu^2X^{763/480+\varepsilon}.}
\tag{32.40}
\]

这是一条真正的新好行扇区估计；好行数为 p−O(pX^(−ζ))。行选择器只在 R30 已证明允许的原行能量外使用，未塞进母序列的 Fourier 系数。原 V_ν 保留，原低模仍在全部行上归一化。

### 6.1 例外行不能因稀少就免费删除

目前只有 |𝒝|≪p/Z₀，没有它们的负矩或带符号费用。在实际高行中，(32.25) 仍可能给过大的价格。反模型 (32.26) 的 k≈X^(3/20) 个高行缺口远少于 p/Z₀，所以当前例外计数不排除它。

完整行配对还包含例外—例外、好—例外及例外—好。特别是不同选择器 I,J 的准确算子为

\[
B(I,J)=P_I(I-w\mathbf1^T)P_J.
\]

当 I∩J=∅ 时，

\[
\boxed{\|B(I,J)\|_{\infty\to2}=|J|\,\|w_I\|_2.}
\tag{32.41}
\]

对应的2→2范数为 \(\sqrt{|J|}\,\|w_I\|_2\)，不能与 (32.41) 的∞→2费用混用。

把原高行集准确写为 \(I_Y=\mathcal G\sqcup\mathcal E\)，其中 \(\mathcal E=\mathcal B\cap\{F>Y\}\)；好行最终全在高行内。原高行矩阵按此顺序为

\[
P_{I_Y}BP_{I_Y}
=\begin{pmatrix}
I_{\mathcal G}-w_{\mathcal G}\mathbf1_{\mathcal G}^T&
-w_{\mathcal G}\mathbf1_{\mathcal E}^T\\
-w_{\mathcal E}\mathbf1_{\mathcal G}^T&
I_{\mathcal E}-w_{\mathcal E}\mathbf1_{\mathcal E}^T
\end{pmatrix}.
\tag{32.42}
\]

记 g=|𝒢|、e=|𝓔|。Z 继续含全部原行，包括低于 Y 的行，故

\[
\|w_{\mathcal G}\|_2\ll p^{-1/2},\qquad
\|w_{\mathcal E}\|_2^2
\le\min(e/t_0^2,1/t_0),\qquad e\ll p/Z_0.
\tag{32.43}
\]

以下方向以左边为输出（尾侧）、右边为输入（主侧）：

| 块 | ∞→2 的准确值或上界 | 2→2 的准确值或上界 |
|---|---|---|
| 好←好 | O(√g) | O(1) |
| 好←坏 | \(e\|w_{\mathcal G}\|_2\ll\sqrt p/Z_0\) | \(\sqrt e\|w_{\mathcal G}\|_2\ll Z_0^{-1/2}\) |
| 坏←好 | \(g\|w_{\mathcal E}\|_2\) | \(\sqrt g\|w_{\mathcal E}\|_2\) |
| 坏←坏 | \(\sqrt e+e\|w_{\mathcal E}\|_2\) | \(1+\sqrt e\|w_{\mathcal E}\|_2\) |

F>Y 给出的 (32.43) 至多使逆向2→2成本为 O(X^(1/4))，坏块为 O(1+X^(1/4−ζ/2))。前述全高行反模型允许 k≈X^(3/20) 个集中行落在𝓔内，并使逆向成本达到 X^(1/4) 级；当前 |𝓔| 上界容得下这组规模。因此不能仅因例外集有幂比例稀疏就把它们删掉。

本文不把这些交叉项统一当作正平方，也不将小的2→2交叉价免费放进需要∞→2的 R30 接口。(32.40) 只计好—好扇区，其它三块与实际四硬窗结合的完整费用继续开放。

## 7. 继续可攻的准确大平方尾门

若能对本文真实非负行和证明，在同一固定 τ*、所有 p、r 上

\[
\boxed{\mathcal R_{>Z_0,i}(r,\tau_*)\le U_i(\tau_*)/4,
\qquad i=1,2,}
\tag{32.SQTAIL}
\]

其中某个固定 ζ<1/120、R 与 Z₀ 满足 (32.28)，那么𝒝为空，(32.36)–(32.40) 就扩到全部 canonical matching 行。该门是明确正算术量的局部上界，弱于逐行完整 μ² 渐近，也没有使用 Goldbach 正性校准常数。

目前全行平均尾 (32.32) 不能供应 (32.SQTAIL)。直接逐 n 取绝对值只给
\(\mathcal R_{>Z_0,i}(r,\tau_*)\ll B_iH_i/Z_0\)，在当前小平方截断范围仍远大于 B_i。若先把带重数的平方除数和改成“大平方至少出现一次”的并集指示，才可由无 μ² 行 cap 得到上界 \((1+o(1))U_i\)，仍达不到需要的 \(U_i/4\)。原来的 \(\mathcal R_{>Z_0,i}\) 含平方因子重数，最多由每个 n 的大平方因子数为 \(O_\zeta(1)\) 得到 \(O_\zeta(U_i)\)，不能写成常数1。这是一个实际计算过的停止信号。

继续研究必须对大 ℓ² 尾的真实行权保留 d、h 平均或建立新的平方同余计数，不能只引用单个剩余类的平方自由数分布标题。另一个可重开的输入是原例外行的负矩或有符号交叉估计，不必强求逐行大尾全部消失。

## 8. 来源、独立审查与全局边界

### 8.1 实际核读的一手来源及准入

以下来源用于核对跨领域机制与停机条件；核心引理的证明已在正文给出。完整版本记录、检索引用和失败的入口保存在 `spectral_round32_sources.json`。

| 原始来源、实读位置 | 本轮可用内容 | 明确不准入的推断 |
|---|---|---|
| Martin Henk, *Successive Minima and Lattice Points*, arXiv:math/0204158v1，Theorems 1.2–1.5、§2 与 Lemma 2.1；[全文](https://arxiv.org/pdf/math/0204158) | 用于检查格点数、逐次极小值和本原方向的区别；本文 (32.7)–(32.11) 另给二维完整证明 | 不把该文 Conjecture 1.4 当成已证定理，也不把所有格点数换成本原点数 |
| Drineas–Magdon-Ismail–Mahoney–Woodruff, *Fast Approximation of Matrix Coherence and Statistical Leverage*, JMLR 13 (2012)，Definition 1、Theorem 2；[全文](https://jmlr.org/papers/volume13/drineas12a/drineas12a.pdf) | 一维低模的杠杆分数准确为 (32.5)；集中程度直接决定加权投影费用 | 相对近似这些分数的随机算法不意味着真实分数平坦，更不意味着平方自由行下界 |
| Ramon M. Nunes, *A Note on the least squarefree number in an arithmetic progression*, arXiv:1605.03347v1，Theorem 1.1、Lemma 1.3、式 (19)；[全文](https://arxiv.org/pdf/1605.03347) | 提供可实际比价的平方同余短盒计数候选；下文逐项计费 | 单个剩余类平方自由数定理的 \(q\le Y^{25/36-\epsilon}\) 范围不包含本文 \(p\asymp M^{13/10}\)，不能按标题直接移植 |

对最后一项，若对素数平方 \(\ell\asymp X^\kappa\) 先把 \(d m\) 合并为 \(a\)，放松真素数 d 约束并保留除子上界 \(X^\epsilon\)，则 \(a\) 的长度为 \(X^{27/40-2\kappa}\)。固定 h 后要数 \(a\ell^2\equiv r^{-1}h\pmod p\)。该文短盒估计产生的两个候选为

\[
\min\{A^{2/3}K^{1/4},\ A^{1/4}K^{2/3}\}\,p^\epsilon,
\quad A=X^{27/40-2\kappa},\ K=X^\kappa,
\]

各候选还必须分别检查其短边条件。对 h 逐项绝对求和并乘回 H，使费用多乘 \(HL=p\)，得到幂次

\[
\frac{11}{10}-\frac{13\kappa}{12},\qquad
\frac{131}{160}+\frac\kappa6.
\tag{32.44}
\]

即使暂放宽所有短边条件，在 \(0\le\kappa\le1/4\) 内两者仍都大于目标 \(27/40\)。因此这种逐 h 绝对应用不足；这不否定保留 h 平均的双线性改进或别的平方同余方法。检索另核读 Nunes 的 arXiv:1602.00311v1 Theorem 1.2：其中是特定二次修改的 Kloosterman 核且有长度条件，本文没有建立从真实正行权到该核的完整变换，所以未将其当作已准入输入。

对 Henk 原文还执行了 correction/erratum 反向查询；未检得权威修正记录只表示本次检索未发现，并非不存在修正的证明。动态总仓库与其它前沿的刷新由根线统一执行，本线没有重复或推定结果。

### 8.2 可复现证据与停止、重启条件

配套有限证书 `spectral_round32_certificate.py` 使用整数和有理数核验本原方向、短向量约分保留真素数标签、matching 中心化、平方因子重数、概率低模与四块费用、以及全部明确有理指数。它不把有限数据当作 Poisson、一致渐近、素数定理或任意大 X 的证明；这些依据是正文的解析论证及明确列出的标准输入。

| 节点 | 本轮状态 | 继续条件 |
|---|---|---|
| S32-MATCH-MASS | 本文明确 canonical matching 基本块内已证 \(W\asymp B_1B_2\)、所有固定阶总导数 \(O_j(W)\) | 不允许悄悄预加其它频率删点或退化 cutoff |
| S32-GOOD-LOW | 对除 \(O(pX^{-\zeta})\) 行之外的真实行已证 \(w_r\ll1/p\)，且保留全 Q 归一化 | 原高行只在行能量层选择；不将选择器塞进母系数 |
| S32-GG-HARD | 同一 canonical 基本块的既定近 δ、真素数标签好—好扇区得到 (32.40) | \(V_\nu\) 及 R30/R28 来源条件全部保留 |
| S32-SQTAIL | 尚未证明 (32.SQTAIL)；当前例外行与反向交叉有明确成本 | 支付真实逐行大平方尾，或直接给坏行负矩/有符号交叉估计 |
| S32-SOURCE | 历史原 F、Q 与本文 canonical 构造的完整同源仍未恢复 | 提供完整原子、截断、预删除及权表的精确等式 |

本轮仍研究一个从 R39 明确重建的 canonical matching 包络。历史原子表、cutoff、预删除、F、Q、ν 的同源等式仍 OPEN。其它 δ、真实全部素数幂硬配对、完整物理四阶预算及逐偶数两素数表示也继续 OPEN。没有修改 R31、远程仓库或 Lean，也没有新增完整导子数值预算付款。
