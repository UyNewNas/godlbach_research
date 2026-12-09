function ratiosCheck(){
 const ok=x=>{if(!x)throw Error("Ratios diagnostic failed")};
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 function fac(m){let a=[];for(let d=2;d*d<=m;d++)if(m%d===0){m/=d;if(m%d===0)return null;a.push(d)}if(m>1)a.push(m);return a}
 let endpoints=0,labels=0,fibers=0,cores=0,majorityChecks=0,modelChecks=0;
 for(const N of [100,180,300,500,1000,2000,5000,10000]){
  let byX=new Map(),byC=new Map();
  for(let m=1;m<N;m++)if(8*N<=27*m&&27*m<=19*N&&gcd(m,N)===1&&prime(N-m)){
   let fs=fac(m);if(!fs)continue;let qs=fs.filter(q=>q>3),k=qs.length,x=fs.filter(q=>q<=3).reduce((a,b)=>a*b,1),w=BigInt(1+(N-m)%7);
   if(!byX.has(x))byX.set(x,[0n,0n]);byX.get(x)[k%2]+=w;endpoints++;
   const add=(c,type)=>{if(c<=1||c**3>N*N)return;let f=fac(c),xc=f.filter(q=>q<=3).reduce((a,b)=>a*b,1),kc=f.filter(q=>q>3).length;
    ok(xc===x);ok(kc===k-(type==="A"?1:2));if(!byC.has(c))byC.set(c,{x,kc,A:0n,B:0n});byC.get(c)[type]+=w;labels++};
   for(const q of qs)add(m/q,"A");
   for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)add(m/(qs[i]*qs[j]),"B");
  }
  for(const [x,mass] of byX){let minority=mass[0]<=mass[1]?0:1;let ga=0n,bm=0n;for(const row of byC.values())if(row.x===x&&row.kc%2===minority){let {A,B}=row;bm+=B;if(4n*B>=A)ga+=A;cores++}ok(ga<=4n*bm);if(mass[minority]===0n)ok(ga===0n);fibers++;majorityChecks++}
 }
 // Two pure fibers with equal endpoint total weight; unconditional parity
 // balance does not imply conditional overlap. This is an abstract diagnostic.
 for(let a=1;a<=100;a++){const p=[[BigInt(a),0n],[0n,BigInt(a)]];ok(p[0][0]+p[1][0]===p[0][1]+p[1][1]);ok(p.every(w=>w[0]===0n||w[1]===0n));modelChecks++}
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",actual_reflection_endpoints:endpoints,actual_factor_labels:labels,small_factor_fibers:fibers,majority_source_core_checks:cores,aggregate_majority_checks:majorityChecks,balanced_pure_fiber_model_checks:modelChecks,note:"finite y=3 and integer weights; verifies parity/history and nonbad inequality, not asymptotic f_delta or original unknown w,chi"};
}
console.log(JSON.stringify(ratiosCheck(),null,2));
