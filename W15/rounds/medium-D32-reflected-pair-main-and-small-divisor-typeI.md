# W15-D32 — calibrated reflected-pair singular series and a genuine small-divisor Type I supplier
2026-12-12. DESIGN_INCOMPLETE. Parent D31 8366c3632ed6b87e8e82d8a774cd0663768c6bea fetched. Same rectangle X=N even, L=log X, u=34/125, R=X^u, M=X/R, prime marks r,s in [R,1.1R], q in J=[.55M,.60M]. All target prime q give r²<=q. Keep D31 v=14/125,Y=X^v, W(q)=sum_(l|q,l<=Y²)c_l, |c_l|<=3^omega(l) on squarefree l coprime X. W>=0 and equals 1 on target primes. Denote f(q)=int_R^1.1R dt/[log t log(X-tq)], Ccal_X and A0=Ccal_X/G(Y) int_J f² as D31. Original target unchanged. No Lean, no STATUS/sibling edits, no R09 credit or final positivity. New unconditional evaluation of the AVERAGED FORMAL pair singular-series main, and actual Type I correlation with one real reflected prime and a short divisor polynomial on the second. The four-prime non-diagonal estimate remains unproved.

## 1. Exact pair singular series with the same q-divisor selector
For distinct prime r,s in the mark band with (rs,X)=1, and squarefree l<=Y² coprime X, consider q=l m and the two forms X-r l m and X-s l m. Here l<R since u-2v=6/125. Let S_(r,s)(l) be their ordinary two-form singular series, a deterministic local-density expression (not a theorem about simultaneous primality). At prime p let nu_p be the number of roots of the product of forms mod p. At p=2 (X even, l,r,s odd) nu_p=1. For odd p:
- p|l: nu_p=0 because (l,X)=1;
- p|X: nu_p=1 since r,s are coprime X;
- p=r or s: nu_p=1, because one form constant nonzero and other nonconstant;
- otherwise nu_p=1 when p|r-s, and 2 when p∤r-s.
No overlap of exceptional p=r,s with p|l,X,r-s. Therefore, with w_p=(p-1)/(p-2), a(p)=1/(p-2) and C_X as D30,
 S_(r,s)(l)=2 C_X prod_(p|l) p/(p-2) * w_r w_s *
    sum_(b|r-s,(b,Xl)=1) a(b),
where a is supported on odd squarefree b, multiplicative. This follows from local factor (1-nu_p/p)/(1-1/p)^2. In particular local roots have been counted on actual forms, not an independent Bernoulli approximation.

## 2. Average that formal main over the actual prime marks
Write F_r(q)=1/log(X-rq), q in J. Define
 M_l=(1/l) int_J sum_(r!=s primes,(rs,X)=1) S_(r,s)(l) F_r(q) F_s(q) dq.
This is the formal pair main for the counts with l|q; no actual two-form asymptotic asserted. Uniformly for all supported l and every fixed A, 
 M_l = (Ccal_X g2(l)) int_J f(q)^2 dq + O_A(R² M/(l L^A)).
Proof: the prefactor 2 C_X prod_(p|l)p/(p-2) is O(L^C) uniformly, by elementary Mertens bounds. Factors w_r w_s=1+O(1/R) can be replaced by 1 with power-small error, since the divisor expansion is bounded by L^C for r!=s. Truncate b at Z=L^D0. Tail in the average over distinct prime r,s bounded even by integer pairs: for each b<=R/10, #pairs r,s with b|r-s and r!=s <=O(R²/b+R). Thus tail weighted by a(b) is O(R² Z^-1/2+R L^C), using sum_(b>Z)a(b)/b<<Z^-1/2 and sum_(b<=R)a(b)<<L^C (same Euler product/Rankin as D30). Fixed q weights F_r F_s bounded by O(1) and do not spoil this. For b<=Z, all marks units mod b. SW and partial summation uniformly q give sum_(r prime,r=c mod b,(r,X)=1) F_r(q)=f(q)/phi(b)+O_A(R L^-A) for unit c. Excluding O(1) r|X costs power-small; F_r as a function of r has sup+variation O(1/L), uniformly q. Sum squares over c, then delete same-r diagonal (O(R) per b). After b summation with a(b) and choosing larger SW precision, main is f(q)^2 sum_(b<=Z,(b,Xl)=1)a(b)/phi(b), error O_A(R² L^-A). Extend b to infinity by convergent Euler product with tail O(Z^-1/2). Take D0 after A and all log prefactors; all estimates uniform l because exclusions (b,Xl)=1 are just masks.
Thus main factor after multiplying by 2C_X/l * prod_(p|l)p/(p-2) is
 (2C_X/l) prod_(p|l)p/(p-2) prod_(p>2,p∤Xl)(1+1/[(p-1)(p-2)]).
