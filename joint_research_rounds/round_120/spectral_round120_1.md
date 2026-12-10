# 120.1 Spectrum — mixed payment of individual zero strata and density-weighted energy
Date 2026-12-10. Parent a74ea5f3b30ed1810a6cb17c67eb3d779080f065. NOT_PROVED. 60% research emphasis, not measured compute.
Preserve canonical R32/R41/R42/R55–119 actual lambda_i, T_i~T=X^7/40,M_i~M=X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20, original prime rows p~H, nu_H,t=N/X, unnormalized counting ell4, SOURCE,Q/P4 separate, positivity/external inputs. Work on actual R98 first primitive a~Q=X^q, nonzero determinant, original first-side weights/signs/row phases, fixed eta in R98. R106 permits second d true prime coprime a, n=gz, squarefree g and gcd(z,a)=1, mu(g)mu(z) retained, for q<=.400 in its scope. R98 cap on original first side retained; no new arithmetic mask. R113/114 first-side deletions optional, not needed here. All inherited estimates only within stated scopes; no independent full recertification. Proposed new middle region, not full Goldbach proof.

## 1. Classical input and scope
Read R119.1 and R89/90 actual reports directly. Huxley hybrid estimate (https://doi.org/10.1112/jlms/s2-13.1.53); additionally Jutila's hybrid density estimate for 4/5<=beta<=1 with exponent 2+epsilon, verified from Klurman et al., Multiplicative functions in short arithmetic progressions, published HTML Lemma 7.3 and its proof, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.12546 ; corroborating explicit threshold https://mathoverflow.net/questions/270034/explicit-zero-density-estimate-for-dirichlet-l-functions . Original Jutila bibliographic record https://journals.msp.org/mscand/article/view/1943 . This is over ALL primitive characters of conductor <=2F, not the recent fixed-modulus 7/3 result arXiv:2507.08296, which was inspected at abstract level and NOT substituted. No PDF analyzed. With Y=F^.001 define d_beta=4.8024(1-beta) for beta<.8 and 4.002(1-beta) for beta>=.8. Number of primitive chars with a zero Re>=beta, |Im|<=Y is <=F^(d_beta+eps). Good no zero >=.65, ordinary bins [beta,beta+.001), beta=.650,.651,...,.979, top >=.98. Shift good to .652 and ordinary bin to sigma=beta+.002, top no shift. R119 disk/Mellin proof extends to sigma>=.652: center 1.01+it0, outer radius 1.01-sigma+.0008, Borel radius +.0006, target +.0003, inner .005, three circles and Cauchy; same zero-free region, polynomial L bound and derivative costs. Finite Euler exclusion for (z,a)=1 costs X^o(1): sum_{p<=log²X}p^-sigma<=O(log^(2(1-sigma))X)=o(log X), other p|a contribute o(log X). Y polynomial on gamma>=.24, fix sufficiently many Mellin/Fourier derivatives before choosing zeta small. Both actual smooth prime d sum <=T^sigma X^(eps+O(zeta)) and mu(z) twisted smooth sum <=(M/g)^sigma X^(eps+O(zeta)), including first t derivative through separation; subtract prime powers and primes dividing a with smaller cost as R119. No claim outside zero-free box. These are inherited contour methods, not an independent certification.

## 2. Actual density-weighted energy of one ordinary stratum
Use actual R101/104/118/119 normalized smooth cutoffs |xi|=|X delta|<=X^zeta, |kappa|<<J X^(2zeta), J=Q/K. Tails paid by arbitrary Schwartz decay including polynomial cost of arbitrary subset projection on tails ONLY. g<=O(J X^(2zeta)), d~T>g, m=a/g, k=kappa/g nonzero, congruence j d z=k mod m. d prime coprime a enforced by induced units (d,m)=1, fixed (z,g)=1 plus induced units give (z,a)=1. For each fixed g and smooth separated mode as R118/119, the actual coefficient is K/phi(m) times D(chi_m) Z(chi_m) Kbar(chi_m) times character in j, where short cap |Kbar|<=O(J X^(2zeta)/g); all actual signs and coefficients retained. Uniform mode bounds for D,Z in section 1 even when the finite Euler factors depend on a. Smooth Fourier separation in normalized d/T,z/(M/g),k/(J X^(2zeta)/g),a/Q,xi/X^zeta,t; use compact support and sufficiently many integrations by parts, sum absolute mode norms including parameter sup and derivative as R119. In particular do not take independent j sup before orthogonality: for each mode, external xi,t dependence bounded outside common j-character sum; derivative product rule.

Orthogonality in j mod m and lift to j mod a give factor <=g/phi(m)<<X^eps g²/Q. Each primitive f~F in stratum induces at most one character per m divisible f, and number of a~Q divisible gf is O(Q/(gF)) when nonempty. Hence number of actual (a,chi_m) for fixed g bounded by F^(d_beta+eps) Q/(gF). Apply BOTH true smooth caps, short cap, and K²:
 E_{g,beta} << X^(eps+O(zeta)) (g²/Q) K² (J/g)² T^(2sigma)(M/g)^(2sigma) * F^(d_beta) Q/(gF)
 = X^(eps+O(zeta)) Q² B^(2sigma) F^(d_beta-1)/g^(1+2sigma).
Pointwise Cauchy over g|a costs tau(a), sum g^-1-2sigma converges; modewise triangle in square-root energy, same for t derivative. Thus
 E_beta << X^(eps+O(zeta)) Q² B^(2sigma) F^(d_beta-1).                 (120.1)
This bound is new relative to R119: count actual induced incidences and use both arithmetic caps rather than take individual primitive-character norm and triangle. No l-infinity contraction of arbitrary stratum.
Full exact-conductor-band sup B X^(eps+O(zeta)) from R104/110/118 positive residue counts and divisor-kernel projection. R98/101 first signed ray cap, row normalization/spacing/demodulation convert layer squared center energy by X²Q², full center sup B/(XQ). R99 fixed-vertex collision degree Q^(2+eps), two full sup factors, layer l2, pair-frequency spacing Q^-4 and slow FTC/Minkowski including t derivative yield
 ||Z Z_beta||_2² << X^(-2.65+eps+O(zeta))(X+Q^4) B^(2sigma) F^(d_beta-1). (120.2)
Exponent E_D=4q-2.65+1.35sigma+(d_beta-1)gamma. Here B=X^.675. This is a mixed product with complete actual band Z; never replace actual layer linearly by a positive surrogate.

## 3. Mixed or direct payment of each actual layer
R119 B fused (z,k) with actual prime shift applies to ANY stratum having the stated zero-free box, not only the entire normal class: restricting the induced sieve to that subset decreases its positive energy, full-band sup remains as before. It gives mixed squared exponent E_B=3q-1.825+.35sigma+max(gamma,q+.175-gamma). R119/R107 individual-character complete comb bound (restoring complete comb on retained g before Poisson, reconcile tails; both terms, original weights and t derivative) and density triangle gives direct ell4 exponent max(e1,e2) where
 e1=.25-q+(.25+d_beta)gamma-(.998-beta)(1-q),
 e2=(-.5+d_beta)gamma-(.998-beta)(1-q).
Top >=.98: no contour, d_top=.08004 from Jutila, e1=.25-q+.33004gamma,e2=-.41996gamma.
Normal class sigma=.652 uses E_B with no density. Assign each ordinary bin independently to mixed B, mixed D or direct. If Z=sum Z_beta, exact triangle yields
 ||Z||_4² <= sum_mixed ||Z Z_beta||_2 + ||Z||_4 sum_direct ||Z_beta||_4.
This is the same positive root mechanism as R107, now with multiple actual strata. Finite bins and uniform strict margins imply full band o(1). In particular no requirement that EVERY individual layer's independent ell4 estimate suffice. Mixed norm exponent is E_B/2 or E_D/2, and direct contribution to squared norm has exponent 2max(e1,e2); compare these for the certificate (both negative suffice).

## 4. Exact continuous rectangle certificate
q in [.396,.400], gamma subintervals [.240,.260],[.260,.280],[.280,.300],[.300,.320]. Beta grid step .001. All exponents at each fixed beta are affine or max of affine functions on rectangles, hence vertex tests prove continuous bounds. Reproducible integer arithmetic below, S=10000, rate=48024 or 40020; scaling S³, normalize by multiplying the comparison exponents by 2:
```js
const S=10000,scale=S**3;
function ex(q,g,b,rate){
 let sig=b+20,d=rate*(S-b),sv=(9980-b)*(S-q)*S;
 return [(3*q-18250+Math.max(g,q+1750-g))*S*S+3500*sig*S,
 (4*q-26500)*S*S+13500*sig*S+(d-S*S)*g,
 (2500-q)*S*S+2500*g*S+d*g-sv,
 -5000*g*S+d*g-sv];
}
let checks=0,overall=-Infinity;
for(let [lo,hi] of [[2400,2600],[2600,2800],[2800,3000],[3000,3200]]){
 let worst=-Infinity,choices=[0,0,0];
 for(let b=6500;b<9800;b+=10){
  let rate=b>=8000?40020:48024,x=[-Infinity,-Infinity,-Infinity,-Infinity];
  for(let q of [3960,4000])for(let g of [lo,hi]){
   ex(q,g,b,rate).forEach((v,i)=>x[i]=Math.max(x[i],v));checks++;
  }
  let opts=[x[0],x[1],4*Math.max(x[2],x[3])],best=Math.min(...opts);
  if(best>=-6000000000)throw Error("margin");
  choices[opts.indexOf(best)]++;worst=Math.max(worst,best);
 }
 let normal=Math.max(...[3960,4000].flatMap(q=>[lo,hi].map(g=>ex(q,g,6500,48024)[0])));
 let top=4*Math.max((2500-3960)*S*S+2500*hi*S+40020*200*hi,-5000*lo*S+40020*200*lo);
 if(Math.max(normal,top)>=-6000000000)throw Error("normal/top");
 overall=Math.max(overall,worst,normal,top);
 console.log(lo,hi,worst/(2*scale),choices);
}
console.log(checks,overall/(2*scale));
```
5280 ordinary-bin vertex checks, all integer magnitudes <2^53; four normal and top checks each. Results (B,D,direct bin counts): .240–.260: -.00351204, (150,22,158); .260–.280: -.004325,(210,0,120); .280–.300: -.00675,(239,0,91); .300–.320: -.0055224,(150,109,71). Normal and top strictly stronger than required. Uniform margin before eps,zeta. D genuinely selected in 131 bin/rectangle combinations. Example exact assignments: first interval B beta=.650.. .799, D .800.. .821, direct .822.. .979; last interval B .650.. .799, D .800.. .908, direct .909.. .979. All ordinary bins have finite fixed width; bound uses bin lower endpoint for density and upper plus buffer for shift. No continuum beta approximation. Choose fixed eps,zeta after derivative orders small enough for uniform margin. Actual R106 paid pieces restored only via justified exact-conductor projection divisor cap. Sum dyadic bands with strict margin. New middle region overlaps R118 high at gamma>=4q-1.298<=.302, but lower/middle residual below .24 remains. R119 proposed complete a<=X^.396 unchanged. No full original norm, positivity, threshold or finite Goldbach verification bridge.

## 5. Stop and audit
Cross-domain: mixed operator norm payment for irregular layers, incidence counting for the actual induced family. Explored recent fixed-modulus density result 7/3, not used because family differs. New input Jutila is classical theorem, applicability verified via published HTML and explicit threshold secondary source, not a proof of it here. Initial simple extension of R119 formulas alone left a positive budget near q=.4,gamma=.22. Stop merely tuning height/stratum thresholds and already covered rectangles; actual lower-middle gap and larger primitive denominators remain, seek true new cross-center/first-side cancellation. No independent recertification of R98–119, no Lean/peer review. NEW_LAYERWISE_MIXED_PAYMENT=1; NEW_DENSITY_WEIGHTED_INDUCED_ENERGY=1; NEW_MIDDLE_Q_0400_STRIP_PAYMENT=1 (stated region, research derivation); NEW_FULL_LARGER_RAY_BAND_CLOSED=0; NEW_FULL_ORIGINAL_NORM_CLOSED=0. Strong Goldbach NOT_PROVED.
