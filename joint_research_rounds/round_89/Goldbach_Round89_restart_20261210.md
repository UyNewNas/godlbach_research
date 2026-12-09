# Round 89 — simultaneous full nonzero shift low-amplitude payment; actual marked parity and two-prime-core supply

Date 2026-12-10. Parent e518b0c749d904e6798bf63a66d45cc74cb789a3. NOT_PROVED.
Spectrum 60%, Ratios 40% research emphasis, not metered compute. Original goals and frozen R37.3–37.5 restart conditions unchanged. Standalone report; previous files/index untouched. No full original fourth norm, ABS, V^-, signed energy or strong Goldbach closure.

## 89.1 Spectrum — all nonzero long shifts paid simultaneously on a low-product-amplitude frequency domain

Keep R32/R41/R42/R55–88 complete common actual canonical lambda_i(m;t)=sum_(dnk=m) Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/K_i)f_i(m/(Xt)), T_i~X^7/40,M_i~X^1/2,K_i~K=X^13/40,B_i~B=X^27/40,H=X^13/20,t=N/X. U_i(theta;t)=sum lambda_i(m;t)e(-m theta); original nu_H(p)<<1/H, no prime renormalization. Original Z=sum_(p~H,r!=0) nu_H(p)/(Xtp) U1(r/p;t)U2(r/p;t)e(Nr/p), counting ell4 on [X,2X]. Q/P4 separate; historical SOURCE/final positivity/external inputs OPEN. R88 read directly. Retain its exact smooth row-preserving filter J_X, G_X=J_X U1 U2, filtered physical coefficient D_F(j;t)=int G_X e(j theta)dtheta. Original Z=N^-1 sum_p nu_H(p)sum_l D_F(N+l p;t) exactly. This is the complete source, not the hard physical masks or projected vectors of earlier rounds.

### 1. All nonzero shifts and actual joint amplitude set

Fix eta=1/100; take Jmax=floor(X^(7/20+eta))=floor(X^9/25). R88 tail proof pays |l|>Jmax to any fixed negative power uniformly, by smoothness of J_X and original source. Keep l=0 separately; it is not paid. Let P_X(theta)=sum_(1<=|l|<=Jmax) sum_p nu_H(p)e(l p theta). All signed products distinct as R88, so ||P_X||_2²<<Jmax/H = X^-29/100. The same bound holds with fixed bounded weights beta_l. In particular no assumption of random phases or independence. The truncation is an explicit instance of the already proved R88 tail estimate, not an optimization of packet size.

Define M_i(theta)=sup_(t in [1,2]) (|U_i(theta;t)|+|partial_t U_i(theta;t)|). Original support and divisor envelope apply also to the second t derivative: each fixed derivative of the smooth f on its compact scale has bounded size. R87 Parseval argument yields integral |partial_t^j U_i|²<<X L^c for j=0,1,2 and a fixed c, L=log X. Fundamental theorem of calculus and Cauchy on an interval of length one give integral M_i²<<X L^c. On J_X!=0, R88 k-Poisson proof gives M_i<< B L. Thus integral M1 M2<<X L^c. All actual signs and windows retained.

Let E_X={theta:J_X(theta)!=0, M1(theta) M2(theta)>X^a}, a=59/50. This is a fixed measurable frequency selector independent of t and N. The threshold is selected to pay the entire nonzero multiplier, not merely increase a packet size. On E_X, both M_i >> X^(a-27/40)/L=X^(101/200)/L, by the other side's cap. Also |E_X|<<X^(1-a)L^c=X^-9/50 L^c. There is no claim of small signed moment on E_X from its measure.

### 2. Simultaneous full nonzero-shift payment on the complement

For G_lo=1_(E_X^c) G_X, the same fixed multiplier applies to its t derivative, bounded by O(M1 M2) (and zero where J_X=0). Both have L∞ cap O(X^a) and L1 cap O(X L^c). Interpolation gives
    ||G_lo||_4+||partial_t G_lo||_4 << X^(1+3(a-1)/4) L^O(1)
                                      = X^(227/200) L^O(1).
