# R31 谱线：原包络追溯、逐原子中心化与时间采样控制低模

日期：2026-12-08，Asia/Shanghai。R30 全部冻结。**强哥德巴赫仍未证明。**

## 0. 本轮结论与准确范围

本轮先核查真实来源，而非再证明 R30 的一侧包络引理。核查结果是：历史 R35 保存了 \(F=\sum_\alpha\|b_\alpha\|_{C^1}\) 与谱算子，但没有保存足以将全部历史原子与 R39 完整中心化逐项识别的定义。历史原 \(K_X\)、原低模及 SOURCE 不能因此登记为已付。

在这一边界内，本轮得到一个新的、可独立证明的正向结果。对 R39 已明确的分离自由变量基本块，**若明确采用其逐 Poisson 原子中心化包络，且在定义此包络前没有额外频率删点**，则：

1. 匹配子源的包络比较满足
   \[
   K_X\le\left(\frac{p-1}{p-2}\right)^2\le4.
   \]
2. 全部 \(p-1\) 行自动活跃，原谱算子的唯一最低模确为逆平方根向量。
3. 通过实际时间函数的高阶采样和非负可分离上界，对任意固定行选择器 \(I_p\) 有
   \[
   \|P_pF^{-1/2}Q_pP_pF^{1/2}\|_{\infty\to2}
   \ll_\varepsilon \sqrt{|I_p|}\,X^\varepsilon.
   \tag{31.0}
   \]
   因此在这个**明确包络的基本块**内，R30 的近 \(\delta\)、真标签硬尾—主局部门扩展到其原秩一低模投影，仍为 \(V_\nu^2X^{763/480+\varepsilon}\)。

这里的包络是一个从头声明、可计算的对象，不是对历史原 F 的替换。证明完成后仍保留独立停止节点：历史原子划分、历史删点与该包络是否相同；以及用该包络时上游正质量 \(\mathcal U=\sum F^2\) 的费用。不能把一个较大的新包络带来的局部便利当作原物理四阶目标已支付。

## 1. 历史来源实际核读

R30 最终谱稿 SHA256 为
\[
\texttt{b1b519a8f6c85531778a9dc477e176f1d3ae0c580ec5c7c3f271e61cdfbe3d5d}.
\]

本轮经 GitHub 接口重新查询路线分支，当前头仍是
\[
\texttt{64c7cca1269290bbaaf85ddaa6a3ddeda4a31952}.
\]
完整树返回43项且未截断。本轮实际读取历史 R15–R26、R28–R34，并重读本地完整 R35、R36 与 R39 Poisson 附录；树清单不代表逐字读过所有38轮。具体原文和 blob 哈希存于 source_snapshots。

| 原记录 | 实际供应的定义 | 没有供应的等式 |
|---|---|---|
| 历史 R15–R16 | Vaughan 的真实 \(\Lambda,\mu\) 标签、单位群核、真正自由 \(k\) 变量、匹配同余 | 完整 dyadic 分块、全部耦合权与每项正包络 |
| 历史 R18 | 另外三项中心化被提出作为独立候选删除，保留原 \(\nu_H(p)\) | 该删除的完整证明、与后续 F 同源的逐原子记录 |
| 历史 R29–R31 | 幸存行、\(D_F-vv^*/(p-1)\)、正质量与候选谱接口 | 删除前后 F 的完整关系、固定谱阈值的数值和实际低模 |
| 历史 R35 §1 | \(\omega_\alpha=\|b_\alpha\|_{C^1}\)、\(F_r=\sum_{r_\alpha=r}\omega_\alpha\)，\(Q=I\) 或 \(I-uu^*\) | 原 \(b_\alpha\) 的完整定义；其 §7 明确仍待补齐 |
| 历史 R36 (36.9) | 一般低根 \(\lambda_0<\min F\) 的准确投影公式 | 全行活跃，或默认 \(\lambda_0=0\) |
| R39 (P4)、(P6)–(P11) | 明确测试函数之后的完整中心化恒等式、基本慢幅度、任意阶导数 | 此重建基本块恰等于全部历史 W、原删点与 \(\nu\) |

