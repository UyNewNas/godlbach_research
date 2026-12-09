# 56.2 Ratios：原粗余因子的局部剩余类中心化与真实远相关

日期 2026-12-09。基线 f7c1c0855c8256937640fc85f20f2174562e144b。固定每个充分大偶数 N；原 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史 X、ABS 与 signed fiber energy 不变。三线冻结。NEW_PAID_ABS=0, NOT_PROVED。

## 1. 原参考符号均值在增长小模数上统一支付

继承 R54 的真实参数 L=log N,w=log L,t=16w,delta=t/L,v=4log t,y=exp(v/delta),u=t/v,ell=log u。原 reference W(b)=mu²(b) f_delta(b)1_{P^-(b)>y,(b,N)=1}, g(b)=mu(b)W(b)=mu*h，h(q^j)=1 for q<=y or q|N, q^-delta otherwise (prime q,j>=1). R54 (54.2.3) proves sum h(d)/d^(1-zeta)<=L^(1+o(1)), zeta=log u/log y, u log u=(4+o(1))w. Reuse rather than reprove that Euler/Rankin bound.

Let integer Q<=L^(1/2), (a,Q)=1. For x in [N^(4/5),2N], prove uniformly
\[
\left|\sum_{b\le x,\ b\equiv a\bmod Q}g(b)\right|\ll x L^{-9/5}.\tag{56.2.1}
\]
Convolution exact: only d coprime Q contributes, inner mu(k), k<=x/d, k≡a d^-1 mod Q. For d<=x^.9, x/d>=N^.08, Q<=const*(log(x/d))^.5 <= log(x/d) eventually. Use classical unconditional Siegel–Walfisz for Möbius on reduced classes: for fixed A,B, q<=log^B z, sum_{n<=z,n≡a(q)}mu(n)<<_{A,B} z log^-A z. Reference search: Tenenbaum et al., Multiplicative functions in large arithmetic progressions (https://tenenb.perso.math.cnrs.fr/PPP/BV.pdf, search excerpt explicitly notes Siegel–Walfisz for mu); Iwaniec–Kowalski Analytic Number Theory Corollary 5.29 pointer https://mathoverflow.net/questions/405013/reference-where-the-siegel-walfisz-theorem-for-the-m%C3%B6bius-function-is-proved. Only classical arbitrary log saving invoked, not claimed effective constants or uniform exp(-c sqrt log z). With A=5, inner bound and sum h/d<=L^(1+o(1)) yield O(x L^-4+o(1)). For d>x^.9, drop congruence for absolute cap x/d, same Rankin bound as R54 yields x L^(-47/25+o(1))<=x L^-9/5. No new dependence on Q or N. This is reference (unreflected) only.

For dyadic I=[x,2x) in same domain, let W_{I,a}=sum_{b∈I,b≡a(Q)}W(b). Since Q<y, W support has only reduced classes. By unconditional prime Siegel–Walfisz, in each reduced class there are >> x/(phi(Q)L) primes in I, all >y, excluding at most O(1) primes dividing N; f_delta(q)=1-o(1) uniformly there. Hence
\[
 W_{I,a}\gg x/(\phi(Q)L),\quad
 |\bar\mu_{I,a}|=\left|\sum_{b\in I,b\equiv a(Q)}g(b)/W_{I,a}\right|
 \ll\phi(Q)L^{-4/5}\le L^{-3/10}.\tag{56.2.2}
\]
PNT in AP reference https://kskedlaya.org/ant/chapter-11.html. No inference on actual reflected primes from this bound. Q may grow, e.g. product of primes <=c log log N with c small fixed by Chebyshev so Q<=L^.5. This covers growing local congruence structure, not just a fixed parity class. No need to optimize modulus cutoff.

## 2. Original R54 extracted centered representation

Keep all definitions R53–55: Z_x=Z_N pi(x), A_x small history product, t_x=f_delta(A_x)/(ell Z_x), H_{x,r}(b) actual nonnegative original weight including true reflected prime and all selectors, L_x(b)=sum_r H_{x,r}(b). On typical A_x<=N^.05, b-range intersects only dyadic I of R54 domain. Partition each I into Q residue classes. On each reduced class define \bar L_{x,I,a} as W-weighted mean, \bar mu as above. Exact centering:
\[
\sum_{b\in I,a}W(b)\mu(b)L_x(b)
=\sum W(b)(\mu(b)-\bar\mu_{I,a})(L_x(b)-\bar L_{x,I,a})
+\bar\mu_{I,a}\sum W(b)L_x(b).
\]
Define C_Q(x)=-t_x sum of first terms (zero on atypical or zero-mass fibers), C_Q^b clip to [-1,1]. Sum of removed mean terms bounded by L^-3/10 t_x sum W L_x<=L^-3/10 E[R/ell|X=x] on typical histories. R29 UI and R54 actual rare history bound pay omitted atypical terms, and R53 extraction L1 error o(1) is unchanged. Thus E_pi |C_Q^b-F|=o(1), uniformly for Q in stated range. R28–29 bounded energy continuity and edge comparison give
\[
\mathcal D_\pi(F)=\mathcal D_\pi(C_Q^b)+o(\lambda_N).\tag{56.2.3}
\]
No replacement of original F, ABS or energy target; this is a legitimate auxiliary representation. Do not apply continuity to unbounded C_Q.

## 3. Actual variance improvement and remaining obstruction

Projection on cells (I,a) removes all residue-class mean variation from the Cauchy variance budget. Exact weighted total-variance identity within I:
\[
\sum_{b\in I}W(b)(L_x(b)-\bar L_{x,I})^2=
\sum_a\sum_{b\in I,a}W(b)(L_x(b)-\bar L_{x,I,a})^2+
\sum_a W_{I,a}(\bar L_{x,I,a}-\bar L_{x,I})^2.
\]
The last term is nonnegative and is no longer charged by the new Cauchy upper bound with t_x² W_tot. We have not proved this term was large or the remaining variance small. Expand within-class covariance exactly as R55, with W_{I,a} denominators. The absolute bound 2L sum_{b∈I,a} W H_r remains; summing a gives the same original short-pair bound, not new payment. Far covariance now within fixed residue classes; both reflected primes N-A_x r b, N-A_x s b and the original selectors are still present. Local residue means and ordinary Siegel–Walfisz for reference mu do not imply matching centered prime-pair correlation. Attempted applying prime AP uniformity after b≡a(Q): modulus A_x r Q and moving N, and even a first moment of reflected prime alone cannot supply two prime correlations plus actual w,chi. No estimate on remaining far covariance adequate for original energy or ABS. No claim of equidistribution for actual reflected pairs.

Maintain R42–55 stop/restart; do not repeat mean or short-distance cutoff, or tune Q to count more auxiliary progress. Only actual fixed-N weighted original B/ABS/V^- or signed energy/correlation supplier reopens core. No new ABS payment. Finite check.js verifies weighted variance identity with surrogate weights, not actual arithmetic estimates. No Lean or independent review; classical external SW inputs not independently reproved. NOT_PROVED.
