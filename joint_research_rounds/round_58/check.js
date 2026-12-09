function check(){
 const ok=x=>{if(!x)throw Error("diagnostic failed")};
 let collisions=0,patterns=0,energy=0,stretch=0;
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return Math.abs(a)};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 for(const ps of [[3,5,7],[5,7,11],[3,7,13]]){
  let f=ps.flatMap(p=>Array.from({length:p-1},(_,i)=>[i+1,p]));let L=ps.reduce(lcm,1);
  let pairs=new Map();
  for(const [a,p] of f)for(const [b,q] of f){let k=(a*(L/p)+b*(L/q))%L;if(!pairs.has(k))pairs.set(k,[]);pairs.get(k).push([a,p,b,q])}
  for(const v of pairs.values())for(const [a,p,b,q] of v)for(const [c,r,d,s] of v){
   let counts={};for(const z of [p,q,r,s])counts[z]=(counts[z]||0)+1;
   ok(Object.values(counts).every(n=>n>=2));collisions++;
   if(Object.keys(counts).length===2){ok(Object.values(counts).every(n=>n===2));for(const z of Object.keys(counts).map(Number)){let t=(p===z?a:0)+(q===z?b:0)-(r===z?c:0)-(s===z?d:0);ok(t%z===0)}patterns++}
  }
 }
 for(const p of [3,5,7,11,13,17])for(let seed=1;seed<=20;seed++){
  let c=Array.from({length:p},(_,r)=>r?(r*r+seed*r)%11-5:0),s=0,cap=0,E=c.reduce((a,b)=>a+b*b,0);
  for(let t=0;t<p;t++){let re=0,im=0;for(let r=1;r<p;r++){let th=2*Math.PI*((t*r)%p)/p;re+=c[r]*Math.cos(th);im+=c[r]*Math.sin(th)}let z=re*re+im*im;s+=z*z;cap=Math.max(cap,z)}
  let exact=0;for(let a=1;a<p;a++)for(let b=1;b<p;b++)for(let r=1;r<p;r++){let d=(a+b-r+p)%p;if(d)exact+=c[a]*c[b]*c[r]*c[d]}
  ok(Math.abs(s/p-exact)<=1e-7*Math.max(1,Math.abs(exact)));ok(exact<=cap*E+1e-7*Math.max(1,cap*E));energy++;
 }
 for(let N=30;N<=90;N+=2)for(let A=1;A<=7;A++)for(let b=1;b<=13;b++)for(let r=2;r<=11;r++)for(let s=r+1;s<=13;s++){
   let P=N-A*b*r,Q=N-A*b*s;ok(P-Q===A*b*(s-r));ok(s*(N-P)===r*(N-Q));stretch++;
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",exact_frequency_collision_cases:collisions,two_prime_collision_cases:patterns,same_modulus_energy_cases:energy,reflection_stretch_cases:stretch,note:"Exact integer congruences and floating point Fourier identities at relative tolerance 1e-7; not asymptotic proof or reflected-prime correlation."};
}
console.log(JSON.stringify(check(),null,2));