For the *entire* nonzero truncated shift output on this frequency part,
    Z_lo(N;t)=N^-1 int_T G_lo(theta;t) P_X(theta)e(N theta)dtheta,
Hausdorff–Young and Holder give
    ||Z_lo(.;t)||_ell4 <= X^-1 ||G_lo||_4 ||P_X||_2
                         << X^(-1+227/200-29/200)L^O(1)
                         = X^-1/100 L^O(1).
The t derivative has the same bound; slow integral Minkowski as R88 gives sum_N |Z_lo(N;N/X)|^4 <<_eps X^(-1/25+eps)=o(1). This pays ALL nonzero shifts simultaneously on the actual low-product part of the frequency integral, unlike R88's small-cardinality packet theorem. The frequency mask need not be smooth: split AFTER the exact R88 smooth periodization and tail truncation. Do not claim separate infinite shift periodization or row interpolation for this measurable mask. Original output equals the sum of the l=0 filtered term, the high-product nonzero truncated output, the newly paid low-product output and negligible tail. Norm equivalence holds with the sum of the first two terms, not each separately. No cancellation between l=0 and high-product nonzero terms is ruled out. No new physical tuple mask, no reapplication of Q, no claim of full counting norm or actual high-product integral saving.

Attempted to use a Vinogradov–Vaughan prime exponential bound for P_X: individual P_H(l theta) is small away from its major arcs, but summing all l loses a polynomial factor, and separate estimates do not yield weighted cancellation against the high-product spectral set. Search returned the Vaughan theorem discussion https://kokunoyumeto.github.io/open-math-courses-public/courses/NT-DIRL/NT-DIRL-14.html and Large values of exponential sums with multiplicative coefficients https://arxiv.org/abs/2604.02306 (abstract only; no matching theorem admitted). R88's global exponent 9/80 (without tail slack) remains an upper-bound budget for the full nonzero aggregate, not a lower bound or necessity. Cross-domain technique: adaptive joint-amplitude restriction and Fourier operator interpolation; actual arithmetic supports the bounds but the high-product correlations remain open. STOP further amplitude thresholds, packets and filters as proxies for a real high-amplitude joint estimate. NEW_FULL_NONZERO_LOW_AMPLITUDE_PAYMENT=1, NEW_FULL_ORIGINAL_FOURTH_NORM_CLOSED=0.

## 89.2 Ratios — actual marked parity of the rough cofactor and actual unselected B-core aggregate lower bound

Original fixed even N, R28–29/R36/R53–88 Omega_N, omega_m=log(N-m) f_delta(m), Z_N,A_c,B_c,A_c^kappa,D<=N^2/3,J_c,rho_c,w,chi,eta, histories and all original targets ABS,V^-,T4^sep,D_pi(F)=o(lambda_N) retained. R36/R76/R77/R79/R88 read directly. L=log N,t=16 log L,delta=t/L,v=4 log t,y=exp(v/delta),u=L/log y,ell=log u. No selected masks relaxed in the original consumers. New theorem concerns an UNSELECTED true supply and partial sign, not the original total Mobius sign.

### 1. Actual partial parity asymptotic in the R88 arithmetic region

Keep R88 actual label tuples A,r,q and coefficient C=Arq<=N^9/20, A squarefree small history <=N^1/20 coprime N, r,q distinct true primes >y coprime N, q>=alpha N^1/3. R88 assumed r>=N^eps; the proof of its positive supply estimate did not need that polynomial lower bound, only r>y, distinctness and C in the stated range. For this round allow r>y including subpolynomial sizes; prove all needed estimates below. For fixed tuple, let I_C be any interval in original central reflected-prime window with exact endpoint conventions, determined by original b and core restrictions; may be empty. Restrict b=(N-P)/C to positive rough squarefree coprime C N, P true prime in I_C, with all these original restrictions. Either c=Arb<=D (original A label) or c=Ab<=D (actual B core with two ordered primes r<q) can be used, since each imposes an interval in b. In both cases C has at most two ordered label representations by unique factorization. No arbitrary noninterval mask may be dropped to claim a selected lower bound.

