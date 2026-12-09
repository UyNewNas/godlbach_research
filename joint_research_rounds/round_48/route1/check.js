function check(){
 const ok=x=>{if(!x)throw Error("finite audit failed")};
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 function mu(n){let s=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;s=-s;if(n%p===0)return 0}return n>1?-s:s}
 function prime(n){if(n<2)return false;for(let p=2;p*p<=n;p++)if(n%p===0)return false;return true}
 let divisibility=0,sign=0,convolution=0,primeAutomatic=0,orientation=0;
 for(let b=1;b<=100;b++)for(let d=2;d<=70;d++){
  let g=gcd(b,d),a=d/g;
  for(let k=1;k<=60;k++){
   ok((b*k%d===0)===(k%a===0));divisibility++;
   if(k%a===0){let j=k/a,B=b/g;ok(mu(b*k/d)===mu(B)*mu(j)*(gcd(B,j)===1?1:0));sign++}
   if(prime(d)&&k<d&&b*k%d===0){ok(b%d===0);primeAutomatic++}
  }
 }
 for(let b=1;b<=70;b++)for(let n=1;n<=150;n++){
  let rhs=0;
  for(let d=1;d<=n;d++)if(n%d===0){let h=d,g;while((g=gcd(h,b))>1)h/=g;if(h===1)rhs+=mu(n/d)}
  ok(rhs===mu(n)*(gcd(n,b)===1?1:0));convolution++;
 }
 for(let b=1;b<=100;b++)for(let b2=1;b2<=100;b2++){
  const first=b<=b2,second=b>b2;ok(Number(first)+Number(second)===1);orientation++;
 }
 // X exponents in units 1/1000: short cap, original fraction normalization;
 // long denominator range and both fourth-moment spacing requirements.
 ok(2*175===350);ok(350-1000-650===-2*650);
 ok(675-175===500);ok(675-325-1===349);ok(4*349>1000);ok(4*650>1000);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",exact_divisibility:divisibility,mobius_product:sign,restricted_mobius_convolution:convolution,prime_label_automatic_divisor:primeAutomatic,orientation_partition:orientation,exponent_audit:"PASS",note:"integer identities only; asymptotic analytic estimates not independently verified"};
}
console.log(JSON.stringify(check(),null,2));