For l=1 this is Ccal_X. At p|l ratio to l=1 equals
 (1/(p-2))/(1+1/[(p-1)(p-2)])=(p-1)/(p²-3p+3)=g2(p).
Exactly D31's density. Sum c_l M_l, retaining signs:
 sum_l c_l M_l = A0 + O_A(R² M L^-A),
because sum_l |c_l|/l<<L^C and D31 Selberg quadratic sum c_l g2(l)=1/G(Y).
Thus D31's calibrated reference A0 agrees, to arbitrary log accuracy, with the averaged genuine reflected-pair local-density main. This is stronger than just checking the model mean. It does NOT estimate the actual pair-prime counts.

## 3. Exact shifted-prime discrepancy formulation, remove small mark differences
Let C_(r,s)(l) be the actual count of q in J, l|q, X-rq and X-sq prime, and define E_(r,s)(l)=C_(r,s)(l)-(S_(r,s)(l)/l) int_J F_r F_s. Then
 D_W=A0+sum_l c_l sum_(r!=s,(rs,X)=1) E_(r,s)(l)+O_A(R² M L^-A).
This is an exact error decomposition with the local main now evaluated. The new sufficient gate is signed sum E <= A0/6-o(A0) with a strict reserve (e.g. A0/7). No pointwise absolute bound for each r,s required.
For any desired fixed A remove near-diagonal marks 0<|r-s|<=R L^-D1, D1 sufficiently large. There are O(R² L^-D1+R) ordered integer mark pairs. Actual total with W>=0 is <= that count times sum_(q in J) tau(q)^2 << (R² L^-D1+R) M L^C, hence O_A(R² M L^-A). Their formal weighted main is also negligible using S_(r,s)(l)<<L^C and sum |c_l|/l<<L^C. Thus all remaining discrepancies can be restricted to |r-s|>R L^-D1 without changing the required main-order budget. This is an unconditional truncation, not cancellation of the far pairs.
Exact geometric switching: set h=s-r, p1=X-rq,p2=X-sq. Then p1-p2=hq, q|X-p1, and q|X-p2. For h>0, q=(p1-p2)/h, r=(X-p1)/q, s=r+h; ordered h<0 symmetric. This is a bijection with the retained actual range and primality tests. It gives a shared divisor of TWO shifted primes, not two independent divisor sums. In particular merely using PNT in AP for each factor cannot evaluate E.

## 4. Actual Type I supplier for the reflected pair
Take B=X^(1/500)=X^.002. Let a_b be arbitrary real or complex coefficients on squarefree b<=B, |a_b|<=tau(b)^C with fixed C, and let U(n)=sum_(b|n,b<=B) a_b. Keep the first reflected prime genuine. Define
 T_U=sum_(r!=s in mark primes,(rs,X)=1) sum_(q in J) W(q) 1_P(X-rq) U(X-sq).
Then for every fixed A,
 T_U =
 sum_l c_l sum_(b<=B squarefree,(b,Xl)=1) a_b
 sum_(r!=s in mark primes,(rs,X)=1,(b,r-s)=1)
    r/phi(r l b) int_J dq/log(X-rq)
 + O_A(R² M L^-A).
