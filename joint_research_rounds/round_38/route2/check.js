function checkRatios(){
  function ok(x){if(!x)throw Error("diagnostic failure")}
  function prime(n){if(n<2)return false;for(let k=2;k*k<=n;k++)if(n%k===0)return false;return true}
  function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
  function squarefree(n){for(let q=2;q*q<=n;q++)if(n%(q*q)===0)return false;return true}
  let local=0,cores=0,rects=0,nonempty=0,dist=0;
  for(const N of [100,180,300,500,1000,2000,5000,10000]){
    const ps=Array.from({length:N},(_,i)=>i+1).filter(prime);
    for(let c=2;c<=Math.min(100,Math.floor(N**(2/3)));c++)if(squarefree(c)&&gcd(c,N)===1){
      let edges=[];cores++;
      for(const r of ps){if(r<=3||c*r*r>19*N/27)continue;for(const s of ps){if(s<=r)continue;let m=c*r*s;if(27*m>19*N)break;if(27*m<8*N||!squarefree(m)||gcd(m,N)!==1||!prime(N-m))continue;edges.push([r,s,1+(N-m)%7])}}
      if(edges.length)nonempty++;
      let B=edges.reduce((a,e)=>a+e[2],0);
      for(const cutoff of [5,7,11,17,31]){
        const short=edges.filter(e=>e[0]<=cutoff),Bs=short.reduce((a,e)=>a+e[2],0);
        const four=E=>E.reduce((a,e)=>a+E.reduce((b,f)=>b+((e[0]!==f[0]&&e[0]!==f[1]&&e[1]!==f[0]&&e[1]!==f[1])?e[2]*f[2]:0),0),0);
        let diff=four(edges)-four(short);ok(diff>=0&&diff<=B*B-Bs*Bs&&B*B-Bs*Bs<=2*B*(B-Bs));
        for(const t of [1,5,20,100]){let v=Math.max(0,t-B),w=Math.max(0,t-Bs);ok(w*w>=v*v&&w*w-v*v<=2*t*(B-Bs));dist++}
        rects++;
      }
      for(const r of [5,7,11,13])if(gcd(c*r,N)===1)for(const q of [2,3,5,7,11,13,17]){
        let roots=0;for(let s=0;s<q;s++)if(((s*(N-c*r*s))%q+q)%q===0)roots++;
        ok(roots===((c*r*N)%q===0?1:2));local++;
      }
    }
  }
  return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",real_reflection_core_cases:cores,nonempty_core_cases:nonempty,cutoff_cases:rects,positive_part_cases:dist,local_root_cases:local,weights:"finite positive integer stand-ins; not asymptotic f_delta"};
}
console.log(JSON.stringify(checkRatios(),null,2));
