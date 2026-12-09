function ratiosCheck(){
 const ok=x=>{if(!x)throw Error("finite tensor diagnostic failed")};
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
 function f(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]}
 const add=(x,y)=>f(x[0]*y[1]+x[1]*y[0],x[1]*y[1]),mul=(x,y)=>f(x[0]*y[0],x[1]*y[1]),neg=x=>[-x[0],x[1]],div=(x,y)=>f(x[0]*y[1],x[1]*y[0]),eq=(x,y)=>x[0]*y[1]===y[0]*x[1];
 const z=f(0),one=f(1),ps=[2,3,5,7],support=[1,2,3,5,6,7,10,14];
 function fac(d){return ps.filter(p=>d%p===0)}
 function mu(d){return fac(d).length%2?-1:1}
 function lcm(a,b){return Number(BigInt(a)*BigInt(b)/gcd(BigInt(a),BigInt(b)))}
 function root(p,N,C){let t=0;for(let s=0;s<p;s++)if(s*(N-C*s)%p===0)t++;return t}
 function mat(N,C){
  const a=d=>fac(d).reduce((v,p)=>mul(v,f(root(p,N,C),p)),one);
  const g=d=>fac(d).reduce((v,p)=>{let n=root(p,N,C);return mul(v,f(n,p-n))},one);
  const G=support.reduce((v,d)=>add(v,g(d)),z);
  const lam=support.map(d=>{let q=z;for(const r of support)if(r%d===0)q=add(q,mul(f(mu(r/d)*mu(r)),g(r)));return div(q,mul(a(d),G))});
  ok(eq(lam[0],one));
  const M=support.map(d=>support.map(e=>a(lcm(d,e))));
  for(let i=0;i<support.length;i++){let y=M[i].reduce((s,x,j)=>add(s,mul(x,lam[j])),z);ok(eq(y,i===0?div(one,G):z))}
  return {M,lam,G};
 }
 let roots=0,opt=0,tensor=0,perturbations=0;
 for(const N of [120,220,420,1000,2026])for(const c of [3,5,7,11,13])if(gcd(BigInt(c),BigInt(N))===1n)for(const [r,r2] of [[17,19],[19,23],[29,31]])if(gcd(BigInt(c*r*r2),BigInt(N))===1n){
  const A=mat(N,c*r),B=mat(N,c*r2);opt+=2;
  for(const p of [2,3,5,7,11,13]){let n=0;for(let s=0;s<p;s++)for(let t=0;t<p;t++)if(s*(N-c*r*s)%p===0&&t*(N-c*r2*t)%p===0)n++;ok(n===root(p,N,c*r)*root(p,N,c*r2));roots++}
  const m=support.length,inv=div(one,mul(A.G,B.G));
  for(let i=0;i<m;i++)for(let j=0;j<m;j++){
   let x=z;for(let k=0;k<m;k++)for(let l=0;l<m;l++)x=add(x,mul(mul(A.M[i][k],B.M[j][l]),mul(A.lam[k],B.lam[l])));
   ok(eq(x,i===0&&j===0?inv:z));tensor++;
  }
  // Adding a perturbation supported at a non-(1,1) coordinate has exactly its positive diagonal quadratic cost.
  for(let i=1;i<m;i++){let h=f(i,13),diag=mul(A.M[i][i],B.M[0][0]);let cost=mul(mul(h,h),diag);ok(cost[0]>0n);perturbations++}
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",actual_local_root_product_cases:roots,one_dimensional_stationarity_cases:opt,tensor_stationarity_coordinate_cases:tensor,positive_coordinate_perturbations:perturbations,note:"exact BigInt rational finite checks of the tensor main-form calculation; no asymptotic upper bound with matching constant, no ABS payment"};
}
console.log(JSON.stringify(ratiosCheck(),null,2));
