# 41.1 谱线：直接物理四范数支付 P4 三项中心化修正，恢复实际权的充分门

日期 2026-12-09。数学/Git 基线 080241d624382b8507f57dee8a8a0bd9fe6e9ad4。只推进谱线与 Ratios，60/40 是研究重点，不是实测算力。三条冻结路线维持 R37.3–37.5 原重启条件。NOT_PROVED。

## 1. 声明域、原量和新结论

实读 R24 的 spectral_source_snapshots/route1_round_39_poisson_appendix.md P1–P8/P11，及历史固定提交 64c7cca1269290bbaaf85ddaa6a3ddeda4a31952 的 round_13/15/16/18.md、STATUS.md。历史 R18 明载原 nu_H 下三项中心化的候选四范数 X^(-1/20+eps)，但没有保存 nu_H 的完整定义与该界的证明。R13 只定义物理合成 N^-1 sum nu_H(m) sum_r b(r)b(N-r)，未指定足以核销权的估计。本轮不假设 nu_H=1/p。

在 R32 (32.1)–(32.3) 明确 canonical 完整固定可分离光滑块内，两侧 T_i~X^(7/40), M_i~X^(1/2), H_i~X^(13/40), B_i=T_iM_i, p~Q=X^(13/20)，原 Lambda(d) mu(n) 全部保留。tau=N/X in [1,2]；实际非负整数 d,n,k 各在正固定比例窗口内，均 <p，故 p∤dnk。原光滑函数 rho_i,eta_i,chi_i,f_i 固定，允许复值。定义
\[
\lambda_i(m;\tau)=\sum_{dnk=m}\Lambda(d)\mu(n)
\rho_i(d/T_i)\eta_i(n/M_i)\chi_i(k/H_i) f_i(m/(X\tau)),
\quad P_i(\tau)=\sum_m\lambda_i(m;\tau).
\]
此 lambda_i 是该确定块系数，不是 Liouville 函数。令
\(A_{i,p}(s;\tau)=\sum_{m\equiv s(p)}\lambda_i(m;\tau)\)，其中 A(0)=0。
保留物理外权 nu(p)/N。C_p(N) 为原 P4 中心化的**三个修正项**之和，相对于非零 Fourier 行的未中心化匹配项（不是相对于包含零行的 S_p）。设
\(\mathcal C(N)=N^{-1}\sum_{p\sim Q}\nu(p)C_p(N)\)。
证明任意固定 A>0 有
\[
\boxed{\|\mathcal C\|_{\ell^4(X\le N\le2X)}
\ll_A X^{5/4}(\log X)^{-A}\sum_{p\sim Q}\frac{|\nu(p)|}{p^2}.}\tag{41.1.1}
\]
这是对所写真实物理三项的无条件加权范数估计，保留原外权，不经过 F/Q 归一化。使用计数测度；也对偶数子集成立。其支付为 o(1) 的充分条件是 sum |nu|/p²=O(X^(-5/4)(log X)^C) 任意固定 C，或较强 sup|nu|<<X^(-3/5)(log X)^C。若原 nu<<1/p，则恢复历史 R18 候选指数 -1/20（另有任意对数节省）。这是**条件式的消费结论**，因为原 nu_H 尚未从冻结源恢复，不将假设当已得供应。

本轮不改变 R38.1–R40.1 的 canonical F/Q/Z/varpi 或局部硬窗门；本式是另外三个中心化项的独立物理消费者，不把 P4 的单位群中心化当作加权高谱 Q。未付完整历史 SOURCE、远 delta、复杂零零硬掩码、带符号主体、全局主定理。

## 2. 准确恢复三项（包含 p|N 情形）

对固定 p, tau，有限 Fourier 行
\(U_{i,p}(r)=\sum_m\lambda_i(m;\tau)e(-rm/p)\)。
P1–P4 的 Poisson/加性 Fourier 恒等式给同一 U；无额外 p 因子（频率和在 h≡rD mod p 上）。
U_i(0)=P_i，且 sum_{r mod p} U_i(r)=p A_i(0)=0。故单位群非零行均值为 -P_i/(p-1)。记
\[
S_p=\sum_{s\bmod p} A_1(s)A_2(N-s),
\quad S_p^{\rm nz}=S_p-P_1P_2/p,
\quad S_p^{\rm cen}=p^{-1}\sum_{r\ne0}e(Nr/p)
  (U_1(r)+P_1/(p-1))(U_2(r)+P_2/(p-1)).
\]
完整非零匹配慢原子 b 含 1/(p tau)，外权是 nu(p)/X；等价物理 S_p^{nz} 外权 nu(p)/N。两者不可交叉混用。由 sum_{r≠0} e(Nr/p) U_i(r)=pA_i(N)-P_i 及 c_p(N)=p1_{p|N}-1，准确有
\[
\boxed{
C_p=S_p^{\rm cen}-S_p^{\rm nz}
=\frac{P_1 A_2(N)+P_2 A_1(N)}{p-1}
-\frac{2P_1P_2}{p(p-1)}
+\frac{P_1P_2c_p(N)}{p(p-1)^2}.
}\tag{41.1.2}
\]
A_i(N) 指模 p 的实际类。特别地，p|N 时 A_i(N)=0，C_p=-P1P2/[p(p-1)]；p∤N 时常数系数为 -(2p-1)/[p(p-1)^2]。不能只保留两个交叉项，也不能误把 S_p 的零 Fourier 行包含在本修正中，否则会多出一个 P1P2/p，失去 p^-2 的关键费用。