一般 \(m\le n=p-1\) 个活跃行时，历史算子为
\[
A=D_F-\frac1n vv^*,\qquad v_r=\sqrt{F_r}.
\tag{31.1}
\]
其低于 \(\min F\) 的特征根满足
\[
\sum_r\frac{F_r}{F_r-\lambda_0}=n,\qquad
u_r=\frac{\sqrt{F_r}/(F_r-\lambda_0)}
{\bigl(\sum_sF_s/(F_s-\lambda_0)^2\bigr)^{1/2}}.
\tag{31.2}
\]
这是直接由 \((D_F-\lambda_0)u=v(v^*u)/n\) 得到的。若 \(m=n\)，唯一此类根为0；若 \(m<n\)，则
\[
\lambda_0\sum_r(F_r-\lambda_0)^{-1}=n-m>0.
\tag{31.3}
\]
所以不能将幸存行的低模默认写成 \(F^{-1/2}\)。数值线性代数中的 secular equation 对应这一结构；本文自行证明上述恒等式，允许 F 有重复值，不把外部数值算法的不可约、不同极点假设偷渡进来。

## 2. R39 逐 Poisson 原子中心化的准确正包络

以下是一个完整声明的基本块定理。固定
\[
T_i\asymp X^{7/40},\quad M_i\asymp X^{1/2},\quad
B_i=T_iM_i\asymp B=X^{27/40},\quad
H_i\asymp X/B_i,\quad p\asymp Q=X^{13/20}.
\tag{31.4}
\]
本定理先固定各尺度的比例常数。若允许这些常数在正紧区间中变化，下述 ND 必须在同一固定窗口、同一正下界下对该变化一致成立；只知逐个参数非零不够。取固定光滑、正实轴紧支撑函数
\(\rho_i,\eta_i,\chi_i,f_i\)，可为复值。写
\[
a_i(d,n)=\Lambda(d)\mu(n)\rho_i(d/T_i)\eta_i(n/M_i),\qquad D=dn,
\]
\[
F_i(k;D,\tau)=\chi_i(k/H_i)f_i(Dk/(X\tau)),\qquad
z_{i,d,n,h}(\tau)=a_i(d,n)\widehat F_i(h/p;D,\tau).
\tag{31.5}
\]
保留所有实际 \(\Lambda\) 标签；证明中的下界只使用真素数子集。对大 X，标签 d、n 均小于 p，故非零标签自动有 \(p\nmid dn\)。限制 \(p\nmid h\)，并记
\[
s_i\equiv h_i\overline{D_i}\pmod p,\qquad s_i\in U_p.
\]
以两侧完整独立指标 \(\alpha=(d_1,n_1,h_1;d_2,n_2,h_2)\) 定义
\[
b_\alpha(\tau)=\frac{z_{1,d_1,n_1,h_1}(\tau)
z_{2,d_2,n_2,h_2}(\tau)}{p\tau},
\qquad \omega_\alpha=\|b_\alpha\|_{C^1[1,2]}.
\tag{31.6}
\]
采用 \(\|b\|_{C^j}=\sum_{\ell\le j}\|\partial_\tau^\ell b\|_\infty\)。全论证也可直接对最大值约定重做，只有固定常数变化；不能把两种包络生成的投影相互替换。外相位不进入普通导数。

令 \(n_p=p-1\)，以下暂简写为 n，不与 Möbius 标签混淆。定义
\[
c_r(s)=\mathbf1_{r=s}-\frac1n,\qquad r,s\in U_p.
\]
完整中心化慢行准确为
\[
C_r^{\mathrm{cen}}(\tau)
=\sum_\alpha c_r(s_1)c_r(s_2)b_\alpha(\tau).
\tag{31.7}
\]
这正是 R39 (P4) 按每对 Poisson 频率展开、并采用 R28 的 \(1/p\) 慢幅度归一化。h 为 p 的倍数不在 (31.7) 中；它们由单位群中心化恒等式准确消掉，不是假设 Fourier 零频不存在。接入 R30 的负 Fourier 自变量约定时，按 R28 同时反射 \(h_i,r,s_i\)；\(c_{-r}(-s)=c_r(s)\)，F 与 Q 仅作同一行置换，硬行列式绝对值及下述费用均保持。

