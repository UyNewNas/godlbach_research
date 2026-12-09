# Round 83 — negative original modular factor ratios and four-distinct marked-label covariance

Date 2026-12-10. Parent 550eba82b0b54e94c8d21563c4b1ef665d742919. NOT_PROVED.
Spectrum 60%, Ratios 40% research priorities (not measured compute). Preserve original arithmetic goals, all earlier stops, R37.3–37.5 frozen conditions. Standalone report, no previous files/index changed. Direct prime-sampling attempt from R82 did not yield an admitted estimate; pivot to the genuinely different negative-ratio sector with its required zero-residue analysis (explicitly excluded without such analysis in R78). Ratios pays real overlapping prime labels in a new sufficient covariance consumer, not the full energy.

## 83.1 Spectrum — full negative-ratio sector including degenerate zero residue and previous intersections

Original R32/R41/R42/R55–82 complete p-independent canonical smooth
lambda_i(m;t)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)),
T_i~X^7/40, M_i~X^1/2, K_i~K=X^13/40, D_i=d_i n_i~B=X^27/40, p~H=X^13/20, t=N/X. Original nu_H(p)<<1/H, no prime renormalization, U_i(theta;t)=sum lambda_i(m;t)e(-m theta), c_pr=nu_H(p)U_1(r/p;t)U_2(r/p;t)/(Xtp), r!=0; Z=sum c_pr(N/X)e(Nr/p). All counting norms on [X,2X], unnormalized. Q/P4 separate, historical SOURCE/final positivity/external inputs OPEN. R75/R76 paid teeth S, R77 physical gcd cutoff G=X^9/20, R78 positive-ratio selector, R79 centered-zero projection retained. Read R78/R79/R82 directly. R82 contiguous cancellation applies to full common source only, not arbitrary p-dependent masks.

### 1. Actual negative-ratio sector and its new degeneracy

Keep R=X^1/40 exactly as R78, with positive coprime 1<=a,b<=R. Select physical six-factor summands satisfying b D_2=-a D_1 mod p. This is a union of slopes, not multiplicity-weighted summation. All d_i,n_i<p, so D_i invertible. For large X any two reduced slope pairs yielding the same modular ratio coincide, because cross determinant has magnitude <=2R²<p. Positive and negative small ratios cannot coincide because the sum of the two positive cross-products lies in (0,2R²]<p. Nonetheless all subsequent positive upper counts permit any additional fixed bounded six-factor mask, independent of r,t, including gcd<G and the complement of R78's positive ratio mask. All slow derivatives retain original smooth weights; no cancellation asserted after arbitrary masks.

For target residue z=m1+m2 mod p,
    D_1(b k_1-a k_2)=b z mod p.
The difference b k_1-a k_2 has magnitude O(R K)=o(p). Thus there are exactly two disjoint cases: nondegenerate difference nonzero, or degenerate b k_1=a k_2, necessarily z=0. These are actual distinct physical sub-sources, not the centered projection of R79.

### 2. Nondegenerate case

For each fixed slope and k_1,k_2 with nonzero difference, D_1 and D_2 are uniquely determined modulo p by z, with no solutions at z=0. Both D_i have O(B/H) representatives in their windows. Grouping d_i,n_i into D_i costs X^eps per tuple by the divisor envelope; apply also to first t derivative. If M_p(z) is the positive envelope of the signed residue mass A_p(z;t), then
    max_z M_p(z) <<_eps X^eps R² K² (B/H)²
                    = X^(2+eps) R²/H²,
    sum_z M_p(z) <<_eps X^(2+eps) R²/H.
For total mass choose D_1 freely, D_2 in one residue, and k_i freely. The slope count is a positive overcount only; the actual source uses each tuple once.

