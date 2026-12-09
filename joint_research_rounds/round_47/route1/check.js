function check(){
 const ok=x=>{if(!x)throw Error("diagnostic failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 let primitive=0,progressions=0,products=0,tail=0;
 for(const p of [11,17,29,43])for(let b=1;b<=22;b++)if(b%p)for(let a=-6;a<=6;a++)if(a&&a%p&&gcd(a,b)===1){
  for(let s=-4;s<=4;s++)if(s){
   let list=[];
   for(let d=1;d<=45;d++)if(d%p&&(a*d-p*s)%b===0){let h=(a*d-p*s)/b;if(h&&h%p&&gcd(h,d)===1)list.push([h,d]);}
   ok(list.length<=1+Math.floor(44/b));progressions++;
   for(const [h,d] of list){ok(a*d-h*b===p*s);primitive++;
    for(let k=1;k<=8;k++)for(let l=1;l<=8;l++)if(k%p&&l%p){ok(k*a*l*d-k*b*l*h===p*k*l*s);ok(gcd(k*a,k*b)===k&&gcd(l*h,l*d)===l);products++}
   }
  }
 }
 // Exact exponent arithmetic, in units 1/800.
 const q=520,row=280,X=800;
 let budget={};
 for(const [name,total,beta,expected] of [["prime_power",730,50,-10],["repeated_prime",660,100,-20]]){
  const point=total+beta-X,l2=q+row+total+2*beta-2*X,fourth=2*point+l2;
  ok(fourth===expected);budget[name]={point,l2,fourth,denominator:800};
 }
 ok(2*144>280+1); // double long cutoff .18 vs .35+ small tail
 for(let d=2;d<=120;d++)for(let n=1;n<=100;n++)if(n%d===0){ok(d*n%d**2===0);tail++}
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",primitive_determinants:primitive,progression_counts:progressions,double_content_products:products,repeated_divisibility:tail,exponents:budget,note:"finite integer checks only; not analytic proof verification"};
}
console.log(JSON.stringify(check(),null,2));