This is unconditional with ordinary prime BV and divisor weights. Proof: expand W and U without replacing signs by absolute values in the main. All l,b coprime r,s because l<=X^.224, b<=X^.002, marks>=X^.272. If p|b and p|l, q=l m and X-sq≡X mod p, so impossible since (l,X)=1. If p|b and p|X, then q≡0 mod p from s invertible, forcing X-rq≡0 mod p; since X-rq>.34X>b, impossible. If p|b and p|r-s, then from X-sq≡0 mod p again X-rq≡0 mod p, impossible. In all remaining cases the simultaneous constraints are exactly q≡0 mod l and q≡X s^-1 mod b. For p1=X-rq, the corresponding residue class mod m=r l b is
 p1≡X mod r l, p1≡X(1-r s^-1) mod b.
It is a unit by the conditions above. The p1 interval is [X-.60Mr,X-.55Mr], length r|J|; substituting p1=X-rq in its li main gives r/phi(r l b) int_J dq/log(X-rq).
Total modulus exponent u+2v+.002=.498<1/2. For fixed modulus m, unique prime r in mark band since remaining l b<X^.226<R, and decompositions l,b at most tau(m)^C. Number of possible s bounded by O(R), even though residue depends on s; use maximal AP error E(m) over residues and endpoints. Thus summed error <=R sum_(m<=O(X^.498)) tau(m)^C' E(m), which is O_A(R X L^-A)=O_A(R² M L^-A) by divisor-weighted BV (ordinary BV plus Cauchy with trivial harmonic divisor bound as D31). This also handles b=1,l=1. No evaluation of the joint prime-pair discrepancy imported. If a weight depending smoothly on p2 scale occurs, partial summation with bounded log-power sup+TV gives same estimate (not needed here).

Concrete use: take a Selberg-square polynomial U(n)=(sum_(d|n,d<=X^.001) lambda'_d)^2 with real |lambda'_d|<=1, lambda'_1=1, squarefree support. Expanded a_b satisfy |a_b|<=3^omega(b), b<=B. Then U>=1_P on the p2 range, hence D_W<=T_U since W>=0. This produces a computable unconditional upper-bound architecture from a genuine Type I supplier. BUT no evaluation showing T_U<=7A0/6 is supplied; such a short support gives poor ordinary sieve constants, and signs of c_l preclude individually upper-bounding each l-term. Alternatively for U(n)=sum_(b|n,b<=B) mu_Mobius(b), U equals 1 on primes but not an upper majorant on composites. Exact D_W=T_U+sum W 1_P(p1)(1_P(p2)-U(p2)); that residual vanishes on prime p2 and is uncontrolled on composites, including B-rough composites. Do not discard it or confuse Type I with prime detection. A further concrete research target is to extend this weighted one-prime Type I supplier to well-factorable b beyond the narrow .002 room, or handle the complementary two-variable terms of a Vaughan/Heath-Brown identity without losing the shared q constraint. No new final positivity.

## 5. External-method stop audit
Evans, Correlations of almost primes (Math Proc Cambridge 174 (2023), https://doi.org/10.1017/S0305004122000251), abstract and journal HTML checked: correlation asymptotics for almost all shifts with restricted E2 factors, and prime/E2 correlations on average. Our hq shifts are coupled to the same q and to X-rq; fixed X cannot be removed by almost-all-shift results. Green–Tao linear forms and polynomial patterns (Tao–Ziegler https://arxiv.org/abs/1603.07817): averaging extra variables is promising, but fixing q leaves r and X-rq affinely dependent in the one-dimensional r variable, and here coefficients grow with X; the nonlinear shared-product system is not a fixed finite-complexity linear system. No theorem transfer. Friedlander–Iwaniec parity-sensitive sieve (https://pmc.ncbi.nlm.nih.gov/articles/PMC19742/) illustrates the need for an actual bilinear input in addition to Type I, not a supplier for our forms. Only abstracts/HTML reviewed, no PDF analysis. 

## 6. Executed checks
Ran /tmp/w15_d32.py with Python Fraction and SymPy. For ten odd primes 3..31, exhaustively enumerated all nonzero mark residues, all X mod p, and both p|l and p∤l cases except forbidden p|X,p|l. 148136 exact local root-count/singular-factor checks and 306 exact local averaged-factor checks passed. Verified g2 local identity and u-2v=6/125. No numerical prime-distribution experiment, no Lean. No proof of the off-diagonal supplier. DESIGN_INCOMPLETE.
