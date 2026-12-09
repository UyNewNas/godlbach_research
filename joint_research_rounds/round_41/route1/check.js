function checkSpectral(){
 const ok=x=>{if(!x)throw Error("spectral check failed")};
 function choose(n,k){let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-j+1)/BigInt(j);return v}
 let centering=0,localDivisor=0,residueMoments=0;
 for(const p of [3,5,7,11,17,29])for(let seed=1;seed<=24;seed++){
  const A=Array.from({length:p},(_,r)=>r?((r*r+seed*r+3*seed)%13)-6:0);
  const B=Array.from({length:p},(_,r)=>r?((r*r*seed+2*r+7)%17)-8:0);
  const P=A.reduce((a,b)=>a+b,0),R=B.reduce((a,b)=>a+b,0);
  const C=A.map((a,r)=>r?(p-1)*a-P:0),D=B.map((b,r)=>r?(p-1)*b-R:0);
  for(let n=0;n<p;n++){
   let un=0,cen=0;for(let r=0;r<p;r++){un+=A[r]*B[(n-r+p)%p];cen+=C[r]*D[(n-r+p)%p]}
   let ram=n===0?p-1:-1;
   let lhs=p*cen-p*(p-1)**2*un+(p-1)**2*P*R;
   let rhs=p*(p-1)*(P*B[n]+R*A[n])-2*(p-1)*P*R+P*R*ram;
   ok(lhs===rhs);centering++;
  }
 }
 for(let e=0;e<=120;e++){ok(choose(e+2,2)**4n<=choose(e+80,80));localDivisor++}
 for(let X of [40,80,120,250])for(let p of [3,5,7,11,17,29])for(let seed=1;seed<=8;seed++){
  const vals=Array.from({length:3*X+1},(_,m)=>BigInt(((m*m+seed*m)%15)-7));
  let lhs=0n,rhs=0n,cap=0n;
  for(let n=X;n<=2*X;n++){
   let sum=0n,sm=0n,count=0n;
   for(let m=1;m<=3*X;m++)if((m-n)%p===0){sum+=vals[m];sm+=vals[m]**4n;count++}
   ok(sum**4n<=count**3n*sm);lhs+=sum**4n;rhs+=sm;if(count>cap)cap=count;
  }
  let maxMult=BigInt(Math.floor(X/p)+1),total=vals.slice(1).reduce((a,b)=>a+b**4n,0n);
  ok(rhs<=maxMult*total&&lhs<=cap**3n*maxMult*total);residueMoments++;
 }
 // Q=X^(13/20); physical exponent with nu=1/p and the threshold nu=X^-3/5.
 ok(25-2*13===-1);ok(25-13-12===0);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",exact_centering_residue_cases:centering,prime_power_divisor_inequalities:localDivisor,residue_fourth_moment_cases:residueMoments,nu_inverse_p_exponent:"-1/20",nu_threshold_exponent:"-3/5"};
}
console.log(JSON.stringify(checkSpectral(),null,2));