该恒等式对复值振幅成立，无独立性与正性假设。若历史掩码破坏完整原 d,n,k 块或允许 p|k 等，本式必须重新核销这些条件；没有恢复此种其它历史原子。

## 3. 实际带符号总质量：经典 Mertens

每个固定 d,k 的 n 支撑长度 O(M_i)，原 n 权 eta_i(n/M_i)f_i(dnk/(X tau)) 的 sup 和总变差 O(1) 一致于 d,k,tau。经典无条件 Mertens 上界 sum_{n<=Y}mu(n)<<_A Y(log(2Y))^-A（R40.1 §4 的冻结经典输入）及 Abel 求和给 n 和 O_A(M_i(log X)^-A)。Lambda 的 Chebyshev 和 O(T_i)，k 标签数 O(H_i)，故
\[
\boxed{\sup_\tau |P_i(\tau)|\ll_A X(\log X)^{-A}.}\tag{41.1.3}
\]
不把 mu² 当成 mu，也不以一阶无权均值替代带原 f 的和。此处仅在 n 上使用相消，未对实际 nu(p) 作任何分布假设。

## 4. 原同余类的计数四范数：三因子除数矩

令 L=log X。由唯一整数乘积、|Lambda(d)|<<L、|mu|<=1 及固定窗，有
\[
|\lambda_i(m;\tau)|\le C L\,d_3(m)1_{1\le m\le C X},
\]
其中 d_j 为有序 j 因子除数函数。对任意固定 j,k 有 d_j(n)^k<=d_{j^k}(n)：在每个素数幂 p^e 上，k 个有序 j 元弱分拆 e，可视作 k 个长度 e 的非降标签词；将它们按位置对齐，记录 j^k 种联合标签的计数，所有 k 个边际分拆可恢复，故注入 j^k 元弱分拆。乘法性给一般 n。又 sum_{m<=CX} d_j(m)<<_j X(1+log X)^(j-1)，由逐因子求和/归纳及调和和得。因此
\[
\sum_{m\le CX}(L\,d_3(m))^4\ll X L^{84}.
\]
该常数固定，不随 p,N,tau。

固定 p~Q，在任一 N∈[X,2X]，m≡N mod p 且 m<=CX 的整数个数 O(X/p)（X/p→∞）。Hölder 给
\[
|A_{i,p}(N;N/X)|^4\ll (X/p)^3
\sum_{m\equiv N(p),\,1\le m\le CX}(L d_3(m))^4.
\]
换序后每个 m 出现在 O(X/p) 个 N 上，使用逐项 tau 一致包络即可处理 N 变化，故
\[
\boxed{\|A_{i,p}(N;N/X)\|_{\ell^4}\ll X^{1/4}(X/p)L^{21}.}\tag{41.1.4}
\]
与逐点 d_3(m)<<X^eps 不同，此计数四范数只有固定对数损失，能由 (41.1.3) 吸收。没有引用 GRH 或移动余类均匀素数分布。

## 5. 回接实际物理外权并核对历史门

由 (41.1.2)，两交叉项乘 nu(p)/N 后的计数四范数分别
\[
\ll_A |\nu(p)| X^{-1}p^{-1}\,(X L^{-A-21})\,X^{1/4}(X/p)L^{21}
=O_A(|\nu(p)|X^{5/4}p^{-2} L^{-A}).
\]
常数项因 |c_p(N)|<=p-1，其绝对系数 O(p^-2)，P1P2 的任意对数节省与 N^-1 及 X^(1/4) 个数四范数因子给同界。逐模数 Minkowski 即 (41.1.1)，没有要求 nu 非负或各 p 相位独立。
PNT 给 sum_{p~Q} p^-2<<1/(Q L)。若 sup|nu|<<X^-3/5 L^C，则 X^(5/4) X^(-3/5) Q^-1=X^0，可令固定 A 足够大。若 |nu|<<1/p，则 sum p^-3<<Q^-2/L，指数 5/4-26/20=-1/20。
这些权门是充分而非必要；不否认实际符号 nu 有更强抵消。没有把 V_nu=sup|nu/(X sqrt p)| 当成 sup|nu|，也没有换成 R24 (24.16) 不同物理合成。R39.1 的外权审计继续有效。

## 6. 停止、实际文献准入与剩余

本轮复查历史 R13/16/18 和 P4 后，原三项的确有上述真实物理供应，但仅在完整固定光滑块及实际外权满足门槛时支付。R18 文字没有保存 nu_H 的完整定义；不能将其候选 -1/20 当作原权已知，也不能从某个相似 delta-method 的标准权推断本题权。需取回真实 nu_H（以及 dyadic、其它掩码、物理合成和正性消费者）的同源定义。其它原条件特别 GRH 输入照旧开放。停止继续为已核的三项另造 Gram/行矩；若同源权供应取得，直接使用 (41.1.1)。未取得远 delta 的带符号省幂或完整 SOURCE；不登记额外局部截断代替这两项。
经典 Mertens 输入继承 R40.1 的无条件 zeta 零点自由区结果；除数矩与有限恒等式在本稿自足证明。本轮有限 check.js 运行中心化有限 residue 恒等式、素数幂局部除数不等式、四范数换序预算和有理指数。它不证明渐近 Mertens，不验证未知原 nu。未运行 Lean，未获得独立审查/同行评审。NOT_PROVED。
