function ratiosCheck(){
 const ok=x=>{if(!x)throw Error("Ratios finite check")};
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 function sf(n){for(let d=2;d*d<=n;d++)if(n%(d*d)===0)return false;return true}
 let cores=0,nonempty=0,pairTests=0,geometry=0;
 for(const N of [100,180,300,500,1000,2000,5000,10000]){
  const ps=Array.from({length:N},(_,i)=>i+1).filter(prime);
  for(let c=2;c<=Math.min(120,Math.floor(N**(2/3)));c++)if(gcd(c,N)===1&&sf(c)){
   let edges=[];
   for(const r of ps){if(r<=3||r>31||27*c*r*r>19*N)continue;for(const s of ps){if(s<=r)continue;const m=c*r*s;if(27*m>19*N)break;if(27*m<8*N||gcd(m,N)!==1||!sf(m)||!prime(N-m))continue;edges.push({r,s,b:1+(N-m)%7})}}
   cores++;if(edges.length)nonempty++;
   let sums=new Map();for(const e of edges)sums.set(e.r,(sums.get(e.r)||0)+e.b);
   const rs=[...sums.keys()],M=Math.max(0,...rs.map(r=>r*sums.get(r))),P=rs.reduce((a,r)=>a*BigInt(r),1n);
   for(const k of [1,2,3,4]){
    let lhs=0n,rhs=0n,all=0n,far=0n;
    const close=(r,s)=>BigInt(r)<=BigInt(s)**BigInt(k)&&BigInt(s)<=BigInt(r)**BigInt(k);
    for(const r of rs)for(const r2 of rs)if(close(r,r2))rhs+=BigInt(M)**2n*(P/BigInt(r))*(P/BigInt(r2));
    for(const e of edges)for(const f of edges)if(e.r!==f.r&&e.r!==f.s&&e.s!==f.r&&e.s!==f.s){
      const w=BigInt(e.b*f.b);all+=w;
      if(close(e.r,f.r))lhs+=w;else{far+=w;const a=e.r<f.r?e:f,b=e.r<f.r?f:e;
      ok(8*b.s*b.r<=19*a.s*a.r&&8*a.s*a.r<=19*b.s*b.r);geometry++}
    }
    ok(all===far+lhs);ok(lhs*P*P<=rhs);pairTests++;
   }
  }
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",real_reflection_cores:cores,nonempty_cores:nonempty,close_band_tests:pairTests,far_pair_geometry:geometry,weight_note:"integer stand-ins on true prime support; no asymptotic inference"};
}
console.log(JSON.stringify(ratiosCheck(),null,2));
