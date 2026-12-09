function check(){
 const ok=x=>{if(!x)throw Error("diagnostic failed")};
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], conj=a=>[a[0],-a[1]], abs=a=>Math.hypot(...a), e=t=>[Math.cos(2*Math.PI*t),Math.sin(2*Math.PI*t)];
 const sum=a=>a.reduce(add,[0,0]);const norm=a=>Math.sqrt(a.reduce((s,x)=>s+abs(x)**2,0));const diff=(a,b)=>abs(add(a,[-b[0],-b[1]]));
 let hermitian=0,actions=0,fejer=0,evenFejer=0,variance=0;
 for(const p of [5,7,11,13,17,19,23,29,31,37,41,43]){
  const m=p-1;let g=2,log;
  for(;;g++){log=Array(p).fill(-1);let a=1;for(let j=0;j<m;j++){log[a]=j;a=a*g%p}if(log.slice(1).every(x=>x>=0))break}
  const ch=(i,t)=>t%p===0?[0,0]:e(i*log[(t%p+p)%p]/m);
  const B=Array.from({length:m-1},(_,i)=>Array.from({length:m-1},(_,j)=>i===j?[0,0]:sum(Array.from({length:p},(_,t)=>mul(ch(i+1,t),conj(ch(j+1,1-t)))))));
  for(let i=0;i<m-1;i++)for(let j=0;j<m-1;j++){ok(diff(B[i][j],conj(B[j][i]))<1e-7);hermitian++}
  for(let t=2;t<p-1;t++){const f=Array(p).fill(0);f[t]=1;f[t+1]=-1;
    const F=Array.from({length:m-1},(_,i)=>sum(f.map((v,s)=>mul([v/Math.sqrt(m),0],ch(i+1,s)))));
    const R=Array.from({length:m-1},(_,i)=>sum(f.map((_,s)=>mul([s?f[(1-s+p)%p]/Math.sqrt(m):0,0],ch(i+1,s)))));
    const BF=B.map(row=>sum(row.map((v,j)=>mul(v,F[j]))));
    for(let i=0;i<m-1;i++)ok(diff(BF[i],add(mul([m,0],R[i]),mul(ch(i+1,-1),F[i])))<1e-7);
    ok(norm(BF)>=(m-1)*norm(F)-1e-7&&norm(BF)<=(m+1)*norm(F)+1e-7);actions++;
  }
 }
 for(let K=2;K<=60;K++)for(let a=0;a<=40;a++){let theta=a/41;const v=sum(Array.from({length:2*K-1},(_,i)=>{let j=i-K+1;return mul([1-Math.abs(j)/K,0],e(j*theta))}));const fk=abs(sum(Array.from({length:K},(_,i)=>e(i*theta))))**2/K;ok(diff(v,[fk,0])<1e-7);fejer++;
 const ev=sum(Array.from({length:2*K-1},(_,i)=>{let j=i-K+1;return mul([j%2===0?1-Math.abs(j)/K:0,0],e(j*theta))}));const f2=abs(sum(Array.from({length:K},(_,i)=>e(i*(theta+.5)))))**2/K;ok(diff(ev,[(fk+f2)/2,0])<1e-7);evenFejer++}
 for(let q=2;q<=20;q++)for(let seed=1;seed<=20;seed++){const w=Array.from({length:80},(_,i)=>1+(i*seed)%7),v=w.map((_,i)=>(i*i+seed)%19),W=w.reduce((a,b)=>a+b,0),mean=w.reduce((s,x,i)=>s+x*v[i],0)/W;let total=0,within=0,between=0;for(let r=0;r<q;r++){let s=0,m=0;for(let i=r;i<w.length;i+=q){s+=w[i];m+=w[i]*v[i]}m/=s;between+=s*(m-mean)**2;for(let i=r;i<w.length;i+=q){total+=w[i]*(v[i]-mean)**2;within+=w[i]*(v[i]-m)**2}}ok(Math.abs(total-within-between)<1e-7*Math.max(1,total));variance++}
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",hermitian_entries:hermitian,reflection_action_cases:actions,fejer_identities:fejer,even_fejer_identities:evenFejer,weighted_variance_partition_cases:variance,note:"Floating-point tolerance 1e-7; finite algebra diagnostics only, not an asymptotic proof or actual arithmetic source experiment."}
}
console.log(JSON.stringify(check(),null,2));
