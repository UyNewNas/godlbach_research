function checkRatios(){
 const ok=x=>{if(!x)throw Error("ratios check failed")};
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 function sfFactors(m){let a=[];for(let d=2;d*d<=m;d++)if(m%d===0){m/=d;if(m%d===0)return null;a.push(d)}if(m>1)a.push(m);return a}
 let actualEndpoints=0,oneLabels=0,twoLabels=0,pureParityTests=0,lossTests=0,parityProduct=0;
 for(const N of [100,180,300,500,1000,2000,5000,10000]){
  const endpoints=[];
  for(let m=1;m<N;m++)if(8*N<=27*m&&27*m<=19*N&&gcd(m,N)===1&&prime(N-m)){
   const fs=sfFactors(m);if(!fs)continue;const qs=fs.filter(q=>q>3);endpoints.push({m,qs,w:1+(N-m)%7});actualEndpoints++;
   const k=qs.length,den=qs.reduce((a,b)=>a+b,0);
   if(k>=2){let sum=0;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)sum+=qs[i]+qs[j];ok(sum===(k-1)*den)}
  }
  for(const par of [-1,0,1]){
   let A=new Map(),B=new Map();
   for(const {m,qs,w} of endpoints){
    let k=qs.length;if(par!==-1&&k%2!==par)continue;
    for(let q of qs){let c=m/q;if(c<=1||c**3>N*N)continue;ok((sfFactors(c).filter(p=>p>3).length)%2===(k+1)%2);A.set(c,(A.get(c)||0)+w);oneLabels++}
    for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){let c=m/(qs[i]*qs[j]);if(c<=1||c**3>N*N)continue;ok(sfFactors(c).filter(p=>p>3).length%2===k%2);B.set(c,(B.get(c)||0)+w);twoLabels++}
   }
   if(par!==-1){for(const c of A.keys())ok(!B.has(c));pureParityTests++}
  }
 }
 for(let k=0;k<1024;k++){
  const b=Array.from({length:5},(_,i)=>BigInt((k>>(2*i))&3)),w=[1n,2n,3n,4n,5n];
  for(let s=1;s<32;s++){
   let mass=0n,mean=0n,loss=0n;
   for(let i=0;i<5;i++)if(s>>i&1){mass+=w[i];mean+=w[i]*(1n-b[i]);let z=1n-b[i];if(z>0)loss+=w[i]*z*z}
   ok((mean>0n?mean*mean:0n)<=mass*loss);lossTests++;
  }
 }
 // Exact signed Bernoulli product, rational probabilities 1/(q+1).
 for(let n=1;n<=10;n++){
  const qs=[3,5,7,11,13,17,19,23,29,31].slice(0,n);let signed=0n;
  for(let s=0;s<2**n;s++){let w=1n,k=0;for(let j=0;j<n;j++){if(s>>j&1)k++;else w*=BigInt(qs[j])}signed+=(k%2?-w:w)}
  ok(signed===qs.reduce((a,q)=>a*BigInt(q-1),1n));parityProduct++;
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",actual_reflection_endpoints:actualEndpoints,one_factor_labels:oneLabels,two_factor_labels:twoLabels,pure_parity_restriction_checks:pureParityTests,weighted_lower_loss_Cauchy_checks:lossTests,signed_product_checks:parityProduct,note:"y=3 and positive integer stand-in weights; parity restriction is a diagnostic on actual finite support, not the original full source or a counterexample to the asymptotic conjecture."};
}
console.log(JSON.stringify(checkRatios(),null,2));
