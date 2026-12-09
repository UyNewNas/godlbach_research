function check(){
 const ok=x=>{if(!x)throw Error("check failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0}return n>1?-s:s}
 let det=0,matched=0,nonzero=0,sign=0,boxes=0,moments=0;
 for(const p of [17,29,43])for(const d of [2,3,4,5,7])for(let a=-5;a<=5;a++)if(a)for(let b=1;b<=8;b++)if(gcd(a,b)===1)
 for(let j=1;j<=6;j++)if(b*j<p)for(let D=5;D<=30;D++)if(D%p)for(let v=-5;v<=5;v++)if(v){
  let h1=d*a*j,h2=d*v,D1=d*b*j;
  ok(h1*D-h2*D1===d*j*(a*D-d*b*v));det++;
  ok((h1*D-h2*D1)%p===0? (a*D-d*b*v)%p===0:true);
  if((h1*D-h2*D1)%p===0){matched++;if(h1*D-h2*D1)nonzero++}
 }
 for(let b=1;b<=100;b++)for(let j=1;j<=100;j++){ok(mu(b*j)===mu(b)*mu(j)*(gcd(b,j)===1?1:0));sign++}
 for(const p of [17,29,43,67])for(const M of [3,6,10])for(const V of [3,7,13]){
   let S=Array(p).fill(0),dirs=new Map(),by=Array.from({length:p},()=>[]);
   for(let n=1;n<=M;n++)for(let v=-V;v<=V;v++)if(v&&v%p){let r=1;while((r*n-v)%p)r++;S[r]++;by[r].push([n,v]);let g=gcd(n,v),k=(n/g)+":"+(v/g);dirs.set(k,(dirs.get(k)||0)+1)}
   let col=[...dirs.values()].reduce((a,b)=>a+b*b,0),non=0;
   for(let r=1;r<p;r++){let q=by[r],c=0;for(const [n,v] of q)for(const [m,w] of q)if(n*w!==m*v)c++;non+=c;if(c){ok(q.length*p<=p+16*M*V);boxes++}}
   ok(S.reduce((a,b)=>a+b*b,0)===col+non);moments++;
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",determinant_factorizations:det,matching_cases:matched,nonzero_matching_cases:nonzero,mobius_product_cases:sign,nondegenerate_boxes:boxes,row_second_moment_identities:moments,note:"Finite integer tests; not a proof of asymptotic bounds."}
}
console.log(JSON.stringify(check(),null,2));