**本节固定的逐原子包络**为
\[
F_r^{\mathrm{cen}}
=\sum_\alpha |c_r(s_1)c_r(s_2)|\omega_\alpha.
\tag{31.8}
\]
它一旦声明便保持不变，不能在高行切分或 Fourier 模式之间重建。写
\[
G_{st}=\sum_{\alpha:s_1=s,s_2=t}\omega_\alpha,\qquad
W=\sum_{s,t}G_{st}.
\]
对 p≥3，\(|c_r(s)|\ge1/n\)，所以
\[
F_r^{\mathrm{cen}}\ge W/n^2.
\tag{31.9}
\]
若 W>0，全部 n 行活跃。

### 引理31.1：匹配包络的系数比较

任取主匹配原子的子集，包括真素数、近 \(\delta\)、原三类平方尾及其主侧配对；匹配要求 \(s_1=s_2=r\)。其未中心化正包络满足
\[
F_r^{\mathrm{match}}\le
\left(\frac n{n-1}\right)^2 F_r^{\mathrm{cen}}.
\tag{31.10}
\]
因为在匹配原子上 \(c_r(s_1)c_r(s_2)=(1-1/n)^2\)，逐项范数相差这个准确常数。任何进一步选取匹配子集只减少正包络。这里没有将中心化的四项分开取绝对值后重新定义 F，也没有依赖 \(\mu\) 的符号相消。

### 不能由聚合恒等式认定(31.8)

同一个 \(C_r^{\mathrm{cen}}\) 可先把许多 \(b_\alpha\) 相加再取 C¹ 范数，其正包络可能远小于 (31.8)。反向三角不等式不存在。因此仅有 (P4) 或行和相等，不足以证明历史原 F 就是 (31.8)。原子划分必须作为来源证据恢复。

## 3. 实际正质量与任意阶导数：下界不从随机性获得

本节证明
\[
W\asymp pB_1B_2,\qquad
W_j:=\sum_\alpha\|b_\alpha\|_{C^j}\ll_j pB_1B_2
\quad(j\ge1).
\tag{31.11}
\]
在临界盒 \(pB_1B_2\asymp X^2\)。下界需要以下具体非退化条件；常数可以依赖这些固定窗口。

**窗口条件 ND。** 存在同一个 \(\tau_0\in(1,2)\)，并对每侧存在正实数 \(x_i,y_i,v_i\)，使
\[
\rho_i(x_i)\eta_i(y_i)\chi_i(v_i)
f_i\!\left(\frac{B_iH_i}{X}\frac{x_iy_iv_i}{\tau_0}\right)\ne0.
\tag{31.12}
\]
若另外要求 \(D_i\in[B_i,2B_i]\)，这些点必须满足 \(1<x_iy_i<2\)。ND 保证一个固定大小的开乘积窗口，而非仅在随 X 缩窄的格点上非零。

本定理在定义 F 之前没有额外删除 h、短方向、\(\delta\)、内容、相同比例或特定剩余行。之后作为被估计子源选取近 \(\delta\) 原子没有问题。若先删频率再定义 F，下面的总质量下界须重做，不能沿用。

### 3.1 导数总量上界

R39 (P10)–(P11) 给出，对任意固定 j 和足够大的固定 A，
\[
\|\widehat F_i(h/p;D,\cdot)\|_{C^j}
\ll_{j,A} H_i(1+|h|H_i/p)^{-A}.
\tag{31.13}
\]
因此全 h 求和为 \(O_j(p)\)。由
\(\sum_{d\asymp T_i}\Lambda(d)\ll T_i\) 和
\(\sum_{n\asymp M_i}|\mu(n)|\ll M_i\)，
\[
\sum_{d,n,h}\|z_{i,d,n,h}\|_{C^j}\ll_j pB_i.
\tag{31.14}
\]
对 (31.6) 作 Leibniz 展开，得到 \(W_j\ll_j pB_1B_2\)。j 固定后常数可增长；X 的幂不随 j 增大。没有把 \(\mu\)、素数标签或离散删点作微分。

### 3.2 用物理 Poisson 反演得到正质量下界