Let Y1=exp(L/ell²); for sufficiently large N, y<Y1=N^o(1). Define common mark set J1={p prime:y<p<=Y1,p∤N}, R1(b)=# of such prime divisors of b. For each C use J1,C=J1 excluding p|C, which makes no change on true b coprime C. Put
    g_C(p)=0 if p|N, 1/p if p|C, 1/(p-1) otherwise, p<=y,
    V_C(y)=prod_(p<=y)(1-g_C(p)),
    M_C=f_delta(C)|I_C|V_C(y)/phi(C).
For either interval convention above define T_C=sum_valid log P f_delta(Cb), T_C^sgn=sum_valid (-1)^R1(b) log P f_delta(Cb).
We prove, uniformly over original D and any label subfamily, for each fixed A0>0,
    sum_labels |T_C^sgn| = o(1) sum_labels M_C + O_A0(N L^-A0). (89.2.1)
This is a real partial parity estimate with the genuine fixed N prime P, not parity of the reference measure. It does not assert full Mobius parity.

Proof. First omit f_delta(b) and squarefree/coprime-to-rq conditions on b, keeping roughness and mark set J1,C. Work with actual prime-log weights. For squarefree h composed of j<=k+1 marks, k=ceil(20 ell), impose h|b. For such h, h<=Y1^(k+1)=N^((k+1)/ell²)=N^o(1). It is coprime C N and to all sieve primes <=y. For a squarefree d composed of sieve primes <=y not dividing N, d|b and h|b mean exactly P=N mod C h d, reduced residue. Main term of prime-log count is |I_C|/phi(C h d), with ratio to |I_C|/phi(C h) given by g_C(d), same dimension bound as R88. Use sieve level D_s=N^1/40. Eventually C h d <=N^49/100. The quantitative fundamental lemma with bounded sieve weights, dimension bounded by an absolute constant, gives relative O(exp(-s)) for s=log D_s/log y=u/40, plus endpoint prime AP errors. Source explicitly verified Tao Notes 4 Corollary 19 and Lemma 17, https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/ (HTML). Thus rough prime-log weighted count for h|b is
    |I_C| V_C(y)/[phi(C)phi(h)] * (1+O(exp(-u/40)))
       + O(sum_(d<=D_s) E(C h d) + D_s L),
where E is the ordinary maximum reduced-residue endpoint theta error. The endpoint convention term can instead be included in each E; it is harmless on summing over triples, because all C h d<=N^.49 and multiplicity is divisor-type. Coprime p|N excluded from sieve because if p|N and p|b then P=p, impossible for small p in central window.

Use exact finite binomial expansion of (-1)^R=(1-2)^R, truncated at k. Taylor remainder in variable z for (1-z)^R on [0,2] has absolute value <=2^(k+1) binom(R,k+1), since |1-z|<=1. This is valid also when R<=k with zero remainder. Therefore actual signed rough count is approximated by the sum over h with <=k mark factors weighted (-2)^omega(h), with error bounded by the same count over h of k+1 mark factors weighted 2^(k+1). Model sign is prod_(p in J1,C)(1-2/(p-1)). The same remainder inequality, applied to independent model Bernoulli variables of probabilities 1/(p-1), bounds the error of its truncated expansion by (2 B_C)^(k+1)/(k+1)!, where B_C=sum_(p in J1,C) 1/(p-1). This is only an evaluation of a finite Euler product; the model is NOT assumed for actual primes. By prime Mertens,
    B_C=ell-2 log ell+O(1)= (1-o(1)) ell
uniformly, since log Y1/log y=u/ell², removal of p|N costs O(u/y), and removal of two primes r,q costs O(1/y). Hence model product has absolute value <=exp(-2 B_C)=o(1), and the factorial remainder is o(1) (k~20ell, use k!>=(k/e)^k). Summed absolute main-term multipliers <=prod_(p in J1,C)(1+2/(p-1))<=exp(2B_C), which is polynomial in u. The quantitative sieve error exp(-u/40) times this is o(1), including the remainder term.

