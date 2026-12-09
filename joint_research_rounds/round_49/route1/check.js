function spectralCheck(){
 const ok=x=>{if(!x)throw Error("finite diagnostic failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 let cases=0,solutions=0,primitiveCases=0;
 for(const p of [11,17,23])for(const d1 of [2,3,4,5,7,8,9])for(const d2 of [2,3,4,5,7,8,9])for(let h1=-4;h1<=4;h1++)if(h1)for(let h2=-4;h2<=4;h2++)if(h2){
  const A=d2*h1,B=d1*h2,g=gcd(A,B),max=Math.max(Math.abs(A),Math.abs(B)),M=12;ok(gcd(p,g)===1);
  for(const delta of [1,2,5]){
   let cnt=0;let per=new Map();
   for(let n1=M;n1<=2*M;n1++)for(let n2=M;n2<=2*M;n2++)if(n1%p&&n2%p){
    let v=A*n2-B*n1;if(v&&v%p===0&&Math.abs(v/p)<=delta){
     let t=v/p;ok(t%g===0);cnt++;per.set(t,(per.get(t)||0)+1);
     if(gcd(h1,d1*n1)===1&&gcd(h2,d2*n2)===1)primitiveCases++;
    }
   }
   for(const [t,c] of per){ok((c-1)*max<=M*g)}
   ok(cnt<=2*Math.floor(delta/g)*(1+M*g/max)+1e-9);
   ok(cnt*max<=2*delta*(max+M));
   cases++;solutions+=cnt;
  }
 }
 let harmonic=0;
 for(let R=1;R<=100;R++){let cnt=0,s=0;for(let i=-R;i<=R;i++)if(i)for(let j=-R;j<=R;j++)if(j){cnt++;s+=1/Math.max(Math.abs(i),Math.abs(j))}ok(cnt===4*R*R&&s<=8*R+1e-8);harmonic++}
 const H=13,B=27/2,Lf=13/2,T=7/2,M=10;
 ok(T+Lf===10&&2*T+2*Lf===20&&B+Lf-H===7);
 ok(H+7+20-40===0);ok(4-5===-1);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",linear_count_cases:cases,actual_integer_solutions_counted:solutions,primitive_solution_cases:primitiveCases,harmonic_shell_cases:harmonic,log_exponents:{pointwise:"Delta/log X",counting_L2_squared:"Delta^2 log X",fourth:"Delta^4/log X",chosen_Delta:"log^(1/5) X",saving:"log^(-1/5) X"},note:"integer determinant checks and shell counting (floating tolerance only for auxiliary harmonic diagnostic); not a verification of analytic asymptotics"};
}
console.log(JSON.stringify(spectralCheck(),null,2));