由 ND 和连续性，可取共同固定闭区间 \(J\subset(1,2)\)、每侧固定正长度区间 \(I_{d,i},I_{n,i},I_{k,i}\)，使在这些乘积窗口上
\[
|\rho_i\eta_i|\ge c,\qquad |F_i(k;dn,\tau)|\ge c
\quad(\tau\in J).
\tag{31.15}
\]
对真素数 \(d/T_i\in I_{d,i}\)、平方自由 \(n/M_i\in I_{n,i}\)，选一个
\(k_0\in\mathbb Z\cap H_iI_{k,i}\)。大 X 时该集合非空，且物理支撑直径 \(O(H_i)=o(p)\)。Poisson 反演准确给
\[
\sum_{h\in\mathbb Z}\widehat F_i(h/p;D,\tau)e(hk_0/p)
=p\sum_{\ell\in\mathbb Z}F_i(k_0+p\ell;D,\tau)
=pF_i(k_0;D,\tau).
\tag{31.16}
\]
由 (31.13)，被排除的 p 倍频率满足
\[
\sum_{m\in\mathbb Z}|\widehat F_i(m;D,\tau)|\ll H_i=o(p).
\]
所以，对这些真实标签、所有 \(\tau\in J\)，
\[
\sum_{p\nmid h}|\widehat F_i(h/p;D,\tau)|\ge cp.
\tag{31.17}
\]
这一步要求完整非零模频率集合，不能在任意频率删点后照用。

普通素数定理给固定正比例区间内
\(\sum_{d\in T_iI_{d,i},\,d\ {\rm prime}}\log d\gg T_i\)。
平方自由数计数给
\(\sum_{n\in M_iI_{n,i}}\mu(n)^2\gg M_i\)。
后者可由 \(\mu^2(n)=\sum_{a^2\mid n}\mu(a)\) 直接求和得到
\((6/\pi^2)|I_{n,i}|M_i+O(\sqrt{M_i})\)。
因此实际单侧绝对频率质量
\[
\mathcal A_i(\tau):=\sum_{d,n,\ p\nmid h}|z_{i,d,n,h}(\tau)|
\gg pB_i\qquad(\tau\in J).
\tag{31.18}
\]
由于两侧指标独立、所有项非负，
\[
W\ge\int_J\sum_\alpha|b_\alpha(\tau)|\,d\tau
=\frac1p\int_J\tau^{-1}\mathcal A_1(\tau)\mathcal A_2(\tau)\,d\tau
\gg pB_1B_2.
\tag{31.19}
\]
这完成 (31.11)。这里只计正标签质量，没有使用任何 Möbius 抵消、GRH 或固定和素数对下界。

## 4. 新正分离引理：从时间采样到逆平方根低模

### 4.1 中心化正变换的两个有限维恒等式

对任意非负 n×n 矩阵 G，记
\[
(\mathscr C G)_r=\sum_{s,t}|c_r(s)c_r(t)|G_{st}.
\]
若 \(G_{st}=a_sb_t\)，令 \(A=\sum a_s,B=\sum b_t\)。当 AB>0 时写
\[
\alpha_r=a_r/A,\quad\beta_r=b_r/B,\quad
d_r=\frac1n+\left(1-\frac2n\right)\alpha_r,\quad
e_r=\frac1n+\left(1-\frac2n\right)\beta_r.
\]
则
\[
(\mathscr C G)_r=AB\,d_re_r,\qquad
\sum_rd_r=\sum_re_r=2-\frac2n,
\]
从而 Cauchy 给
\[
\boxed{\sum_r\sqrt{(\mathscr C G)_r}\le2\sqrt{AB}.}
\tag{31.20}
\]
零分量直接删去。对一般 G，又有
\[
\sum_r(\mathscr CG)_r\le\sum_{s,t}G_{st}.
\tag{31.21}
\]
因为固定 s=t 时系数和为 \(1-1/n\)；s≠t 时为 \(3/n-4/n^2\)，两者在 n≥2 时均不超过1。

若 \(G\le \sum_{\ell=1}^R a^{(\ell)}(b^{(\ell)})^T+E\)，且 E≥0，写
\(A_\ell=(\sum a^{(\ell)})(\sum b^{(\ell)})\)、\(E_0=\sum E\)，逐项平方根三角不等式与 (31.20)–(31.21) 给
\[
\boxed{\sum_r\sqrt{(\mathscr C G)_r}
\le2\sum_{\ell=1}^R\sqrt{A_\ell}+\sqrt{nE_0}.}
\tag{31.22}
\]
这是非负原子质量上的分离，绝不将实际有符号硬掩码当作正定矩阵。

### 4.2 复值 C¹ 函数的固定阶局部采样

