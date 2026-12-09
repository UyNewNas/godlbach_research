# 58.2 Ratios：多项式素数模式与原远伸缩相关的准入失败

日期 2026-12-10。基线 806df2a4ffc83c67f60a35cc823235fd4f7b478d。固定每个充分大偶数 N；严格保留原 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史、原 ABS 与 signed fiber energy。R37.3–37.5 冻结。NEW_PAID_ABS=0, NOT_PROVED。

## 1. 直接尝试原远协方差

继承 R53–57：A_x 为原完整小因子历史乘积，Z_x=Z_N pi(x), t_x=f_delta(A_x)/(ell Z_x)；H_{x,r}(b) 保留 r prime, y<r<=N^(1/8), b rough squarefree, all original selectors, true P=N-A_xrb prime。R56 原每个 dyadic residue cell C=(I,a mod Q) 的中心化 covariance
\[
 K_{x,C}(r,s)=\sum_{b\in C} W(b)H_{x,r}(b)H_{x,s}(b)-
 \frac{(\sum_{b\in C}WH_{x,r})(\sum_{b\in C}WH_{x,s})}{\sum_{b\in C}W}.
\]
原 R55 对角及近配对、R56 参考局部均值、R57 有限参考 Fourier modes 已处理；本轮不再调阈值。目标仍为控制原远配对 sum with t_x² W_tot and real pi, 或直接支付原 ABS/V^-/signed energy；不以无权平均替代。

实际远配对的素数模式包含
\[
 r,\ s,\quad P=N-A_xrb,\quad P'=N-A_xsb.
\]
尝试用 Green–Tao–Ziegler finite-complexity linear patterns 或 Tao–Ziegler polynomial patterns，以及 2026 正式期刊 Quantitative asymptotics for polynomial patterns in the primes (DOI 10.1112/mtk.70103, arXiv:2405.12190) 直接给出匹配主项。此次检索并读取以下公开摘要/索引：
- https://annals.math.princeton.edu/2010/171-3/p08 及 Tao higher order Fourier notes 7 (2010-06-05), explicit exclusion of commensurate binary prime forms;
- https://arxiv.org/abs/1603.07817 and https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/polynomial-patterns-in-the-primes/B46C46EEC613F34152B7904E83EA0E3F : n+P_j(m) with distinct leading coefficients, independent n,m average;
- https://www.repository.cam.ac.uk/items/d2dfc099-20d7-4556-9793-8a6a03009102 and journal abstract DOI 10.1112/mtk.70103: quantitative generalized von Neumann, Gowers uniformity and Siegel model. Journal full text/find not accessible this turn; no precise new theorem asserted from inaccessible text.
No new external result admitted as proof.

## 2. Check actual variable transformations, not merely keyword match

For fixed x,r,s with r!=s, the two reflected forms of b have proportional homogeneous parts (-A_x r),(-A_x s). Thus the original fixed-b-variable pair is not a finite-complexity affine system for the Green–Tao linear theorem. If instead fix b and vary r,s, the four forms have homogeneous parts (1,0),(0,1),(-A_x b,0),(0,-A_x b). Each reflected form proportional to its own prime variable. The same binary obstruction persists in this alternative. Merely appending free variables or invertible linear changes cannot turn proportional linear parts into nonproportional parts. Coefficients also grow with N; no fixed-coefficient theorem automatically handles original scales/selectors.

Trying polynomial progression form: set P=N-A_xrb, m=s-r. Then P'=P-A_xbm. Exact, but P is not independent of b,r, and must satisfy P≡N mod A_x b and (N-P)/(A_x b)=r prime, also s=r+m prime and original roughness/window/selection. Fix b gives prime pairs in r with a changing coefficient; varying b leaves a product bm, not a single fixed polynomial in m, and restriction P≡N mod A_x b depends on b. Standard polynomial progression theorem with independent translate n and shift m does not give this constrained variable-slope count. Replacing by independent n would enlarge support; that may yield some nonnegative upper bound but not the signed difference of K nor the matching centered constant. Another transformation u=rb,v=sb produces two linear reflection forms but exact constraint su=rv with b common, together with r|u,s|v. Discarding it removes exactly the coupling under attack. These are exact variable checks; no claim that every possible polynomial/dispersion theorem is impossible.

The covariance subtracts actual first moments in the same reference cell, so even an asymptotic for an unrestricted two-prime pattern with local factors does not automatically imply covariance zero. Must retain local conditions, actual normalization, weights w,kappa,chi and correct uniformity through growth of A_x,r,s, residue class and dyadic scales. No such matched arithmetic estimate obtained. The signed mean results R54–57 are reference results, not actual reflected prime correlations. No new necessary condition or alternative target; no new actual ABS, T4^sep/V^- or signed energy payment.

## 3. Stop and restart
Maintain R42–57 original stop/restart. Stop direct use of finite-complexity linear or standard independent-translate polynomial progression results for this constrained original product pattern. Reopen only with genuine fixed-N weighted arithmetic supply paying original ABS/deficit/correlation or signed energy. Finite check.js checks exact stretch identities only (not prime asymptotics). No Lean, independent review or peer review.
