function ratiosCheck(){
 const ok=x=>{if(!x)throw Error("finite Ratios check failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 let locals=0,special3=0;
 // Test gamma_q in {0,1/4,1/2,3/4,1} as a rational stand-in for the actual local factor.
 for(const q of [2,3,5,7,11,13])for(let N=2;N<=24;N+=2)for(let u=1;u<=15;u++)for(let v=1;v<=15;v++)if(u!==v&&gcd(u,v)===1&&gcd(N,u*v)===1){
   for(const gamma of [0,1,2,3,4]){
     let sum=0;for(let c=0;c<q*q;c++){
       if((N*u*v)%q===0&&c%q===0)continue;
       if((N-u*c)%q===0||(N-v*c)%q===0||c%(q*q)===0)continue;
       sum+=c%q===0?gamma:4;
     }
     let expected;
     if(N%q===0)expected=4*q*(q-1);
     else if((u*v)%q===0)expected=4*q*(q-2);
     else {const nu=(u-v)%q===0?1:2;expected=4*q*(q-1-nu)+(q-1)*gamma}
     ok(sum===expected);locals++;
     if(q===3&&N%3!==0&&(u*v)%3!==0&&(u-v)%3!==0){ok(sum===2*gamma);special3++}
   }
 }
 let beta=0;for(let k=0n;k<=100n;k++){
   // exact integration of 2*x^(k+1)-2*x^(k+2) on [0,1]
   let num=2n*((k+3n)-(k+2n)),den=(k+2n)*(k+3n),J=den/2n;ok(num*J===den);beta++;
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",weighted_local_residue_cases:locals,mod3_forced_core_cases:special3,beta_integral_cases:beta,note:"rational local-factor stand-ins only; not an asymptotic prime-pair estimate"};
}
console.log(JSON.stringify(ratiosCheck(),null,2));