固定整数 s≥1，把 [1,2] 分成 q 个等长区间，每段取 s 个固定相对位置的不同节点。所有节点集合记为 \(\mathcal J_{s,q}\)，数量 \(O_s(q)\)。对任意复值 \(b\in C^{s+1}[1,2]\)，
\[
\|b\|_{C^1}
\le C_s\sum_{t\in\mathcal J_{s,q}}\bigl(|b(t)|+|b'(t)|\bigr)
+C_sq^{-s}\|b\|_{C^{s+1}}.
\tag{31.23}
\]
证明：在每个小区间上，分别对 b 和 b′ 作 s−1 次 Lagrange 插值。固定参考节点的 Lebesgue 常数只依赖 s。用小区间一端的 Taylor 多项式，余项的一致范数至多 \(C_sq^{-s}\|f^{(s)}\|_\infty\)；插值算子保持次数≤s−1的多项式，故插值误差满足同一量级。分别用于 f=b、b′，取全局上确界，再用非负节点和主控最大值。该证明对复值函数成立，不冒用仅对实值函数写成单个未知 ξ 的 Lagrange 余项公式。

### 4.3 对实际 b 的采样产生正分离矩阵

固定一个节点 t。(31.6) 及普通求导给
\[
|b_\alpha(t)|+|b_\alpha'(t)|
\le\frac C p\bigl(
|z_1(t)||z_2(t)|
+|z_1'(t)||z_2(t)|
+|z_1(t)||z_2'(t)|\bigr).
\tag{31.24}
\]
每一项按 \(s_1,s_2\) 分组后都是一个非负可分离矩阵。其总质量由 (31.14)、(31.19) 至多 \(C W\)，常数与 p、X、t 无关。这里不假定 \(|b'|\) 等于导数分项绝对值之和，而是明确使用上界，并由真实总质量下界支付它。

对 (31.23) 的所有节点求和，得到实际正矩阵
\[
G\le H+E,\qquad
H=\sum_{\ell\le C_sq}a^{(\ell)}(b^{(\ell)})^T,
\quad A_\ell\le C_sW,\quad
E_0\le C_sq^{-s}W.
\tag{31.25}
\]
误差项使用 (31.11) 的 \(W_{s+1}\ll_s W\)，没有要求每一个原子的高阶导数相对于自身 C¹ 范数有一致下界。

应用 (31.22)，得新估计
\[
\boxed{\mathcal S_F:=\sum_r\sqrt{F_r^{\mathrm{cen}}}
\ll_s\sqrt W\left(q+\sqrt{nq^{-s}}\right).}
\tag{31.26}
\]
全部 h 求和绝对收敛；所有分解均可先有限截断。上界常数不依赖截断，随后以非负收敛或 Schwartz 主控取极限。总质量下界在完整非零模频率集合上证明，不声称每个有限任意删点也满足它。

## 5. 接回真实谱形式、加权总量和 R30 门

本节仍严格使用 (31.8) 的固定包络。由全 n 行活跃，
\[
A=D_F-vv^*/n,\qquad
g=F^{-1/2}\mathbf1,\qquad Ag=0.
\]
而 \(A=D_F^{1/2}(I-\mathbf1\mathbf1^*/n)D_F^{1/2}\) 半正定且只有一维核。因此，若原高谱投影只删低于 \(\min F\) 的唯一模，则它准确为
\[
Q=I-\frac{gg^*}{Z},\qquad Z=\|g\|^2=\sum_rF_r^{-1},
\tag{31.27}
\]
或原块取 Q=I。这里不允许改成任意秩一向量。

标量 Jensen 给
\[
Z\ge\frac{n^3}{\mathcal S_F^2}.
\tag{31.28}
\]
对任意 τ 独立的行选择器 I、\(m=|I|\)，R30 已核的准确低模费用满足
\[
\kappa_I^2
=\frac{m\sum_{r\in I}F_r^{-2}}{Z^2}
\le\frac{m}{F_{\min}Z}
\le\frac mn\frac{\mathcal S_F^2}{W}.
\tag{31.29}
\]
结合 (31.26)，
\[
\kappa_I\ll_s\sqrt{\frac mn}\left(q+\sqrt{nq^{-s}}\right).
\]
取 \(q=\lceil n^{1/(s+2)}\rceil\)，可得
\[
\boxed{
A_p(I):=\|PF^{-1/2}QPF^{1/2}\|_{\infty\to2}
\ll_s\sqrt m\,n^{1/(s+2)}.}
\tag{31.30}
\]
每次 s 固定后再令 X 增长。给定任何 ε>0，可先取足够大的固定 s，得到 (31.0)。没有令微分阶数随 X 增长，也没有据此报出已优化的有效数值阈值。

### 5.1 先保留加权总量

对同一原块权 \(w_p\)，无需先取粗上确界：
\[
\boxed{\mathfrak A_w(I)=\sum_p|w_p|^2A_p(I)^2
\ll_s\sum_p|w_p|^2m_p(p-1)^{2/(s+2)}.}
\tag{31.31}
\]
在 \(p\asymp Q\) 中，这至多 \(C_sQ^{2/(s+2)}M_w(I)\)。实际权 \(w_p=\nu(p)/(X\sqrt p)\) 保留，不对 ν 作新假设。

例如 s=63 时，\(Q^{1/(s+2)}=X^{1/100}\)，已经落入 R30 的 \(\chi<1/80\) 门。取 R30 平衡参数 \(k=7/400\)，主幂为 \(639/400<8/5\)，余量1/400。让固定 s 随所需 ε 选择，恢复更简洁的
\[
|\mathcal G_{\mathrm{hard},I}^{T,M}|
\ll_\varepsilon V_\nu^2X^{763/480+\varepsilon}.
\tag{31.32}
\]
这是明确块 (31.5)–(31.8) 的原投影结论；匹配被估计子源仍必须满足 R30 的真素数标签、近 \(\delta\)、原慢幅度与母式准入条件。没有以本轮的全源正质量估计支付其它 \(\delta\) 或素数幂匹配。

## 6. 三个不能删除的停止信号

### 6.1 历史原包络相容性仍未恢复

新结论识别的是 R39 完整中心化的一个明确逐原子包络。历史 R35 的原子是在若干删除之后使用，其全表与 W 未存档；R29 研究稿的完整中心化行接口也明确把“原 F 支配完整 C”列为来源要求。因此，目前没有证据把
\[
F^{\mathrm{hist}}=F^{\mathrm{cen}}
\tag{31.SOURCE}
\]
或相应逐原子、投影及外权等式登记为事实。若只知道行和相等，仍不能推出此式。

若历史 F 的原子本来包含所估计的全部匹配原子，局部 \(K=1\) 可由定义直接取得；但这不能同时证明它支配完整中心化源及其导数。两个接口的“F”必须真的来自同一张原子表。

### 6.2 新包络会改变上游正质量，不能只取低模便利

由 (31.9)、(31.11)，此全中心化基本块有
\[
F_r^{\mathrm{cen}}\gg B_1B_2/p\asymp X^{7/10}.
\tag{31.33}
\]
所以 R29 的固定切点 \(Y=X^{1/5}\) 在此非退化完整块中最终保留全部行；不能把它解释成历史删除后也必然全高。

更关键的是，对 \(p\asymp Q\) 的全部素数，
\[
\mathcal U_{\mathrm{cen}}:=\sum_{p,r}(F_{pr}^{\mathrm{cen}})^2
\gg\sum_{p\asymp Q}\frac{(B_1B_2)^2}{p}
\gg\frac{X^{27/10}}{\log X}.
\tag{31.34}
\]
这个真实正质量不可省略。历史 R31 的 \(X^2K^2L^2=X^{21/10}L^2\) 是另一套幸存来源的候选预算，且其归一化与删点尚未完整恢复；不能在换成 (31.8) 后仍免费沿用。即使局部 Hilbert 硬窗界成立，也还要重新支付物理四阶接口中的 \(\mathcal U\)。

### 6.3 任意频率删点会破坏上述低模机制

若先以频率掩码 \(\sigma_\alpha\) 删原子，再定义逐原子中心化 F，则令
\[
W_\sigma=\sum_\alpha|\sigma_\alpha|\omega_\alpha,\qquad
R_\sigma=W/W_\sigma.
\]
只用本轮完整块作正分离主控，证明至多给
\[
\mathcal L_\sigma\ll_\varepsilon R_\sigma^{1/2}X^\varepsilon,
\tag{31.35}
\]
前提是 \(|\sigma_\alpha|\le1\)、掩码 τ 独立且仍按同一 \(c_r(s_1)c_r(s_2)\) 定义全部行。实际 \(\sigma\) 的总质量与分离结构必须另外核查。R30 的 \(\eta=0\) 费用门要求此法至少供应 \(R_\sigma\ll X^\gamma\)、某个固定 \(\gamma<1/40\)。

这个条件不能默认。仅保留匹配 \(s_1=s_2\) 时，对固定两侧物理标签、任意 h1，第二侧剩余类频率之和由 Schwartz 界至多 \(C_jH_2\)；第一侧全频率之和至多 \(C_jp\)。求导和标签求和后，
\[
W_{\mathrm{match}}\ll H_2B_1B_2,
\qquad
\frac{W_{\mathrm{match}}}{W}\ll\frac{H_2}{p}\asymp X^{-13/40}.
\tag{31.36}
\]
因此仅通过“完整块上界除以保留质量”移植 (31.35)，不能达到所需 \(1/40\) 门。更细的原掩码结构可能改善这一比较，本文不否定这种可能，也不把上界方法失败说成实际低模必然巨大。

## 7. 文献准入与反向核查

本轮按 research-search 技能复读规则与重点源表。OpenAI 数学仓库及 RH/GRH 动态由父代理刷新，本线不重复。

| 原始资料 | 实读内容 | 准入与限制 |
|---|---|---|
| Jakovčević Stor–Slapničar–Barlow, arXiv:1405.7537v2，2015-09-21 | §1 的 (3) secular equation、(4) 特征向量、不可约与不同极点假设及退化处理说明 | 供应数值线性代数机制的定位；(31.1)–(31.3) 自证。没有把高精度算法当谱向量的数论分布定理。 |
| NIST DLMF §3.3(i) | (3.3.1)–(3.3.5) 的 Lagrange 插值、固定节点及余项条件；官方勘误入口 | (31.23) 给出复值函数的直接 Taylor–插值证明。DLMF 的单个 ξ 余项要求实值，本文没有误用。 |
| Tao, 254A Notes 2，2014-12-09 | (3) 普通素数定理与固定比例区间的用途 | 只用于 (31.18) 的真素数正质量，不使用算术级数中的增长模数结论，更不使用素数对下界。 |

原文：[数值秩一谱论文](https://arxiv.org/pdf/1405.7537v2)；[DLMF 插值](https://dlmf.nist.gov/3.3)；[Tao 作者讲义](https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/)。

反向查询实际包含 rank-one secular equation 的 correction/erratum、DLMF 3.3.5 的 erratum，以及原论文号的 correction/erratum。DLMF 原页明确记录 v1.1.3 增补 barycentric 公式和相关权重，本轮使用的是当前页面的基本 Lagrange 公式；没有检得改变所用秩一代数式的权威勘误，但不把未检得当作整篇无误认证。Bunch–Nielsen–Sorensen 1978 原文的 EuDML 下载本轮失败，因此只作历史定位，没有声称读完原论文。

## 8. 本轮状态与下一项准确义务

| 节点 | 状态 | 重开或接回条件 |
|---|---|---|
| S31-CANON-K | 已证：明确逐 Poisson 中心化下的系数比较 (31.10) | 历史原子表必须真采用这个逐项结构，不能只给聚合恒等式 |
| S31-CANON-LOWMODE | 已证：ND、全非零模频率及完整分离基本块中的 (31.30)–(31.32) | 实际删点保留 (31.19) 或另付 (31.35) 的质量及分离费用 |
| S31-WINDOW | 条件明确，不能默认 | 给出实际固定 cutoff，使 ND 在固定大小乘积窗口成立；随 X 退化的窗口不在此定理内 |
| S31-HIST-F | OPEN | 完整历史 \(b_\alpha,F,Q,\nu\) 与本轮或其它明确可控结构逐项匹配 |
| S31-POSITIVE-MASS | 不能忽略的新费用 | 若采用新完整包络，重新计 \(\mathcal U\) 及物理四阶接口，不能沿用幸存源预算 |
| S31-SOURCE | OPEN | 上述来源等式、全部删除、其它 \(\delta\)、素数幂匹配与外权 |

本轮没有修改 R30、远程仓库或 Lean，也没有登记新的导子绝对预算付款。有限诊断与独立审查另存，只检查所列恒等式、正分离和有理幂次，不替代 ND、真实来源及渐近证明。