Finite Parseval sum_r |DFT A_p|²=p sum_z |A_p|², followed by original normalization O((XH²)^-1) and sum over O(H) moduli, gives
    E_nd=sup_t sum_pr (|c_nd|²+|c'_nd|²)
         <<_eps X^(2+eps) R^4/H^5 = X^(-23/20+eps).
All needed derivatives handled by the same caps and product rule for 1/t. Additive large sieve on distinct reduced original frequencies r/p at spacing >>H^-2 (frequency-to-N direction, allowing arbitrary p-dependent coefficients), and slow integral Minkowski as R78, gives sum_N |Z_nd|²<< H² E_nd = X^(3/20+eps). For the COMPLETE nonzero r rows per p, exact orthogonality gives
    Z_nd(N)=sum_p nu_H(p)/N [A_p(N mod p;t)-p^-1 sum_z A_p(z;t)].
Hence sup_N |Z_nd|<< X^(1+eps) R²/H² = X^(-1/4+eps), and
    sum_N |Z_nd|⁴ <<_eps X^(-7/20+eps).         (83.1.1)
This is valid under the additional masks specified above.

### 3. Degenerate case, the previously missing zero-residue analysis

Here coprimality of a,b implies k_1=a j,k_2=b j. For each slope there are O(K/max(a,b)) possibilities for j, since k_i~K and R<<K; for each such j there are O(B²/H) choices of D_1,D_2 satisfying the original congruence. Sum over all a,b<=R, using sum 1/max(a,b)<<R (group by max), with actual weights and derivative bounded by X^eps:
    M_p^deg <<_eps (B²/H) K R X^eps
             = X^(21/20+eps).                   (83.1.2)
This signed residue vector is supported only at z=0, with signed coefficient d_p(t) and derivative bounded by M_p^deg. The Fourier coefficients for all r!=0 are constant in r apart from normalization. Thus
    E_deg <<_eps H² (X^(21/20)/(XH²))² X^eps
              = X^(-6/5+eps).
Full original rows give exactly
    Z_deg(N)=sum_p nu_H(p)d_p(t)/N [1_{p|N}-1/p].
At most one p~H divides N; original sum_p |nu_H(p)|=O(1). Both the divisibility part and constant correction are O_eps(X^(21/20)/(XH) X^eps)=O(X^(-3/5+eps)). Therefore
    sum_N |Z_deg|⁴ <<_eps X^(-7/5+eps).         (83.1.3)
No application of the nondegenerate residue cap at the zero slot. By Minkowski, complete negative sector norm is o(1), with E_neg<<X^(-23/20+eps).

### 4. Exact combination with previous frequency, physical and projection deletions

Use the arbitrary extra physical masks in the proof to restrict negative sector to the R78 survivor before frequency selection: gcd<G and no positive small ratio. For its S intersection, transfer E_neg to original tooth amplitudes by Cauchy at cost O(H²/X), including bounded derivative of slow phase; E_tooth<<X^(-17/20+eps). R75 prime-denominator pair-sieve cost <=X^1.56 per band and R76 composite collision cost X^1.44 give fourth moments O(X^(-.14+eps)) and O(X^(-.26+eps)) respectively. Minkowski across O(log X) bands closes intersection. This uses only the already proved frequency-to-N consumers, not complete-r orthogonality on selected rows.

R79 operates on each residue vector A via a LINEAR map P(A)=A-mean(A)-b_p delta_0 with b_p=A(0)-mean(A). To remove negative physical sector from the R79 survivor, need P(A_neg), not merely A_neg. Subtracting mean leaves r!=0 transform unchanged. The negative centered-zero coefficient b_neg is bounded (with first t derivative) by O_eps(X^(21/20+eps)+X^(2+eps)R²/H²), by (83.1.2) and the nondegenerate total mass divided by p. This is O_eps(X^(21/20+eps)). The output of b_neg delta_0 therefore satisfies precisely the same full-row norm and energy bounds as the degenerate slot above. Its S intersection has E_tooth<<X^(-9/10+eps) and fourth moment costs X^(-.24+eps) (prime per band) and X^(-.36+eps) (composite), both summable in counting ell4. This pays the centered correction independently. By linearity P(A_rem-A_neg)=P(A_rem)-P(A_neg); outside S, P(A_neg) has norm o(1). Hence the original full fourth norm is equivalent to the resulting survivor with both signs of the stated small rational modular D-ratios removed, prior masks and centered-zero projection preserved. No unchecked intersections, no raw zero projection equivalence. No assertion that fourth powers differ by o(1) without complementary norm bound. NEW_LOCAL_NEGATIVE_RATIO_SECTOR_NORM_CLOSED=1, NEW_ORIGINAL_FULL_MULTIPLICITY_CLASSES=0.

### 5. Prime-sampling investigation and stop

R82 proved actual contiguous sums of D small but not prime-sampled values D(N+l p). Checked Lichtman's Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier, https://arxiv.org/abs/2309.08522 (abstract: level 66/107 with triply well-factorable weights). The original prime modulus exponent 13/20=0.65 is larger, and even an appropriate single-prime distribution estimate would not itself establish the original double-source signed sampling correlation. Also checked Vaughan identity overview https://encyclopediaofmath.org/wiki/Vaughan_identity and Smooth numbers in arithmetic progressions to large moduli https://doi.org/10.1112/S0010437X2500747X (search extracts on dispersion and smooth-number triple convolution). No verified theorem meeting actual coefficient and modulus requirements; no new theorem imported. The negative-ratio result is finite-field incidence and Fourier energy, a different local result from the attempted direct sampling. STOP both signs of the fixed R small-ratio sector; do not tune R or add overlapping ratio masks for cosmetic progress. Remaining original dense signed correlation, prime-sampled shifted convolution, exact-coincidence counting fourth and historical SOURCE remain OPEN.

## 83.2 Ratios — pay all overlapping marked and selected prime labels in a centered common-b covariance

Original fixed even N, R28–29/R36/R53–82 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^2/3, original histories and masks preserved. Original ABS, V^-, T4^sep, signed energy D_pi(F)=o(lambda_N), stronger rates unchanged. Read R69/R72/R82 directly. L=log N,t=16 log L,delta=t/L,u=L/log y,ell=log u. R72 reference rho(b)=mu²(b) f_delta(b)/(u b) on original rough coprime b<=N^2/3, reference mass Rtot=sum_b rho(b)=O(1), reference parity sum sum_b mu(b)rho(b)=o(1). Good histories as R72 (pi>=Q_hist/2, A_x<=N^1/20); original bad edge mass o(lambda_N), total original edge mass O(lambda_N). R69 actual a_x=f_delta(A_x)/(Z_N pi(x))<< A_x log y/(delta N). Fixed 0<eps<1/16 throughout the N limit. R82 exact retained regression after log mark extraction, with original double-limit cost O(sqrt(eps)) in normalized energy. New result concerns actual common-b squared contrast, NOT R69's direct squared regression on two potentially different rough cofactors, nor R36 unselected B covariance.

### 1. Resolve the actual kernel into BOTH prime labels

Write original selected label q (q>=alpha N^1/3), marked prime r>=N^eps, remaining rough squarefree b>=N^eps, m=A_x r b q. Both primes distinct and neither divides b, all original true reflected primes, weight w, selector chi, cutoffs, squarefree/coprime support enforced. Let h_{x,r,q}(b) be the nonnegative contribution of this actual tuple to the retained H_x(rb) multiplied by log r/log(rb) and divided by rho(b); zero on invalid tuples and where rho=0. At fixed x,r,q,b there is exactly one candidate m, not an independent modeled prime. Explicitly on valid tuples,
    rho(b) h_{x,r,q}(b)
      = a_x f_delta(r b q) log(N-m) w_N(N-m)
        * (log q/log m) chi_N(N-m,A_x rb,q)
        * log r/log(rb).
All original weights retained, f_delta multiplicative on disjoint factors. Set g_x(b)=sum_{r,q} h_{x,r,q}(b); R82 retained F_eps(x)=sum_b mu(b)rho(b)g_x(b), sum_b rho g_x<=1. Denote marginal sums h_{x,r,*}, h_{x,*,q}.

### 2. Uniform actual one-label marginal bounds

By R72 H_x(rb)<=C rho(rb), summing the q contribution and using exact rho(rb)/rho(b)=f_delta(r)/r for valid pairs gives
    h_{x,r,*}(b) <= C/r.
Thus g_x(b)<=C sum_{N^eps<=r<=N^(2/3),prime}1/r=O_eps(1) by prime Mertens. This is a real bounded normalized kernel, not a sign assumption.

For fixed q and b, using |log P|<=L, all selectors/ratios<=1 and f_delta(r b q)<=f_delta(b) yields
    h_{x,r,q}(b) <= a_x L u b << A_x L² b/(delta N).
Here u log y=L. In the original central support, r<=beta N/(A_x b q). Count possible positive integer r by this bound (no +1 needed); replacing prime r by integers ONLY for this positive marginal upper bound gives
    h_{x,*,q}(b) << L²/(delta q).
Consequently for each prime j in either label role define the incidence mass
    L_{x,j}(b)=h_{x,j,*}(b)+h_{x,*,j}(b).
It satisfies sup_(x good,b,j) L_{x,j}(b)<< (1+L²/delta) N^-eps =: beta_N, tending to zero for each fixed eps, since q>=alpha N^1/3. Also sum_j L_{x,j}(b)=2g_x(b), and sum_b rho sum_j L_{x,j}<=2. No independence, no new sieve theorem. Both label roles are required; an r-only bound misses cross-role coincidences.

### 3. Actual centered covariance and all overlap terms paid

For each good original edge e=(x0,x1) set h_{e,i}=h_{x1,r,q}-h_{x0,r,q} with ordered index i=(r,q), and g_e=sum_i h_{e,i}. Positive envelope H_{e,i}=h_{x1,r,q}+h_{x0,r,q}. Each index has two distinct primes; define L_{e,j}=L_{x1,j}+L_{x0,j}, with sup<=2 beta_N up to constants and total integrated incidence<=4. Let
    Cov_e(i,k)=sum_b rho(b) h_{e,i}(b) h_{e,k}(b)
        - [sum_b rho h_{e,i}][sum_b rho h_{e,k}]/Rtot.
If Rtot=0 all kernels zero; otherwise this is exact centered (unnormalized) covariance. Then sum_(i,k) Cov_e(i,k)=sum_b rho |g_e-mean_rho g_e|² >=0.

For pairs sharing at least one prime in ANY role, positivity bounds the absolute raw product subtotal by
    sum_b rho sum_j L_{e,j}(b)²
         <= (sup L_{e,j}) sum_b rho sum_j L_{e,j} << beta_N.
For the reference mean product subtotal, sum over j of (sum_b rho L_{e,j})²/Rtot <= (sup L_{e,j}) sum_b rho sum_j L_{e,j}<< beta_N. Hence uniformly on good edges
    sum_(i,k: label sets intersect) |Cov_e(i,k)| << beta_N=o_eps(1).  (83.2.1)
This controls r=s, q=q', r=q', q=s, and identical/swapped pairs; no factor independence or random signs. All four prime labels in the surviving covariance are pairwise distinct. The true reflected prime conditions for both terms, and the original masks at both histories, remain inside h; there is no assertion that their reflected primes are distinct across histories (possible cross-history coincidences require separate accounting). R36 D0/D1 on unselected B and R69 shared factors in direct squared contrast are not credited again.

By R72 reference parity balance, and bounded mean_rho g_e=O_eps(1) from step 2,
    F_eps(x1)-F_eps(x0)
       = sum_b mu(b)rho(b)(g_e(b)-mean_rho g_e)+o_eps(1)
uniformly. Weighted Cauchy yields squared contrast <=Rtot sum_b rho |g_e-mean g_e|²+o_eps(1), using boundedness of the centered kernels and Rtot=O(1) to pay cross terms. Let C_e^4=sum_(i,k: disjoint label sets) Cov_e(i,k) (signed sum; may be slightly negative). By (83.2.1) the full centered variance differs by O(beta_N), so using its positive part is safe. Sum over good original edges, use original bad incidence and bounded regressions:
    D_pi(F_eps) <= Rtot sum_(e good)c_pi(e) [C_e^4]_+ + o_eps(lambda_N). (83.2.2)
This is a sufficient gate, not an equivalent one or proof of small covariance. Actual overlapping label costs O(beta_N lambda_N) are paid; remaining signed off-diagonal covariance may have full size. Combining R82, if the displayed four-distinct weighted covariance gate is o_eps(lambda_N) for a sequence of fixed eps down to zero, then original signed energy closes by double limit. No stronger fixed-eps omission rate and no original ABS/V^- closure. NEW_PAID_ABS=0; NEW_SIGNED_ENERGY_CLOSED=0; NEW_COMMON_B_LABEL_OVERLAPS_PAID=1.

### 4. Attempt at actual off-diagonal estimate; stop

At fixed prime pairs (r,q),(s,q') and history coefficients, the kernel includes true simultaneous reflected primes N-A_x rbq and N-A_{x'} sbq' in the same b variable, with coupled original masks. Separate upper sieves cannot give their covariance asymptotic or sign; even four distinct labels do not imply independent prime values. Checked Lichtman–Teravainen Averages of the Mobius function on shifted primes, https://arxiv.org/abs/2009.08969 (abstract states averaged shift results and conjectural fixed-shift cancellation), and the journal theorem discussion https://academic.oup.com/qjmath/article/73/2/729/6446139. Averaging over shifts in those theorems is not automatically the actual fixed-N distribution here. No matching arithmetic estimate admitted; original arbitrary fixed w,chi not factored or assumed smooth. Cross-domain idea is covariance incidence grouping as used in dependency graphs, but the actual marginal and overlap bounds above are deterministic, not a stochastic dependency assumption. STOP further generic overlap/mark threshold optimization. Need actual signed four-distinct covariance, direct original signed regression or original ABS/lower deficit. R79 unselected parity supplies remain separate.

## Frozen routes unchanged
37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, masks, common large multiplier and recombination; restart only admitted E_F<=x^(2-Gamma-2omega-eta) or actual strict o(x) consumer with all costs.
37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses; or valid new fixed-N prime supply with full masks.
37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authoritative conditions ../round_37/stopping_signals_round37_3_5.json. Cancelled old 37–50 not inherited; no frozen restart or edits.

## Executed finite diagnostics
117454 nondegenerate tuples, 17820 degenerate tuples, 16 finite Parseval identities (max relative error 3.481222427050907e-15), 824 exact centered projection identities, 31 actual finite reflected-prime label incidence checks. Total 136145 checks/tuples, all passed. Surrogate integer weights/finite ranges, not actual asymptotic certification. Reproduce in Node:

    let nz=0,zero=0,energy=0,projection=0,overlap=0,maxerr=0;
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    const prime=n=>{if(n<2)return false;for(let k=2;k*k<=n;k++)if(n%k===0)return false;return true};
    for(let p of [31,43,59,73])for(let R of [2,3])for(let K of [3,4]){
      if(2*R*K>=p)continue;
      let slopes=[];
      for(let a=1;a<=R;a++)for(let b=1;b<=R;b++)if(gcd(a,b)===1)slopes.push([a,b]);
      let B=2*p,C=Array(p).fill(0),D=Array(p).fill(0),count=Array(p).fill(0),zcount=0;
      for(let d=1;d<=B;d++)if(d%p)for(let f=1;f<=B;f++)if(f%p){
        let h=slopes.find(([a,b])=>(b*f+a*d)%p===0);if(!h)continue;
        let [a,b]=h;
        for(let k=1;k<=K;k++)for(let l=1;l<=K;l++){
          if((d+f+k*l)%3===0)continue;
          let z=(d*k+f*l)%p,w=(d+2*f+k-l)%7-3;
          if(b*k===a*l){if(z!==0)throw Error("zero");D[z]+=w;zcount++;zero++;}
          else{if(z===0)throw Error("nonzero");C[z]+=w;count[z]++;nz++;}
        }
      }
      if(Math.max(...count)>slopes.length*K*K*4)throw Error("cap");
      let zcap=0;for(let [a,b] of slopes)zcap+=B*2*Math.floor(K/Math.max(a,b));
      if(zcount>zcap)throw Error("zero cap");
      let a=C.map((v,i)=>v+D[i]),S=a.reduce((x,y)=>x+y,0),e=0;
      for(let r=0;r<p;r++){let x=0,y=0;
        for(let j=0;j<p;j++){x+=a[j]*Math.cos(2*Math.PI*r*j/p);y+=a[j]*Math.sin(2*Math.PI*r*j/p);}
        e+=x*x+y*y;
      }
      let rhs=p*a.reduce((x,y)=>x+y*y,0),er=Math.abs(e-rhs)/Math.max(1,rhs);
      maxerr=Math.max(er,maxerr);if(er>1e-9)throw Error("parseval");energy++;
      let b0=p*a[0]-S;
      for(let n=0;n<p;n++){let cc=a.map(v=>p*v-S);cc[0]=0;
        let rem=p*cc[n]-cc.reduce((x,y)=>x+y,0);
        if(p*(p*a[n]-S)!==b0*(p*(n===0?1:0)-1)+rem)throw Error("projection");projection++;
      }
    }
    for(let N=300;N<=900;N+=20){
      let D=Math.floor(N**(2/3)),ps=[];
      for(let r=5;r<=N;r++)if(prime(r))ps.push(r);
      let H=new Map();
      for(let b=1;b<=D;b++)for(let r of ps){
        if(r*b>D)break;if(gcd(r,b)!==1)continue;
        for(let q of ps){let m=b*r*q;if(27*m>19*N)break;
          if(27*m<8*N||q===r||gcd(q,b)!==1||gcd(m,N)!==1||!prime(N-m))continue;
          let key=r+","+q;if(!H.has(key))H.set(key,new Map());
          H.get(key).set(b,BigInt(1+m%13));
        }
      }
      let entries=[...H.entries()].map(([key,v])=>({labels:key.split(",").map(Number),v}));
      let left=0n,right=0n,inc=new Map();
      for(let e of entries)for(let j of e.labels){
        if(!inc.has(j))inc.set(j,new Map());
        for(let [b,w] of e.v){let a=inc.get(j);a.set(b,(a.get(b)||0n)+w);}
      }
      for(let e of entries)for(let f of entries)if(e.labels.some(j=>f.labels.includes(j)))
        for(let [b,w] of e.v)left+=w*(f.v.get(b)||0n);
      for(let v of inc.values())for(let w of v.values())right+=w*w;
      if(left>right)throw Error("overlap");overlap++;
    }
    console.log({nondegenerateTuples:nz,degenerateTuples:zero,parsevalChecks:energy,projectionChecks:projection,actualLabelOverlapChecks:overlap,maxRelativeError:maxerr});

No independent recertification of inherited estimates, Lean verification or peer review. Literature search results/abstracts only, no full PDF analyzed. R84 entry: actual original dense arithmetic/prime-sampled signed shifted convolution, and actual four-distinct marked-label covariance or original ABS/lower-deficit supply. Strong Goldbach NOT_PROVED.
