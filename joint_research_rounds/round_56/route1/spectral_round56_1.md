# 56.1 谱线：稠密 Jacobi 算子的范数障碍与共同物理序列共振模型

日期 2026-12-09。基线 f7c1c0855c8256937640fc85f20f2174562e144b。60/40 为研究重点，非实测算力。三冻结路线保留 R37.3–37.5 原条件。NOT_PROVED。

## 1. 真实目标不变

继承 R32/R41/R42/R54/R55 原固定 p-independent canonical 物理序列 lambda_i(m;tau)（真实 Lambda(d)mu(n)、原光滑窗口、tau=N/X），p~H=X^(13/20)，外权 nu_H(p)/N，原完整 Q 修正单独支付。原计数第四矩及完整历史 SOURCE、外部条件均不更改。R54 一般三非主字符扇区及 R55 稀疏配对不重复计费。本轮实际攻击完整稠密算子；结果为严格停止依据，非原实际一般扇区付款。

## 2. 完整算子的精确结构

记 G=F_p^*, m=p-1, p>=5。定义 U_{chi,t}=chi(t)/sqrt(m)，酉矩阵。定义 R f(t)=f(1-t) 若 t!=1，R f(1)=0（f 延拓到 0 为0）。R 为自伴部分置换，R²=I-e_1 e_1^*，norm R=1。直接相乘
\[
(m U R U^*)_{\chi,\psi}=J(\chi,\bar\psi).
\]
引用 R54 的 Jacobi 恒等式；主字符在0处也取0。令 P 是字符空间去主字符投影，令 D=diag(chi(-1)) on nonprincipal subspace。则一般三非主扇区矩阵（第二字符取逆只是重新编号）为
\[
B=m P U R U^* P+D
\]
on ran P，因为原对角 J(chi,bar chi)=-chi(-1)，删除后为0。D 是自伴酉矩阵，norm D=1。故 norm B<=m+1=p。

为下界，取非零 f on G 满足 sum f=0,f(1)=0。此空间维数 m-2=p-3>0，R 保持它且为等距（反射置换 G\{1}）。令 v=Uf，v 和 U R f 均在 ran P。于是 ||Bv|| >= m||R f||-||Dv||=(m-1)||v||。故
\[
\boxed{p-2\le\|B\|_{2\to2}\le p.}\tag{56.1.1}
\]
实际 N phase factors 可由左右 unitary diagonal chi(N) 吸收（p∤N），不改变范数。更强地，在这个维数 p-3 的子空间上所有向量均有同样下界，故由 min-max 至少 p-3 个奇异值>=p-2。非零元素虽然绝对值 sqrt(p)，整体并非独立随机相位的矩阵。R55 的大筛控制能量但不能单凭一般算子范数消除此结构。用 p 代替 R54 逐项 Jacobi 的额外 sqrt(p) 损失虽改善，但在原物理归一化和 R55 跨模数能量下仍只给 O(L^10) 点值，非所需计数第四矩小量。此下界关于任意输入向量，并未证明原 lambda_i 取到该最坏向量。

## 3. 更强的共同序列共振反例：非原真实算术

进一步检验 R55 所保留的共同 p-independent 序列约束是否单独足够。构造实、模数无关、绝对值<=1 的序列（不是 Lambda mu 源），满足很小的全序列均值，却使原同尺度物理消费者第四矩发散。原权 nu_H(p)=c_H H^-1 omega(p/H) 为 R42 恢复的固定非负光滑权（omega 非零）；存在固定正长度子区间 of (1/2,1) 使 omega 有正下界，c_H~1 up to fixed constants。PNT 给该区间 primes >>H/log X。分成 O(X/H) 个长度 <=c0 H²/X 的区间（c0 足够小固定），故某区间含
\[
M_*\gg H^2/(X\log X)
\]
真素数。取其中 p0，alpha=1/p0；其中所有 p satisfy |1/p-alpha|<=1/(100X) by choosing c0 small. 不使用短区间逐点 PNT。

