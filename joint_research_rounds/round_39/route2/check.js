function ratiosCheck(){
 function ok(x){if(!x)throw Error("ratios diagnostic failed")}
 function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
 const ps=[3,5,7,11],den=ps.reduce((a,p)=>a*BigInt(p+1),1n);
 let weightCases=0,local=0,injective=0,actual=0;
 for(let m=1;m<=500;m++){
   let direct=1n;for(const p of ps)direct*=m%(p*p)===0?0n:m%p===0?BigInt(p):BigInt(p+1);
   let sum=0n;
   for(let s=0;s<16;s++){let w=1n,valid=true;for(let j=0;j<4;j++){let p=ps[j],e=s>>j&1?1:2;w*=e===1?1n:BigInt(p);if(m%(p**e)===0)valid=false}if(valid)sum+=w}
   ok(sum===direct);weightCases++;
 }
 for(const p of ps)for(const e of [1,2])for(let N=1;N<=24;N++)if(gcd(p,N)===1){
   let mod=p**e,units=0,hit=0;for(let a=0;a<mod;a++)if(gcd(a,mod)===1){units++;if((N-a)%mod===0)hit++}ok(hit===1&&units===p**(e-1)*(p-1));local++;
 }
 for(let s=0;s<16;s++){
   const seen=new Set();
   for(let d=0;d<16;d++){let n=1;for(let j=0;j<4;j++)if(d>>j&1)n*=ps[j]**(s>>j&1?1:2);
     for(const q of [13,17,19,23,29]){let m=n*q;ok(!seen.has(m));seen.add(m);injective++}
   }
 }
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 for(const N of [100,180,300,500,1000,2000]){
   for(const q of [13,17,19,23,29])if(gcd(q,N)===1)for(let s=0;s<16;s++){
     for(let d=0;d<16;d++){let M=q;for(let j=0;j<4;j++)if(d>>j&1)M*=ps[j]**(s>>j&1?1:2);let direct=0,regroup=0;for(let p=2;p<N;p++)if(prime(p)&&8*N<=27*p&&27*p<=19*N&&gcd(p,N)===1){let m=N-p;if(m%q===0&&ps.every((x,j)=>!(d>>j&1)||m%x**(s>>j&1?1:2)===0))direct++;if(m%M===0)regroup++}ok(direct===regroup);actual++}
   }
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",soft_squarefree_weight_cases:weightCases,reduced_residue_density_cases:local,injective_marked_moduli:injective,actual_reflection_CRT_cases:actual,finite_weights:"probability 1/(p+1) stand-in for p^(-delta); exact BigInt"};
}
console.log(JSON.stringify(ratiosCheck(),null,2));