Sum actual AP errors over all C,h,d with the absolute multiplier 2^omega(h), and two possible label representations of C. For each modulus j=C h d<=N^.49, the total weighted multiplicity is O(tau(j)^A1) with fixed A1: number of ordered triple factorizations <=tau(j)^2 and 2^omega(h)<=tau(j), not a growing exponent k. Ordinary Bombieri–Vinogradov with arbitrary log saving is applicable to theta uniformly in reduced residues and endpoints. Weighted version follows from Cauchy, trivial E(j)<<N L²/j and standard divisor harmonic moment bound sum_(j<=N)tau(j)^(2A1)/j<<L^O(1). The latter follows, e.g., from tau(n)^m<=tau_(2^m)(n) for fixed positive integer m (encode m weak two-part compositions at each prime by a nonnegative 2^m cell array with prescribed margins). Thus total weighted AP error is O_A0(N L^-A0). Endpoint convention error summed over triples similarly is O(N^.49 L^O(1)), negligible. This is all absolute before cancellation. The proof applies to arbitrary label subfamilies, even with varying endpoints. Classical BV reference https://kokunoyumeto.github.io/open-math-courses-public/courses/NT-DIRL/NT-DIRL-15.html; no new unverified distribution theorem used.

Restore b squarefree and coprime C N AFTER the sign expansion. The sign has absolute value one, so cost is bounded by the actual positive removed mass, not by a large sum of absolute expansion coefficients. As R88, per C exclude O(N/(Cy)) candidates from large prime squares and divisibility by r,q; coprimality to N automatic since P prime >=alpha N and b<=beta N/C, C polynomially large. Sum log weights over C multiplicity <=2 and harmonic sum costs O(N L²/y)=O_A0(N L^-A0). For the remaining rough b, f_delta(b)=1+O(u t^-4) uniformly (each factor p^-delta<=t^-4, #prime factors<=u); restore f_delta(C) by multiplication and f_delta(b) by absolute mass error O(u t^-4) times true positive supply. R88 positive asymptotic follows identically with h=1, and this restoration bound is o(1) times its summed main term plus negligible AP error. This proves (89.2.1). In particular both actual partial parity masses T_C^±=(T_C±T_C^sgn)/2 have averaged asymptotic M_C/2 at the R88 summed accuracy.

This counts nearly all logarithmic-scale rough prime-factor opportunities: B_C~ell. It DOES NOT prove full mu(b)=(-1)^R1(b) times (-1)^(number of prime factors >Y1). The residual band has reference prime harmonic mass about 2 log ell, which still grows; even a bounded count would not imply its parity independent of R1. No arbitrary original w or chi may be inserted into the signed asymptotic; they may correlate with the sign. Thus R79 full rough parity and original selected signed regression remain open. NEW_ACTUAL_PARTIAL_PARITY_ASYMPTOTIC=1.

### 2. Direct true B_c aggregate lower bound in the original core domain

Take the concrete region A<=N^1/100, A squarefree with primes in [exp(1/delta),y] not dividing N; r in J1, q in [N^7/20,N^9/25] true primes not dividing N. Then r<q eventually and C=Arq<=N^9/20. Use b as above, c=Ab, so the actual two distinct primes r,q give an original B_c term. IF original D>=beta N^13/20/y, then c=m/(rq)<=beta N^13/20/y<=D, with full central interval I_C. No original D is enlarged; if it is smaller the stated concrete aggregate lower bound is not claimed. Both b and c are polynomially large, so c>1. Every original B_c pair from this subregion is counted at most once, because A is complete small part of c and b=c/A, and r<q separates their roles. All actual f_delta weights and true P retained. This differs from R88's A_c marked supply: it treats the two marks as the actual B_c quotient, not as a new higher-prime consumer.

Let T_N=delta N (N/phi(N)). As R88 lower-main-term proof, V_C(y)>> (N/phi(N))/log y, 1/phi(C)>=1/C. The positive Euler sum over A with its small-part restriction is >>v by product expansion and Markov bound on log A (R88 proof). The q reciprocal-prime sum is bounded below by an absolute positive constant, and sum_(r in J1) f_delta(r)/r ~ ell, since f_delta(r)>=1-t^-4. Both q and r exclude divisors of N at negligible cost. Therefore sum_labels M_C >> ell T_N. Positive R88 estimate extended above with h=1 yields sum_labels T_C >> ell T_N, AP error negligible since T_N>=delta N. Consequently
    sum_(1<c<=D) B_c >> ell T_N.
By (89.2.1), EACH of the two partial parity classes of c, defined by R1(c)=R1(b) since A small, contributes >> ell T_N on this actual subregion. This does not assert full rough parity class lower bounds.

To insert original J_c and rho_c, use R76 B_c<<ell m_c and R36 m_c=a0 f_delta(c) S2(cN) (N/c)/log(N/c). Work explicitly at T_N rather than assume any unstated normalization of S(N). S2(N) comparable to N/phi(N) by comparing factors (p-1)/(p-2) to p/(p-1), ratio product converges absolutely. On original c<=N^2/3, log(N/c)>=L/3, so m_c/T_N<< f_delta(c) R_sing(c)/(t c), R_sing(c)=prod_(p|c,p>2)(p-1)/(p-2). Positive Euler product for small p<=y is O(v) (R72), and for rough primes <=N^2/3 the sum of local weights is ell+O(1); hence for any fixed s>0,
    sum_c m_c s^k_c <<_s T_N exp((s-1)ell).
Here k_c=#rough primes dividing c. This follows by dropping c<=D only in a positive upper bound and using v u=t. With s=2, mass k_c>4ell is O(T_N exp((1-4log 2)ell))=o(T_N). Its B_c mass by R76 is o(ell T_N), also within either partial parity class. On k_c<=4ell, J_c=(k_c+2)(k_c+3)/2<<ell², and original rho_c>=1/3+o(1). Therefore
    sum_c rho_c B_c/J_c >> T_N/ell,
also separately for both partial parity classes, under stated D condition. For reference mass use s=1/2 on k_c<ell/2, giving exponentially small mass and J_c>=1, and J_c>>ell² otherwise. Thus sum m_c/J_c<<T_N/ell². Using the actual R76 uniform upper cap B_c<=C_B ell m_c, choose a sufficiently small fixed kappa>0: the low-supply set B_c<kappa ell m_c contributes <=kappa ell sum m_c/J_c and cannot account for the positive weighted aggregate. Hence
    sum_(B_c>=kappa ell m_c) m_c/J_c >> T_N/ell².
This removes the conditional nonvanishing SELECTED mass premise of R76's coverage statement for this original cutoff region, but is only a positive reference mass of actual good supply, not all or almost all reference mass. No claim of selected bad-core mass small, V^- small, or full parity supplies. The stated T_N scale is explicit, no new assumption about original Z_N normalization or stronger error rate. Original ABS and stronger rates untouched.

### 3. Remaining arithmetic and stop

The actual partial parity input uses only divisibility by products of medium marks below the BV range, while the original parity requires the residual rough part; no proof of its joint sign with the marked part is obtained. R89.2.1 is not an estimate for arbitrary original selection masks. The actual B_c aggregate and positive-mass high supply do not give original local lower deficit: the bad core set may still carry selected weight. Checked recent search results on multiplicative functions and shifted-prime distribution, https://tenenb.perso.math.cnrs.fr/PPP/BV.pdf (search snippet only, no PDF analysis; not admitted); quantitative sieve source explicitly verified above. Cross-domain technique: finite probability-generating polynomial with rigorous Taylor remainder, evaluated by arithmetic factorial moments, not a model independence hypothesis. STOP further partial mark cutoffs/moments or aggregate positive mass as proxy for full signed estimates. Reopen on true residual parity correlation with marked sign, original selected signed consumer, or actual bad-core/lower-deficit estimate. NEW_ACTUAL_B_AGGREGATE_LOWER=1, NEW_PAID_ABS=0, NEW_SIGNED_ENERGY_CLOSED=0.

## Frozen routes unchanged

R37.3 conductor FROZEN_NO_ADMITTED_RESTART: original four-distinct signed term, actual masks, common large multiplier and recombination; restart admitted E_F<=x^(2-Gamma-2omega-eta) or strict o(x) consumer with all costs.
R37.4 P5/P7 FROZEN_NO_ADMITTED_RESTART: actual weighted return lower bound or source lower and singleton upper with original losses, or valid new fixed-N prime supply with full masks.
R37.5 quaternion/actual prime graph FROZEN_NO_ADMITTED_RESTART: direct quantitative original prime-edge mass lower bound or original sufficient core plus paid true degree/common-neighbor estimates.
Authority ../round_37/stopping_signals_round37_3_5.json inherited unchanged. New unselected partial parity and B aggregate do NOT meet original restart conditions. Cancelled old 37–50 not inherited.

## Executed finite diagnostics

1891 exact integer binomial Taylor remainder bounds, 12 exact finite parity Euler product identities, 2878 true finite reflected-prime B-pair orientation checks, 6720 finite Fourier amplitude split identities (floating tolerance 1e-8). Total 11501. All passed. Supporting finite identities only, not asymptotic certification. Reproduce in Node:
    let tail=0,par=0,bPairs=0,split=0;
    const C=(n,k)=>{if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v};
    for(let n=0;n<=60;n++)for(let k=0;k<=n;k++){
      let s=0n;for(let j=0;j<=k;j++)s+=(-2n)**BigInt(j)*C(n,j);
      let exact=(-1n)**BigInt(n),err=s-exact;if(err<0n)err=-err;
      if(err>2n**BigInt(k+1)*C(n,k+1))throw Error("Taylor");tail++;
    }
    for(let n=1;n<=12;n++){
      let den=Array.from({length:n},(_,i)=>i+3),lhs=0n,rhs=den.reduce((a,b)=>a*BigInt(b-2),1n);
      for(let m=0;m<1<<n;m++){let w=1n,s=1n;
        for(let i=0;i<n;i++)if(m>>i&1)s=-s;else w*=BigInt(den[i]-1);
        lhs+=s*w;}
      if(lhs!==rhs)throw Error("parity");par++;
    }
    const prime=n=>{if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true};
    const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
    for(let N=200;N<=700;N+=10)for(let c=2;c<=Math.floor(N**(2/3));c++){
      let x=0,y=0;
      for(let r=5;r<=11;r++)if(prime(r))for(let q=13;q*c*r<=19*N/27;q++)
        if(prime(q)&&27*c*r*q>=8*N&&prime(N-c*r*q)&&gcd(r*q,c*N)===1)x++;
      for(let r=5;r*r*c<=19*N/27;r++)if(prime(r))for(let q=r+1;q*c*r<=19*N/27;q++)
        if(prime(q)&&r<=11&&q>=13&&27*c*r*q>=8*N&&prime(N-c*r*q)&&gcd(r*q,c*N)===1)y++;
      if(x!==y)throw Error("B orientation");bPairs++;
    }
    for(let n of [16,32,64])for(let seed=0;seed<20;seed++){
      let g=Array.from({length:n},(_,i)=>((i*7+seed)%19-9)),p=Array.from({length:n},(_,i)=>((i*5+seed)%13-6));
      for(let T of [4,8,12]){
        let low=g.map(x=>Math.abs(x)<=T?x:0),hi=g.map((x,i)=>x-low[i]);
        for(let k=0;k<n;k++){let a=0,b=0,c=0;
          for(let j=0;j<n;j++){let z=p[j]*Math.cos(2*Math.PI*j*k/n);a+=g[j]*z;b+=low[j]*z;c+=hi[j]*z;}
          if(Math.abs(a-b-c)>1e-8)throw Error("split");split++;
        }
      }
    }
    console.log({taylorRemainderChecks:tail,finiteParityProductChecks:par,BPairOrientationChecks:bPairs,amplitudeSplitChecks:split});

No independent recertification of inherited estimates, Lean verification or peer review. R90 entry: actual high-joint-amplitude nonzero shift correlation together with l=0 original residual, and true residual parity jointly with marked sign or actual original ABS/lower-deficit. Strong Goldbach NOT_PROVED.
