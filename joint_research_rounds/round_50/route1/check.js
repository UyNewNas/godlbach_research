function spectralCheck(){
 const ok=x=>{if(!x)throw Error("finite diagnostic failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 let linear=0,solutions=0,nonzeroPrimitive=0,rows=0,boxChecks=0;
 for(const p of [41,53,67])for(const d1 of [5,7,8,9,11,13])for(const d2 of [5,7,8,9,11,13])for(let h1=-3;h1<=3;h1++)if(h1)for(let h2=-7;h2<=7;h2++)if(h2){
   const A=d2*h1,B=d1*h2,g=gcd(A,B),U=Math.max(Math.abs(A),Math.abs(B)),nlo=19,nhi=37,M=nhi-nlo;
   const Delta=Math.floor((Math.abs(A)+Math.abs(B))*nhi/p);ok(gcd(g,p)===1);
   let ct=0;const by=new Map();
   for(let n1=nlo;n1<=nhi;n1++)for(let n2=nlo;n2<=nhi;n2++){
     const D1=d1*n1,D2=d2*n2,z=h1*D2-h2*D1;if(z===0||z%p||D1%p===0||D2%p===0)continue;
     const delta=z/p;ok(delta%g===0&&Math.abs(delta)<=Delta);
     by.set(delta,(by.get(delta)||0)+1);ct++;
     if(gcd(h1,D1)===1&&gcd(h2,D2)===1)nonzeroPrimitive++;
   }
   for(const n of by.values())ok((n-1)*U<=M*g);
   ok(ct<=2*Math.floor(Delta/g)*(1+Math.floor(M*g/U)));
   linear++;solutions+=ct;
 }
 for(const p of [41,53,67])for(let r=1;r<p;r++)for(const R of [1,2,5,9,17]){
   let n=0;for(let h=-R;h<=R;h++)if(h)for(let D=95;D<=481;D++)if((h-r*D)%p===0)n++;
   ok(n<=2*R*(1+Math.floor((481-95)/p)));rows++;
 }
 for(let x=0;x<=325;x+=5)for(let y=0;y<=325;y+=5){
   // units 1/1000, original H=.65, B=.675, T=.175, M=.5
   const total=700+x+y,row=50+x+y,inf=total-1000,l2=650+total+row-2000,fourth=2*inf+l2;
   ok(fourth===-1200+4*(x+y));if(x+y<=300)ok(fourth<=0);boxChecks++;
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",linear_label_cases:linear,nonzero_matching_integer_solutions:solutions,double_primitive_solution_cases:nonzeroPrimitive,row_progression_cases:rows,exponent_grid_cases:boxChecks,budget:{pointwise:"X^(-3/10) R1 R2 / log X",counting_L2_squared:"X^(-3/5) (R1 R2)^2 log X",counting_fourth:"X^(-6/5) (R1 R2)^4 / log X"},note:"exact integer counting diagnostics, no independent verification of analytic inherited estimates"};
}
console.log(JSON.stringify(spectralCheck(),null,2));