取整数 c=floor(3X/4), K=floor(X/20)，w(j)=(1-|j|/K)_+ for integer j，定义 a(n)=w(n-c)cos(2pi alpha(n-c))，固定 X 时与 p,N 无关。两侧均用 a，支持在正整数 O(X)，|a|<=1。Fejer kernel
\[
F_K(\theta)=\sum_j w(j)e(j\theta)
=K^{-1}|\sum_{v=1}^K e(v\theta)|^2\ge0,\quad
A(\theta)=(F_K(\theta-\alpha)+F_K(\theta+\alpha))/2.
\]
总均值 sum a=F_K(alpha)<<H²/X=o(X log^-C X) for any fixed C. Also sum |a|²<=2K. These satisfy the general coefficient/energy and mean envelopes, not the true factorization.

Set U_p(r)=sum_n a(n)e(-rn/p)=e(-rc/p)A(r/p). Let S_p^nz(N)=p^-1 sum_{r=1}^{p-1} U_p(r)^2 e(Nr/p) (full additive convolution less zero row). Consider Z(N)=N^-1 sum_p nu_H(p) S_p^nz(N). For N=2c+j, use test w(j) e(-alpha j), even j only. The support lies in [X,2X] for large X, and all these N are even. Exact sum
\[
\sum_{j\ {\rm even}}w(j)e(-\alpha j)\frac{2c+j}{X}Z(2c+j)
=\frac1X\sum_p\frac{\nu_H(p)}p\sum_{r=1}^{p-1}A(r/p)^2
\frac{F_K(r/p-\alpha)+F_K(r/p-\alpha+1/2)}2 .
\]
Every summand on right nonnegative real. For the M_* primes in chosen interval, r=1 gives F_K(1/p-alpha)>>K, A(1/p)>>K. Hence left side >> X^-1 M_* H^-2 K³ >> X/log X. Holder, using test magnitude <=2 and O(X) terms, proves
\[
\boxed{\sum_{X\le N\le2X,\ N\ even}|Z(N)|^4\gg X/(\log X)^4.}\tag{56.1.2}
\]
No asymptotic claim of density for individual focused primes; elementary averaging and PNT sufficient. All synthetic coefficients real; test can be complex.

To match R54 zero-at-origin convention, set A_p(s)=sum_{n≡s}a(n) for s!=0 and A_p(0)=0, and recompute S_p^nz with its new total P_i. Difference from previous S_p^nz is O((X/p)^2): only at most two terms of additive convolution are changed, each O((X/p)^2), while change in zero-row subtraction bounded by O(X*(X/p)/p). Here X/p>>1. Normalized difference uniformly O(X/H²)=O(X^-3/10), so its fourth norm is O(X^-1/5) in fourth power. p|N at most one modulus, and crude convolution cap O(X²/p) gives same uniform physical error. The R54 degenerate formula (54.1.2), by the same elementary residue cap, gives O(X^-3/10) physical pointwise for this synthetic source. Thus (56.1.2) also holds up to a fixed lower bound constant for the generic Jacobi sector after these corrections, via triangle inequality in l^4. Nonprincipal coefficients unchanged by removal of multiples p; their standard large sieve applies to the common sequence a. No projection Q is claimed for synthetic source. This is stronger than independent arbitrary row focusing: the counterexample has a single shared physical input sequence and actual recovered prime modulus weights, on even N. It is an obstruction to generic envelope/mean/large-sieve estimates only, NOT a counterexample to actual Lambda mu arithmetic or Goldbach, and not a proof that any particular true-source strategy must fail.

## 4. Attempt at genuine arithmetic transfer and stopping

Searched Jacobi sum matrices (https://myslu.stlawu.edu/~svanderv/JacobiSumMatrices.pdf search snippet) for the matrix viewpoint; proof above self-contained. Also inspected abstracts of Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums (https://doi.org/10.1007/s00039-026-00746-0) and Bilinear forms with Kloosterman sums via quadratic characters (https://arxiv.org/abs/2607.24311). Neither abstract supplies a bound for the actual compressed reflection on original Lambda mu coefficients across the original prime moduli; no such theorem invoked. Actual additive Fourier concentration for lambda_i would need enough anti-resonance control on scales ~1/X across p, together with the true physical consumer, not just Jacobi norm or global energy. No such arithmetic estimate obtained. NEW_PAID_ACTUAL_GENERAL_SECTOR=0. Preserve R45–55 stop/restart; additionally stop pursuing uniform sublinear dense Jacobi matrix norm or generic common sequence envelope argument. Only actual remaining signed arithmetic estimates or verified historical same-source mapping with consumers may reopen. No Lean, independent review or peer review. Finite check.js tests matrix action and Fejer identities with stated floating tolerance; not asymptotic certification.
