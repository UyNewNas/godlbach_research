# 42.1 真实方向谱线：恢复历史平滑物理权；校正全局合成预算并检验其幂次锐性

日期 2026-12-09。数学及 Git 基线 c32b8495fde89ff8247ecb130b050c038dcbf93e。60/40 仅为研究重点分配，非实测算力。保持导子/P5/P7/四元数按 R37.3–37.5 原条件冻结。NOT_PROVED。

## 1. 历史权 SOURCE 的新证据及其边界

本轮重新读取历史固定提交 64c7cca1269290bbaaf85ddaa6a3ddeda4a31952 的树（未截断），该 route_1_true_direction_spectral 目录只有逐轮摘要、STATUS、INDEX 及 R38 验证程序，未发现完整会话导出。实读历史 round_13/15/16/18.md，以及联合 R24/R32/R40/R41 与 P1–P11 原明确 Poisson 基本块。
另通过既往会话检索恢复一条关键公式记录（2026-11-26T16:43:10Z，先前助手输出，非独立文献证据）：
\[
\nu_H(m)=c_H H^{-1}\omega(m/H),\qquad
c_H=(H^{-1}\sum_{m\ge1}\omega(m/H))^{-1},\qquad
\omega\in C_c^\infty((1/2,1)).
\tag{42.1.1}
\]
该检索摘录明确记载 nu_H>=0, sum_m nu_H(m)=1，支撑 H/2<m<H。历史 R13 摘要确实记载
\[
\mathcal T_H(N)=N^{-1}\sum_m\nu_H(m)\sum_r b_{m,N}(r)b_{m,N}(N-r)
\]
且 H=X^(13/20)；R18 记载原 nu_H 权下三个中心化项的候选四范数 X^(-1/20+eps)。但是第二次精确追查原始会话正文与 R13 同权的明确逐字承接未返回命中，故不能将摘录当成完整可审计历史原文或断言之后未更换权。记账：WEIGHT_DEFINITION_RECOVERED_FROM_PRIOR_MESSAGE_EXCERPT；FULL_HISTORICAL_BINDING_OPEN。不要把其它 Lean 项目的 rho/q 权混入。

在 (42.1.1) 的通常固定非负非零光滑窗口解释下，I=∫omega>0（若非正归一化可将 omega 与 c_H 同时变号；不允许 I=0 的退化窗口），Riemann 求和给 c_H→1/I。于是对于 H/2<p<H,
\[
0\le\nu_H(p)\ll H^{-1}\asymp p^{-1}.
\tag{42.1.2}
\]
常数依赖固定窗口，而非原素数模数。原权不在素数子集上重归一化：sum_{p prime} nu_H(p)≈1/log H，而不是1。若窗口随 X 退化或实际消费者另用变权，需要重新核对。

## 2. 直接接入已证物理消费者（不重复 R41 的三项估计）

在 R41.1 的完整固定可分离 canonical block，采用恢复的 (42.1.1) 权，H=Qscale=X^(13/20)，R41.1 (41.1.1) 原计数四范数直接给
\[
\|\mathcal C\|_{\ell^4(X\le N\le2X)}\ll_A X^{5/4}(\log X)^{-A}\sum_{p\asymp H}\nu_H(p)/p^2
\ll_A X^{-1/20}(\log X)^{-A}.
\tag{42.1.3}
\]
此为明确基本块的无条件支付；它正好达到历史候选幂次，但只在该块和恢复权组合中成立，仍需历史 SOURCE 逐项同源映射。没有将零频未中心化主项当成三项修正。

另在 R39.1 §5 的明确全行恢复接口 a=F^(1/2)Q_pF^(-1/2)C=C-ell_p 及原外相位 e(Nr/p) 下，实际外权 w_p=H nu_H(p)=O(1)。R39.1 (39.1.7) 因此给
\[
\sum_N|Z_{\rm lo}(N)|^4\ll X^{-1/5},\qquad
\sum_N|Z_{\rm lo,near}(N)|^4\ll_\epsilon X^{-1+\epsilon}.
\tag{42.1.4}
\]
这里保持全非零行、同一 F 与 Q，不删相位依赖的 r；若历史输出另有逐 r 外乘子/额外删行则不准入。R24 原符号使用 e(-Nr/p)，对正相位取复共轭列或一致反射即可，不改变范数。两式不声明全局带符号主体已付。未恢复完整 dyadic、全部实际掩码、历史 a/W_alpha、真实反射主项等式以及 GRH 等条件输入。

## 3. 对账正确的全局计数第四矩

