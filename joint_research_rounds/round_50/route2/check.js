function ratiosCheck(){
 const ok=x=>{if(!x)throw Error("gcd reindex diagnostic failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 function fac(n){let a=[];for(let d=2;d*d<=n;d++)if(n%d===0){n/=d;if(n%d===0)return null;a.push(d)}if(n>1)a.push(n);return a}
 let endpoints=0,edges=0,pairs=0,switched=0;let total1=0n,total2=0n;
 for(const N of [300,600,1000,2000,4000,8000,12000]){
   const coreMax=Math.floor(N**(2/3)),by=new Map(),ends=[];
   for(let m=Math.ceil(8*N/27);27*m<=19*N;m++)if(gcd(m,N)===1&&prime(N-m)){
     const f=fac(m);if(!f)continue;const w=BigInt(1+(m%11));ends.push({m,f,w});endpoints++;
     for(let i=0;i<f.length;i++)for(let j=i+1;j<f.length;j++)if(f[i]>3){
       let c=m/(f[i]*f[j]);if(c<=1||c>coreMax)continue;
       if(!by.has(c))by.set(c,[]);by.get(c).push({m,r:f[i],s:f[j],w});edges++;
     }
   }
   for(const [c,es] of by)for(const a of es)for(const b of es){
     if(a.r===b.r||a.r===b.s||a.s===b.r||a.s===b.s||a.r===b.r*2||b.r===a.r*2)continue;
     // finite separation surrogate r'/r > 2, not original asymptotic loglog cutoff
     if(Math.max(a.r,b.r)<=2*Math.min(a.r,b.r))continue;
     ok(gcd(a.m,b.m)===c);let u=a.m/c,v=b.m/c,h=v-u;ok(h!==0&&gcd(u,h)===1);ok((N-a.m)-(N-b.m)===c*h);
     total1+=BigInt(c)*a.w*b.w;pairs++;
   }
   for(const a of ends)for(const b of ends){
     const c=gcd(a.m,b.m);if(c<=1||c>coreMax)continue;
     const u=a.m/c,v=b.m/c,fa=fac(u),fb=fac(v);
     if(!fa||!fb||fa.length!==2||fb.length!==2||fa[0]<=3||fb[0]<=3)continue;
     if(Math.max(fa[0],fb[0])<=2*Math.min(fa[0],fb[0]))continue;
     ok(gcd(u,v)===1&&gcd(u,v-u)===1);ok((N-a.m)-(N-b.m)===c*(v-u));
     total2+=BigInt(c)*a.w*b.w;switched++;
   }
 }
 ok(pairs===switched&&total1===total2);return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",actual_reflection_endpoints:endpoints,actual_core_edges:edges,original_ordered_four_distinct_pairs:pairs,gcd_reindexed_pairs:switched,integer_weight_total:total1.toString(),note:"finite y=3, core cap rounded, short-role separation r'/r>2 and integer surrogate weights; only exact reindex and difference checks, not asymptotic ABS"};
}
console.log(JSON.stringify(ratiosCheck(),null,2));
