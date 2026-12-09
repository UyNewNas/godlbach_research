function spectralCheck(){
 const ok=x=>{if(!x)throw Error("finite spectral check failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 function prime(n){if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true}
 let reduced=0,nonzero=0,shortPrime=0,geo=0,independent=0,primitive=0;
 for(const p of [17,29,43])for(const d1 of [2,3,4,5,7,8,9,11])for(const d2 of [2,3,4,5,7,8,9,11])
 for(let n1=4;n1<=12;n1++)for(let n2=4;n2<=12;n2++)for(let v1=-4;v1<=4;v1++)if(v1)for(let v2=-4;v2<=4;v2++)if(v2){
   const h1=d1*v1,h2=d2*v2,D1=d1*n1,D2=d2*n2,det=h1*D2-h2*D1,t=v1*n2-v2*n1;
   ok(det===d1*d2*t&&(det%p===0)===(t%p===0));reduced++;
   if(det&&det%p===0){ok(det/p===d1*d2*(t/p));nonzero++}
 }
 for(let b=1;b<=90;b++)for(let d=2;d<=47;d++)if(prime(d))for(let k=1;k<=40;k++)if(b*k%d===0){
  const g=gcd(b,d);
  if(g===1){ok(k%d===0&&((3*k)%d===0));shortPrime++}
  else ok(g===d);
 }
 for(const p of [11,17,29,43])for(let r=1;r<p;r++)for(const M of [3,7,13,27])for(const V of [2,4,9,15]){
  const pts=[];for(let n=-M;n<=M;n++)for(let v=-V;v<=V;v++)if((n||v)&&(v-r*n)%p===0)pts.push([n,v]);
  geo++;let has=false;
  if(pts.length)for(const [n,v] of pts)if(pts[0][0]*v-pts[0][1]*n!==0){has=true;break}
  if(has){ok((pts.length+1)*p<=p+16*M*V);independent++}
  const prim=pts.filter(([n,v])=>gcd(n,v)===1).length;ok(prim*p<=2*p+8*M*V);primitive++;
 }
 // exact exponents in 80ths: T=14/80, M=40/80, Lf=26/80, H=52/80, B=54/80.
 ok(40+26-14===52);ok(54+26-2*14===52);
 ok(2*14+52===80);ok(52+52+4*14-160===0);
 ok(2*14-80-52===-104);ok(2*14-3*14/2===7);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",reduced_matching_cases:reduced,nonzero_matching_cases:nonzero,prime_divisibility_cases:shortPrime,lattice_boxes:geo,independent_lattice_boxes:independent,primitive_lattice_boxes:primitive,exponents:"PASS",note:"finite integer identities and geometry checks, not independent analytic verification"};
}
console.log(JSON.stringify(spectralCheck(),null,2));
