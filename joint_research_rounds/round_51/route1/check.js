function spectralCheck(){
 const ok=x=>{if(!x)throw Error("finite spectral check failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 function inv(a,p){a=(a%p+p)%p;for(let j=1;j<p;j++)if(a*j%p===1)return j;throw Error("inverse")}
 let ratios=0,matching=0,nonzero=0,bothPrimitive=0,permutations=0,rowCounts=0,harmonic=0;
 for(const p of [11,17,29,43])for(let h1=-13;h1<=13;h1++)if(h1&&h1%p)for(let h2=-13;h2<=13;h2++)if(h2&&h2%p){
   const h=Math.sign(h1)*gcd(h1,h2),u=h1/h,v=h2/h;ok(u>0&&gcd(u,v)===1&&h*u===h1&&h*v===h2);ratios++;
   for(let D1=12;D1<=35;D1++)if(D1%p)for(let D2=12;D2<=35;D2++)if(D2%p){
     let d=h1*D2-h2*D1,j=u*D2-v*D1;
     ok(d===h*j&&(d%p===0)===(j%p===0));matching++;
     if(d&&d%p===0){ok(d/p===h*(j/p));nonzero++;if(gcd(h1,D1)===1&&gcd(h2,D2)===1)bothPrimitive++}
   }
 }
 for(const p of [11,17,29,43])for(let u=1;u<p;u++)for(let N=1;N<p;N++){
   const set=new Set();for(let D=1;D<p;D++)set.add(N*u*inv(D,p)%p);ok(set.size===p-1&&!set.has(0));permutations++;
 }
 for(const p of [11,17,29,43])for(let r=1;r<p;r++)for(let h=-10;h<=10;h++)if(h&&h%p){
   let count=0;for(let D=17;D<=150;D++)if((h-r*D)%p===0)count++;ok(count<=1+Math.floor((150-17)/p));rowCounts++;
 }
 for(let U=1;U<=100;U++){let d=0,h=0;for(let u=1;u<=U;u++)for(let v=-U;v<=U;v++)if(v&&gcd(u,v)===1){d++;h+=1/Math.max(u,Math.abs(v))}ok(d<=2*U*U&&h<=4*U+1e-7);harmonic++}
 const H=650,B=675,Lf=325,U=90,point=2*B-H-1000+2*U,total=2*B-H+Lf+U,row=2*(B-H)+Lf+U,l2=H+total+row-2000,fourth=2*point+l2;
 ok(point===-120&&total===1115&&row===465&&l2===230&&fourth===-10);
 ok(650+3*183/800*1000+4*465-4000===-803.75);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",frequency_ratio_decompositions:ratios,matching_equivalences:matching,nonzero_matching_cases:nonzero,double_primitive_nonzero_cases:bothPrimitive,residue_permutations:permutations,row_progression_cases:rowCounts,harmonic_direction_cases:harmonic,exponents_units_1000:{U,point,total,row,l2,fourth},note:"finite integer structure and harmonic direction counting (floating tolerance only in auxiliary harmonic count); no independent analytic verification"};
}
console.log(JSON.stringify(spectralCheck(),null,2));