设 H=Qscale，F 是 R32/R38 明确 canonical 完整包络，U=sum_{p,r} F²≈X^(27/10)/log X。a=F^(1/2)Q_pF^(-1/2)C 为 R39.1 确切物理恢复。定义
\[
E_p=\int_1^2\big(\|Q_pF^{-1/2}C\|_2^2+
\|Q_pF^{-1/2}C'\|_2^2\big)d\tau,\quad
V_{\rm sp}=\sum_p|\varpi_p|^2 E_p,\quad
\varpi_p=\nu_H(p)/(X\sqrt p).
\]
若实际原子与这一明确接口一致，则真实物理
\(Z_{\rm phys}(N)=X^{-1}\sum_p \nu_H(p)\sum_{r\ne0}a_{pr}(N/X)e(Nr/p)\)。
R24 (24.16) 需要 w_p=H nu_H(p)，并非 varpi_p。其输入能量准确为
\[
V_a=H^2\sum_p|\nu_H(p)|^2 E_p
=X^2 H^2\sum_p p|\varpi_p|^2 E_p\asymp X^2H^3V_{\rm sp}.
\]
R24 (24.18) 因而给计数第四矩
\[
\sum_N|Z_{\rm phys}(N)|^4\ll
H^4\frac{\log\log(3X)}{\log X}U V_{\rm sp}^2.
\tag{42.1.5}
\]
由于 V_nu=sup|varpi_p|<<X^-1 H^-3/2，若 V_sp<<V_nu² X^b，右端至多 X^(2b-13/5) loglog(3X)/(log X)^2。故 b=8/5 仍为正幂 3/5；不能因恢复 nu 而宣布全局关闭。b=13/10 的纯幂界（不含额外 X^eps）在该明确接口足够，或用 R38.1 的更精细 o 条件。这是现有合成上界预算，不是实际 C 的必要界。

## 4. 新的严格合成障碍：固定真实 F/Q/nu 下，局部 7/5 也不够

为检查是否还能仅凭局部包络与能量改善合成，本轮在**抽象慢包络类**构造聚焦例（非实际 Möbius/Poisson 算术原子，不能说原算术和有此下界）。不改变已建立 canonical F、固定 Q、原平滑权。令 G_p 是 R37.1/R39.1 的好行，#G_p=(1-o(1))p 且 F_{pr}>>X^(7/10)。固定一整数偶数 N0∈[X,2X]。取时间常值慢包络
\[
C_{pr}=A 1_{r\in G_p}e(-N_0r/p),\qquad A=X^{7/20+\delta_0},\quad0<\delta_0<3/20 .
\]
保留全部 r 的恢复 a=C-ell_p，ell_p=Z_p^-1 sum_r C_r/F_r，Z_p=sum_r1/F_r；|ell_p|<=A。即使要求原 near 子源的正行上界 X^(1/2+eps)、完整 F 上界与同一个原投影，此 C 仍满足这些抽象上界（但没有证明它由真实 near 原子产生）。C' =0。由投影收缩及好行下界，
\[
V_{\rm sp}\le V_\nu^2 \sum_p\sum_{r\in G_p}|C_{pr}|^2/F_{pr}
\ll V_\nu^2 X^{13/10+2\delta_0}/\log X.
\tag{42.1.6}
\]
因为 p~H 的行总数 O(H²/log X)，每行 A²/F<=X^(2delta_0)。真实权在 omega>0 的某个固定子区间上 >=c/H，PNT 给 sum_{p}nu_H(p)#G_p>>H/log H。于 N0，未相减的物理相位完全聚焦，大小 >=c AH/(X log X)=c X^delta_0/log X。秩一修正的准确 Ramanujan 和至多 A/X sum_p nu_H(p)|c_p(N0)|<<A/X，因为 H/2>sqrt(2X)，至多一枚这样的 p 整除 N0，且 sum_p nu_H(p)<=1，sup nu_H p=O(1)。因此
\[
|Z_{\rm phys}(N_0)|\gg X^{\delta_0}/\log X,\qquad
\sum_N|Z_{\rm phys}(N)|^4\gg X^{4\delta_0}/(\log X)^4.
\tag{42.1.7}
\]
特别 delta_0=1/20，抽象局部能量已达 b=7/5（比历史 8/5 强），但计数第四矩仍增长。任意固定 b>13/10 均可选更小 delta_0>0 使 (42.1.6) 满足 b 门；由 (42.1.7) 仍无 o(1)。所以只依赖逐行包络、慢 H1、实际 Q、原权及该局部能量而不使用实际算术相位结构的普遍推论，不能绕过 13/10 的幂次门。不是对原 Möbius 源的反例，也不排除真实负部有额外相消；聚焦例是复值正方向输出，不自动否决只针对负部的原证明路线（若抽象类允许取 -C，同样产生负实聚焦）。未恢复真实主体的相位约束，故不能将这一例当实际算术下界。此诊断决定不再仅靠抽象范数重排来替代真实签名相消。

## 5. 研究停止与重启

本轮真正新增的是历史权定义证据、明确基本块三项物理修正与全行秩一的实例化、同源权的精确合成账本和抽象聚焦障碍。历史完整同源映射仍缺。远 delta 的真实带符号估计无新付款；没有免费用近 delta 界代替全部匹配。重开必须补实际 SOURCE/原掩码/条件输入，或者直接对真实带符号 C（尤其远 delta）取得足够的计数四阶或负部估计。停止重复局部包络和抽象范数合成优化，除非有新的真实算术结构。保留原 R41 停止信号和三条冻结路线。有限 check.js 只核权归一化的有限有理替身、投影代数、指数及非零余类，不模拟历史 omega 或证明渐近 PNT。无 Lean、独立第二审查、同行评审。NOT_PROVED。
