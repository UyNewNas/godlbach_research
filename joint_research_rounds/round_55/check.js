function check(){
 const ok=x=>{if(!x)throw Error("diagnostic failed")};
 let graph=0,degree=0,variance=0,near=0;
 for(let n=3;n<=31;n++)for(let seed=1;seed<=20;seed++){
   let a=Array.from({length:n},(_,i)=>BigInt((i*seed+3)%19)),b=Array.from({length:n},(_,i)=>BigInt((i*i+seed)%23)),dl=Array(n).fill(0),dr=Array(n).fill(0),s=0n;
   for(let i=0;i<n;i++)for(let j=0;j<n;j++)if((i*7+j*11+seed)%17<3){dl[i]++;dr[j]++;s+=a[i]*b[j]}
   const A=a.reduce((x,y)=>x+y*y,0n),B=b.reduce((x,y)=>x+y*y,0n);
   ok(s*s<=BigInt(Math.max(...dl)*Math.max(...dr))*A*B);graph++;
   for(let j=1;j<=5;j++){let cnt=Array(n).fill(0);for(let i=0;i<n;i++)cnt[(i*j)%n]++;ok(Math.max(...cnt)<=j);degree++}
 }
 for(let n=3;n<=24;n++)for(let seed=1;seed<=24;seed++){
   const r=Array.from({length:n},(_,i)=>11+i*i),W=Array.from({length:31},(_,b)=>BigInt(1+(b*seed)%7)),H=r.map((v,i)=>W.map((_,b)=>BigInt((i*seed+b*b+v)%13))),M=W.reduce((a,b)=>a+b,0n),cap=12n;
   let total=0n,diag=0n,far=0n,abs=0n,first=0n;
   const m=H.map(h=>h.reduce((a,x,b)=>a+W[b]*x,0n));
   for(const v of m)first+=v;
   for(let i=0;i<n;i++)for(let j=0;j<n;j++){
     const cov=M*H[i].reduce((a,x,b)=>a+W[b]*x*H[j][b],0n)-m[i]*m[j];total+=cov;
     if(Math.abs(r[i]-r[j])<=3){diag+=cov;abs+=cov<0n?-cov:cov;near++}else far+=cov;
   }
   const l=W.map((_,b)=>H.reduce((a,h)=>a+h[b],0n));
   ok(total===M*l.reduce((a,v,b)=>a+W[b]*v*v,0n)-first*first);
   ok(total===diag+far&&abs<=2n*7n*cap*M*first);variance++;
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",graph_cauchy_cases:graph,power_map_degree_cases:degree,weighted_covariance_cases:variance,near_pair_cases:near,note:"Integer graph and surrogate weighted covariance checks; not independent verification of asymptotic estimates."}
}
console.log(JSON.stringify(check(),null,2));
