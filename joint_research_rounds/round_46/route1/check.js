function check(){
 const ok=x=>{if(!x)throw Error("finite diagnostic failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 let quotient=0,partners=0,disjoint=0,factorization=0;
 for(const p of [11,17,29,43])for(let a=-7;a<=7;a++)if(a&&a%p)for(let b=2;b<=25;b++)if(b%p&&gcd(a,b)===1){
  let ds=[];
  for(let D=10;D<=50;D++)if(D%p)for(let h=-30;h<=30;h++)if(h%p&&(a*D-b*h)%p===0){let t=(a*D-b*h)/p;if(t&&Math.abs(t)<=3){ds.push([D,h,t]);ok(t%gcd(D,h)===0);if(gcd(D,h)>3)throw Error("content");disjoint++}}
  for(let t=-3;t<=3;t++)if(t){let v=ds.filter(x=>x[2]===t);ok(v.length<=1+Math.floor(40/b));for(let i=1;i<v.length;i++)ok((v[i][0]-v[0][0])%b===0);partners++}
  let ks=[2,3,4,5,6,7].filter(k=>k%p);
  let direct=0,split=0;
  for(const k of ks)for(const [D,h,t] of ds){let det=(k*a*D-k*b*h);ok(det===p*k*t);quotient++;direct+=(k%2?-k:k)*(D-h)}
  for(const k of ks)split+=(k%2?-k:k)*ds.reduce((s,[D,h])=>s+D-h,0);
  ok(direct===split);factorization++;
 }
 ok(180-175===5);ok(675-325-1===349);ok(4*349>1000);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",reduced_determinant_cases:quotient,partner_progression_cases:partners,opposite_content_cases:disjoint,finite_factorization_cases:factorization,note:"integer signed stand-ins; no independent analytic verification"};
}
console.log(JSON.stringify(check(),null,2));
