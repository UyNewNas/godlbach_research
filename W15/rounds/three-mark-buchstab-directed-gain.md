# W15 — two/three-mark Buchstab feedback and directed gain certificate
Date 2026-12-12. Parent STATUS a2aa4941c79f4775bfe26ec5c3d418fbe3a27d82. DESIGN_INCOMPLETE. Locked target N=p+rq, p,q prime, r=1 or prime, r^2<=q, all sufficiently large even N. R07/R08/R09/R12 remain unchanged. No new unconditional arithmetic lower bound claimed this round.

## External interface audit
Reopened Wang/Zhu/Song arXiv:2612.04863v1, screenshots pp.5–7,10–15, and Lichtman arXiv:2309.08522v1 pp.20–21 (Proposition 5.2). The latter controls SIGNED sums of discrepancies with three separately 1-bounded modulus coefficients, uniformly over moving primitive residue of size <x^(1+eps), with first sequence rough and SW. It is not an absolute sum over arbitrary coefficients on the product moduli. The new paper's Lemma 3.12 has an actual convolution realization (Lemmas 3.5–3.6), and separate rank-one/two treatment via Heath-Brown identity, rough SW, completed interval Kloosterman estimates (3.7–3.11). Checked the statements and proof structure; did not independently verify every analytic error, coarse coefficient identity and all factorization support branches. In particular, do not infer factorability merely from pointwise existence of a divisor packing. Treat Lemma 3.12 and its selected-subset and three-mark cap interfaces as candidate imports, not accepted W15 providers. See https://arxiv.org/pdf/2612.04863 and https://arxiv.org/pdf/2309.08522 .
Clarification to previous STATUS: Proposition 4.1 states a prime-complement upper coefficient K; its proof actually bounds the sifted count at cutoff rho'=rho-minus, rho=19/96, followed by the limit rho'->rho. If validated, this provides a conditional upper bound for that specified rough family (not for arbitrary roughness such as .1). Never use K as the .1 parent upper. This is not an independently audited new supplier.

## Exact two-level feedback, conditional arithmetic supplier
Let X=N even, m=N-ab, a<b<a^2, with original bad-semiprime source. Fixed central cutoffs and disjoint inner Cartesian cover can be used, then take central truncation/mesh to zero after N grows. For r>s>l distinct prime marks, exponents u,v,w, define S_r(y), S_rs(y), S_rsl(y) with actual divisibility and P^-(m)>=y on the SAME source. Take h=.04. Then exactly
S_r(r)=S_r(X^h)-sum_{X^h<=s<r} S_rs(X^h)+sum_{X^h<=l<s<r} S_rsl(l).
No independence, no squarefree assumption, no double counting across least marks r. On central source r<m eventually. Normalize H_N=S(N)X/(2log^2 X), full central limiting source mass log2*X/log X. The earlier conditional single-mark cap T(u)=v(u)=min((1+u)/2,(32-34u)/39,57/64-1.5u) has T>3u for .1<=u<rho. For u in this range the first two mark squares hold: 2u<T and u+2v<=3u<T; triple lower used only when T>u+v+3w, which ensures full third square u+v+2w<T. Residual cutoff h<=v and w respectively. With normalized fbar=f/(2e^gamma), Fbar=F/(2e^gamma), fixed T, the DDE gives d/dz(Fbar(R/z)/z)=-fbar(R/z-1)/z^2 and d/dz(fbar(R/z)/z)=-Fbar(R/z-1)/z^2 on lower-positive ranges; fbar=0 for s<=2. Applying identities twice exactly restores baseline single-mark lower integral with fbar((T-u)/u)/u^2. No gain from expansion alone.
On any compact triple box where u<=mu=25/128, define candidate new T3 via branch W(u,v,w)=min((66-34w)/107,153/256-3w/8,1-2v), requiring W>(1+u)/2 (strict activation), new physical T3 slightly less than W but >T, and full squares. Use only improvement on admissible positive lower region; default T elsewhere, zero when lower parameter<=2. Added lower coefficient is
Delta3=4log2 * integral [fbar((T3-u-v-w)/w)-fbar((T-u-v-w)/w)]/(u v w^2) du dv dw.
This is an exact analytic gain formula, conditional on actual marked sieve imports and source gluing. Both terms have the same real source. Note selected subset cap for two marks I={u,v}: T2=max(T,v(u+v)), whenever strictly better and physical levels satisfy full squares; complement marked tests are vacuous for this subset. Residual appended square tests still required. Alternative direct double upper bound at its actual cutoff v gives added lower coefficient
Delta2=4log2 * integral [Fbar((T-u-v)/v)-Fbar((T2-u-v)/v)]/(u v^2) du dv.
For each (u,v) child, choose either direct improved double upper or expanded triple feedback, whichever gives smaller upper. The pointwise max of their gain densities after integrating w is a valid limiting candidate if implemented by piecewise compact boxes with strict margins; do not ADD gains on the same child. Finite disjoint child partitions can approximate the maximum. These are W1/W2-type feedback on identical actual source, rather than unrelated model subtraction.

