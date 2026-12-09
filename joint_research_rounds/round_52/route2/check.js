function ratiosCheck(){
 const ok=x=>{if(!x)throw Error("finite determinant check failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 let cases=0,actual=0,large=0;
 for(const N of [60,120,240,480])for(let a=2;a<=13;a++)for(let b=2;b<=13;b++)if(a!==b&&gcd(a,b)===1)
 for(let m=1;m<=12;m++)for(let n=1;n<=12;n++)for(let r=1;r<=12;r++)for(let s=1;s<=12;s++){
   if(m*n>=N||r*s>=N)continue;
   const t=b*m*n-a*r*s;
   const lhs=b*(N-m*n)===a*(N-r*s);
   ok(lhs===(t===N*(b-a)));
   if(lhs){ok((N-m*n)%a===0&&(N-r*s)%b===0);ok(Math.abs(t)>=N);actual++;if(Math.abs(t)>3*Math.max(a,b))large++}
   cases++;
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",moving_shift_determinant_cases:cases,actual_cofactor_equalities:actual,outside_small_determinant_cutoff_cases:large,note:"integer identity diagnostics only; original tilted mass estimate is analytic and uses inherited TV"};
}
console.log(JSON.stringify(ratiosCheck(),null,2));
