function check(){
 const ok=x=>{if(!x)throw Error("finite diagnostic failed")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 function lcm(a,b){return a/gcd(a,b)*b}
 let kernels=0,energyCases=0,groupCases=0;
 for(let b1=1;b1<=7;b1++)for(let b2=1;b2<=7;b2++)for(let b3=1;b3<=7;b3++)for(let b4=1;b4<=7;b4++){
  let l=lcm(lcm(b1,b2),lcm(b3,b4)),c=0;
  for(let a=0;a<b1;a++)for(let b=0;b<b2;b++)for(let d=0;d<b3;d++)for(let e=0;e<b4;e++)if((a*l/b1+b*l/b2-d*l/b3-e*l/b4)%l===0)c++;
  ok(c===b1*b2*b3*b4/l);kernels++;
 }
 for(let U=2;U<=20;U++){
  const pts=[];for(let b=U;b<=2*U;b++)for(let j=1;j<b;j++)if(gcd(j,b)===1)pts.push([j,b]);
  const sums=new Map();for(const [j,b] of pts)for(const [k,d] of pts){let n=(j*d+k*b)%(b*d),q=b*d,g=gcd(n,q),key=(n/g)+"/"+(q/g);sums.set(key,(sums.get(key)||0)+1)}
  let energy=[...sums.values()].reduce((s,t)=>s+t*t,0),bound=0;
  for(let b=U;b<=2*U;b++)for(let d=U;d<=2*U;d++)for(let e=U;e<=2*U;e++)for(let f=U;f<=2*U;f++)bound+=b*d*e*f/lcm(lcm(b,d),lcm(e,f));
  ok(energy<=bound);energyCases++;
 }
 // Each primitive a and target j determines exactly one residue of p mod b.
 for(let b=2;b<=75;b++)for(let a=-8;a<=8;a++)if(a&&gcd(a,b)===1)for(let j=1;j<b;j++)if(gcd(j,b)===1){
  let n=0;for(let p=1;p<=b;p++)if((j*p+a)%b===0){ok(gcd(p,b)===1);n++}ok(n===1);groupCases++;
 }
 function choose(n,k){let s=1n;for(let i=1;i<=k;i++)s=s*BigInt(n-i+1)/BigInt(i);return s}
 for(let e=0;e<=120;e++)ok(BigInt(e+1)**4n<=choose(e+15,15));
 // units 1/1000: cutoff=.180, T=.175, frequency tail=.001, b min=.349.
 ok(180-175===5);ok(675-325-1===349);ok(4*349>1000);ok(675+325===1000);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",lcm_kernel_cases:kernels,farey_energy_cases:energyCases,primitive_residue_cases:groupCases,divisor_power_cases:121,minimum_long_mobius_length_exponent:"1/200",minimum_denominator_exponent:"349/1000",long_fourth:"arbitrary logarithmic saving",note:"finite combinatorial diagnostics; not an independent verification of analytic inherited inputs"};
}
console.log(JSON.stringify(check(),null,2));