## Executed numerical sensitivity (not rigorous floating point)
Python SciPy cumulative_simpson on s-grid spacing 1e-4 to s=16, using method of steps for s*fbar and s*Fbar; initial s*Fbar=1 (1<=s<=3), s*fbar=0 up to2 and log(s-1) on [2,3]. CubicSpline interpolation, Gauss-Legendre product quadrature with 64,128,256 points per axis; triangular transform u in [lo,hi], v=h+(u-h)y, w=h+(v-h)z. At 256:
low [.1,t=499/3000]: Delta2=.007828469225964774; Delta3=.007129097343989867; per-child max=.010742204413968027.
64: .007828415007539634,.0071291300315877775,.010742138697432166.
128: .00782824244052194,.007129092890810377,.010742064225971822.
high [t,rho]: both gains zero in these particular branches/cutoff; for W branch, W<=153/256-3*.04/8=.58265625 < (1+t)/2=.583166..., so activation impossible. For T2 high zero also follows since v(u+v)<=57/64-1.5(u+.04)<=.582? at t: .581125; T(u)>=~.59375 on high except lower end .583166 (v increasing then decreases to .59375), hence v(u+v)<T. These facts do not rule out other branches/cutoffs.
Combined gain leaves historical R09 gap substantial; conditional single-mark total 3.0153 plus this approximate .0107422 still far below 5.86. No double count with parent-upper alternative or existing high seed.

## Directed rational certificate for Delta3 only (no floating point)
Use disjoint 0.001 grid boxes [i/1000,(i+1)/1000] x [j/1000,(j+1)/1000] x [k/1000,(k+1)/1000] in low region u<.166, w>=h=.04, strictly ordered except boundaries of measure zero. Choose T3 as rational millionth floor of branch cap at worst endpoints minus 1e-6, require T3>T(u_hi). All retained boxes have default s0>=2, new s1<=4; thus new s>2 and complete square conditions. For 2<=s<=4, fbar(s)=log(s-1)/s and fbar'(s)=(s/(s-1)-log(s-1))/s^2 >7/480 because log3<11/10 (exp(1.1)>3 from first six Taylor terms). 4log2>8/3. Box gain >= (8/3)*(7/480)*volume*(T3-Told_hi)/(u_hi v_hi w_hi^3). Floor every box contribution to 10^-14. Reproducible Python Fraction script:
```python
from fractions import Fraction as F
S=0
count=0
scale=10**14
for i in range(100,166):
    for j in range(41,i):
        for k in range(40,j):
            T3=min((66000-34*(k+1))*1000//107,
                   153*1000000//256-375*(k+1),
                   1000000-2000*(j+1))-1
            T1hi=500000+500*(i+1)
            T1lo=500000+500*i
            if T3<=T1hi: continue
            if T1lo<1000*((i+1)+(j+1)+3*(k+1)): continue
            if T3>1000*(i+j+5*k): continue
            val=F(8,3)*F(7,480)*F(T3-T1hi,(i+1)*(j+1)*(k+1)**3)
            S+=val.numerator*scale//val.denominator
            count+=1
assert count==30514
assert S==118245448273
print(F(S,scale))
```
Actually executed: 30514 boxes, exact lower coefficient 118245448273/10^14=.00118245448273. Strict physical level margins can be taken on each retained cell (T3 is below cap by at least 1e-6; T3>T1hi>=activation lower endpoint; positive lower parameter except possibly default equality, which uses zero). In the limiting integral, baseline T can be approached from below; boundary strips negligible at fixed h. This certifies the analytic increment only, not the arithmetic import. Conditional safe low lower target 2.7538+.00118=2.75498, high .2615, combined 3.01648; with new reported Chen 1.98819 and inherited parent upper 7.798, balance -2.79333. The two/three-mark adaptive floating point result is not a certified lower bound.
## Next
Finish independent audit of Lemma 3.5 labelled-box factorization and Lemma 3.12 support/normalization. The narrow branches here are too small to close R09; next examine other three-/four-mark caps or directly strengthen the parent upper bound, always using same-source signed feedback, with actual proof obligations rather than repeating threshold optimization. No new unconditional bound, Lean validation or full proof; historical .00045 high seed remains pending independent review.
