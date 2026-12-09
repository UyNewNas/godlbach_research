function check(){
 const ok=x=>{if(!x)throw Error("finite audit failure")};function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 const results={};
 for(const [name,a] of [["zero",520],["near",400],["wider",530],["complete",560]]){
  const q=520,e=183,sup=e+a-800,L2=q+e+2*a-1600,fourth=2*sup+L2;
  results[name]={units:800,sup,L2_squared:L2,fourth};
 }
 ok(results.zero.fourth===-51&&results.near.fourth===-531&&results.wider.fourth===-11&&results.complete.fourth===109);
 ok(800+4*(40+183-800)===-1508);
 let partner=0,independent=0,spacing=0,divisors=0,proj=0;
 for(const p of [11,17,29,43])for(let r=1;r<p;r++){
   let pts=[];for(let D=10;D<=35;D++)if(D%p)for(let h=-20;h<=20;h++)if(h%p&&(h-r*D)%p===0)pts.push([D,h]);
   if(pts.some(([D,h])=>pts.some(([E,k])=>h*E-k*D!==0))){
     const prim=pts.reduce((m,[D,h])=>Math.min(m,Math.max(Math.abs(D)*20,Math.abs(h)*35)),Infinity);
     ok(2*prim>=p);independent++;
   }
   for(const [D,h] of pts)for(const delta of [1,2,5,9,15]){
     const g=gcd(D,h);let c=0;
     for(const [E,k] of pts){let det=h*E-k*D;if(det!==0&&Math.abs(det)<=p*delta){ok(det%p===0&&(det/p)%g===0);c++}}
     // D>=10 and E in [10,35]: per determinant at most 1+2.5*g.
     ok(c<=7*delta);partner++;
   }
 }
 let fractions=[];for(let p=3;p<=43;p++)if(prime(p))for(let r=1;r<p;r++)fractions.push([r,p]);
 for(let i=0;i<fractions.length;i++)for(let j=0;j<i;j++){let [r,p]=fractions[i],[s,q]=fractions[j],d=Math.abs(r*q-s*p);ok(Math.min(d,p*q-d)>=1);spacing++}
 for(let N=100;N<=5000;N++){let cnt=0;for(let p=Math.floor(Math.sqrt(N))+1;p<=N;p++)if(N%p===0&&prime(p))cnt++;ok(cnt<=1);divisors++}
 for(let code=0;code<81;code++){
  const F=Array.from({length:4},(_,i)=>BigInt([1,2,4][Math.floor(code/3**i)%3])),P=F.reduce((a,b)=>a*b,1n),Z=F.reduce((a,b)=>a+P/b,0n);
  for(let mask=0;mask<16;mask++){const C=F.map((x,i)=>mask>>i&1?x:0n),s=C.reduce((a,x,i)=>a+x*P/F[i],0n);
   ok(s<=BigInt(C.filter(x=>x>0n).length)*P);ok(C.map(x=>x*Z-s).reduce((a,x,i)=>a+x*P/F[i],0n)===0n);proj++}
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",exponents:results,projected_sparse_rank_one_fourth_units_800:-1508,nondegenerate_row_boxes:independent,actual_integer_determinant_partner_cases:partner,distinct_reduced_fraction_spacing_cases:spacing,large_prime_divisor_cases:divisors,projection_cases:proj};
}
console.log(JSON.stringify(check(),null,2));
