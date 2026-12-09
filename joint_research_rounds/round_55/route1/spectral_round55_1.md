# 55.1 谱线：跨模数大筛与一般 Jacobi 扇区的稀疏配对

日期 2026-12-09。基线 3ce0eb635d532965ac9e37c3f92ade42753d4386。60/40 是研究重点，不是实测算力。NOT_PROVED。三条冻结路线保持 R37.3–37.5 原条件。

## 1. 原域和新结果
严格继承 R32、R41、R42、R54：固定、与 p 无关的完整 canonical 光滑物理基本块；H=X^(13/20), p~H, tau=N/X, lambda_i(m;tau)=sum_{dnk=m}Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/H_i)f_i(m/(X tau))，支持 1<=m<=CX；原物理外权 nu_H(p)/N，nu_H(p)<<1/H，不在素数上重归一化。p|N 的整块例外由 R43/R54 支付。本轮仅处理 p∤N 的一般三非主字符扇区；历史 SOURCE 同源仍 OPEN。

记 a_chi=sum_m lambda_1(m;tau)overline{chi(m)}, b_psi 同理。按 R54，原一般扇区为 m_p^-2 sum a_chi b_psi (chi psi)(N) J(chi,psi)，m_p=p-1，chi,psi,chi psi 皆非主，|J|=sqrt(p)。取其中任意实际配对集合 E_p，其左右二部图最大度分别 <=D1,D2（可依 p,N，但统一上界）。原物理输出记 Z_E。证明
\[
\boxed{\sum_{X\le N\le2X}|Z_E(N)|^4\ll_\epsilon (D_1D_2)^2 X^{-3/10+\epsilon}.}\tag{55.1.1}
\]
更细的纯对数版本为 O((D1D2)^2 X^-3/10 L^40)，L=log X，见下文。左右同度 D_* 时为 D_*^4 X^-3/10+eps（此写法指 D_*^4 times X^(-3/10+eps)）。例如 psi=chi（排除 chi²=1），chi psi=xi_p 指定非主字符，psi=chi^j 固定非零整数 j（排除不合法退化对），均得 O_eps(X^-3/10+eps)；后者逆像至多 |j|。有限并集同理。此为 R54 一般扇区内的实际线性分解，不是原频率原子的不交切割。无新 frequency/determinant cutoff；未证明这些字符对占原质量显著比例。全稠密扇区仍未付。

## 2. 原系数的跨模数二阶
由 R41 的原除数包络 |lambda_i(m;tau)|<=CL d_3(m)，d_3(m)^2<=d_9(m)（局部弱分拆注入，同 R41），及 sum_{m<=CX}d_9(m)<<X L^8，得 sum_m |lambda_i|²<<X L^10，对 tau 一致。这里 lambda_i 在固定 N 时是同一序列，不因 p 变化；若历史 dyadic/window 随 p 变，不能直接用本式。

经典 primitive multiplicative large sieve（Kedlaya, A multiplicative large sieve inequality, https://kskedlaya.org/ant/chap-largesieve2.html；只需标准定理，无 GRH）给
\[
\sum_{p\sim H}\sum_{\chi\ne1}|a_\chi|^2\ll (H^2+X) X L^{10}\ll H^2 X L^{10},
\tag{55.1.2}
\]
b 同理，因为素数模的非主字符皆本原。亦可由 R49 的自足加法大筛证明：对 U(r)=sum_m lambda(m)e(rm/p)，乘法 Fourier 的 Gauss identity 与 |G(chi)|²=p 给 sum_nonprincipal |a|² <=(p-1)/p sum_{r!=0}|U(r)|²。R49 的加法大筛取 Hilbert 空间伴随，支持区间 [1,CX] 使用相同光滑主控，给 sum_{p,r}|U(r)|²<<(X+H²)sum_m|lambda|²。故 (55.1.2) 无需新黑箱。注意固定 N 后跨 p 求和，不是对 N 取平均，也没有使用单 p 的错误平方根估计。

## 3. 图 Cauchy 与原第四矩
令 A_p=sum_nonprincipal|a|²,B_p=sum_nonprincipal|b|²。对 E_p 上绝对值 Cauchy：
\[
\sum_{(\chi,\psi)\in E_p}|a_\chi b_\psi|
\le(\sum_{E_p}|a_\chi|²)^{1/2}(\sum_{E_p}|b_\psi|²)^{1/2}
\le \sqrt{D_1D_2 A_p B_p}.
\]
本质是二部图度数界，不需要字符相位随机性。保留原 Jacobi 和及归一化 m_p^-2，原物理点值
\[
|Z_E(N)|\ll X^{-1}H^{-5/2}\sqrt{D_1D_2}\sum_p\sqrt{A_pB_p}
\ll H^{-1/2}\sqrt{D_1D_2}L^{10}.
\]
使用 (55.1.2) 在 p 上 Cauchy；全部 true Lambda/mu 保留，未对一般系数逐点替换随机变量。计数第四矩乘 O(X)，得 X H^-2(D1D2)^2 L^40 = X^-3/10(D1D2)^2 L^40。严格充分门为 D1D2<=X^(3/20-eps0) 对固定 eps0>0；同度 D_*<X^(3/40) 留固定幂余量。此门只用于陈述适用范围，不围绕截点重复研究。原 Q 全行修正及 R54 退化例外另付，不把字符扇区当作 Q 前的真实原子子集。

## 4. 剩余与停止
一般全配对 D1,D2~p，按此法大幅超支。检查 Ayyad–Cochrane–Zheng 非主字符短区间四矩（期刊摘要 https://www.sciencedirect.com/science/article/pii/S0022314X96901055）及 Burgess 改进 arXiv:1711.10582 的摘要；这些关于无权区间的估计不能免费替代原带 mu、Lambda 的 Jacobi 卷积相消。没有证明稠密扇区或真实双 Mobius 相关小量，完整历史绑定及原外部条件仍 OPEN。保持 R45–54 停止/重启；不把度数小的扇区作为全部主体，也不重复优化其截点。仅实际一般算术相消或历史同源支付可重启核心进展。有限 check.js 测试图 Cauchy 和幂映射度数等，不认证渐近。无 Lean、独立第二审查、同行评审。NOT_PROVED。
