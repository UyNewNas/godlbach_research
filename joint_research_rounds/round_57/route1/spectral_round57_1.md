# 57.1 谱线：原三因子序列的局部频率反共振

日期 2026-12-09。基线 52b39faef349738e2900859425b54f26f11f9ae0。60/40 研究重点，非实测资源。R37.3–37.5 三线冻结。NOT_PROVED。

## 1. 原域与新付款
继承 R32/R41/R42 固定、与 p 无关的 canonical separable smooth block，真实 Lambda(d)mu(n) 与 rho(d/T),eta(n/M),chi(k/H_i),f(dnk/(X tau)) 全保留，T=X^(7/40),M=X^(1/2),H_i~X^(13/40),p~H=X^(13/20),tau=N/X；原 U_{i,p}(r)=sum_m lambda_i(m;tau)e(-rm/p)，原非零匹配物理输出 Z(N)=N^-1 sum_p nu_H(p)/p sum_{r!=0} U_1(r)U_2(r)e(Nr/p)。原 nu_H(p)<<H^-1，未在 prime 子集重归一化。R56 的抽象共同序列共振反例不是原三因子序列。历史完整 SOURCE 仍 OPEN。

证明对每 p,r!=0,tau 一致
\[
 |U_{i,p}(r;\tau)|\ll (pX)^{1/2}(\log X)^{5/2}.
\tag{57.1.1}
\]
因此对任意固定圆周弧 I 长<=1/X，选择原完整匹配行 r/p∈I（不对 h/d/n/k 另加掩码），其未投影物理输出满足
\[
 \sup_N |Z_I(N)|\ll (H/X)(\log X)^5,\quad
 \boxed{\sum_{X\le N\le2X}|Z_I(N)|^4\ll X^{-2/5}(\log X)^{20}.}
\tag{57.1.2}
\]
这是原真实算术结构排除 R56 单个窄频率簇共振的严格估计。与旧低频盒不同，I 可位于任意圆周位置，不限制原物理 Poisson 频率 h_i、内容或 determinant。没有证明原未付主体集中于少数这样的 I，不能把所有弧分别小量相加后声称全源关闭。固定 I 的真实行选择器在原 Q 前使用，原完整 Q 的秩一修正可由 R39/R42 对真实子源另付 O(X^-1/5) 计数第四矩；未在 Q 后另删 r。

## 2. 恢复原乘法因子并证明反共振
记 a=dk，A=T H_i~X^1/2；n~M~X^1/2，a,n 都小于 p for large X。将固定光滑 f(exp(s)) 作普通 Fourier 反演 on log scale，记 F(s)=f(exp(s)), F∈C_c^infty(R)，
\[
 f(dnk/(X\tau))=\int_{\mathbb R}\widehat F(t)
 (a n/(X\tau))^{2\pi it}\,dt .
\]
L1 norm of hat F finite, independent X,p,tau. For each t define
\[
 A_t(a)=a^{2\pi it}\sum_{dk=a}\Lambda(d)\rho(d/T)\chi(k/H_i),\quad
 B_t(n)=\mu(n)\eta(n/M)n^{2\pi it}.
\]
All true Lambda prime powers and mu support/sign retained. Absolute cap A_t(a)<<L d_2(a), L=log X; sum_{a<=CA}|A_t(a)|²<<A L^5 by d_2²<=d_4, divisor mean O(A L³); sum |B_t|²<<M. Constants independent t. For fixed r!=0, by Cauchy and exact additive orthogonality,
\[
 |\sum_{a,n} A_t(a)B_t(n)e(-ran/p)|²
 \le\sum_a |A_t(a)|² \sum_{v\bmod p}|\sum_n B_t(n)e(-rvn/p)|²
 =p\sum_a |A_t(a)|²\sum_n |B_t(n)|².
\]
The extension from supported a to all residues is legitimate since a<p, no repeated a residue; same for n. Here AM~X. Integrate absolute using hat F L1 and |(X tau)^(-2pi it)|=1, giving (57.1.1). Uses actual product structure, though sign cancellation of mu itself is not required by this bound. This excludes single-row amplitude X of R56 Fejer synthetic input; not a proof of generic double Mobius cancellation. The same argument works for fixed tau derivatives by replacing f with its derivative in log scale times bounded tau factors, but not needed for this pointwise consumer. No claim for arbitrary nonseparable historical masks.

## 3. Original physical narrow arc consumer
Reduced fractions r/p with p prime and 0<r<p are distinct with circular spacing >=H^-2 (up to fixed scale constants). Arc of length 1/X contains O(1+H²/X)=O(H²/X) of them since H²/X→infty. From (57.1.1), each original physical coefficient satisfies
\[
 |N^{-1}\nu_H(p)p^{-1}U_1 U_2|\ll H^{-1}L^5.
\]
Therefore abs sum in I << (H²/X)H^-1 L^5 = X^-7/20 L^5. Counting N gives X*(X^-7/20)^4 L^20=X^-2/5 L^20. No prime density inside arbitrary short arcs assumed. Even if I chosen depending on N, unprojected pointwise bound still holds; no extra Q assertion for moving I. More generally at most K fixed arcs give pointwise K times this bound, not a dense-spectrum result. R56 model produced fourth >=X/L^4 through a narrow cluster, now that isolated mechanism cannot occur on the actual full matching row source.

## 4. Remaining true obstruction and stop
Across entire circle O(X) arcs suffice to cover all rows; the above bound cannot be summed to get o(1). R55 global additive sieve energy sum_{p,r}|U_i|²<<H² X L^10, hence total abs physical coefficient sum <<L^10 (Cauchy); with local arc cap and smooth large sieve grouping one does not automatically get counting fourth o(1). No actual inter-arc signed cancellation or global anti-concentration estimate sufficient for original fourth target. Searched standard Type II bilinear additive exponential sum Cauchy/orthogonality (https://androma.org/page/Analytic%20Number%20Theory%20III%3A%20Exponential%20Sums%20and%20Additive%20Problems; search excerpt only); proof above self-contained. Keep R45–56 stops/restarts; stop tuning arc width/number as proxy for full source, uniform dense Jacobi norm already stopped. Reopen only actual remaining signed source estimates or verified historical same-source mapping with remaining consumers. Historical SOURCE and all prior external inputs OPEN. Finite check.js verifies finite-field bilinear identity/bound and fraction spacing, not analytic asymptotics; no Lean, independent review or peer review.
