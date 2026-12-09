function check(){
 const ok=x=>{if(!x)throw Error("finite check failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 function inv(a,m){a=(a%m+m)%m;for(let i=1;i<m;i++)if(a*i%m===1)return i;throw Error("inverse")}
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 let reciprocity=0,reduction=0,exception=0,primitive=0;
 for(const p of [11,17,29,43])for(let b=2;b<=80;b++)if(gcd(p,b)===1)for(let a=-9;a<=9;a++)if(a&&gcd(a,b)===1){
  const bp=inv(b,p),pb=inv(p,b);
  for(const N of [2,6,18,90,240,420]){
   ok((N*a*(b*bp+p*pb-1))%(p*b)===0);reciprocity++;
   const g=gcd(N,b),q=b/g;
   if(q>1){ok(gcd(N/g*a,q)===1);ok((pb-inv(p,q))%q===0);reduction++}
  }
 }
 for(let N=2;N<=1000;N+=2)for(const B of [25,60,100])for(const G of [2,5,9]){
  let bad=0,bound=0;for(let b=1;b<=B;b++)if(gcd(b,N)>G)bad++;
  for(let d=G+1;d<=N;d++)if(N%d===0)bound+=Math.floor(B/d);
  ok(bad<=bound);exception++;
 }
 for(const p of [11,17,29,43])for(let r=1;r<p;r++)for(const [A,B] of [[4,8],[9,13],[15,25]]){
  let n=0;for(let b=1;b<=B;b++)for(let a=-A;a<=A;a++)if(a&&gcd(a,b)===1&&(a-r*b)%p===0)n++;
  ok((n-1)*p<=4*A*B);primitive++;
 }
 // integer exponent accounting in units 1/1600
 const H=1040,B=1080,L=520,K=288,eta=10,qmin=B-K-eta;
 ok(qmin===782&&qmin*4>H*3&&B*3<H*4);
 ok(H/16>eta&&H/3-B/4>eta);
 const cap=Math.max(2*K,B+L-H),L2=H+B+L+cap-3200;
 ok(cap===576&&L2===16&&L2-2*eta===-4);
 ok(4*H+0===4160);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",reciprocity_cases:reciprocity,reduced_modulus_cases:reduction,exceptional_divisor_count_cases:exception,primitive_row_boxes:primitive,exponents:{K:"9/50",gcd_cutoff:"1/160",minimum_reduced_modulus:"391/800",pointwise:"-1/160",counting_L2_squared:"1/100",counting_fourth:"-1/400"},note:"finite exact integer identities and exponent checks; not a verification of the analytic theorem or of historical full SOURCE"};
}
console.log(JSON.stringify(check(),null,2));
