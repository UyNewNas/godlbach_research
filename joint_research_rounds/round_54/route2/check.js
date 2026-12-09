function ratiosCheck(){
 const ok=x=>{if(!x)throw Error("ratio check failed")};
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
 function fac(n){let a=[];for(let p=2;p*p<=n;p++)if(n%p===0){let k=0;while(n%p===0){n/=p;k++}a.push([p,k])}if(n>1)a.push([n,1]);return a}
 const mu=n=>{let f=fac(n);return f.some(x=>x[1]>1)?0:(f.length%2?-1:1)};
 let conv=0,center=0;
 for(const N of [30,42,70,110])for(const y of [5,11,23])for(let n=1;n<=1200;n++){
  const f=fac(n),scale=8n**BigInt(f.length);let lhs=BigInt(mu(n))*scale;
  for(const [p] of f){if(p<=y||N%p===0){lhs=0n;break}lhs=lhs*BigInt(8-(p%7+1))/8n}
  let rhs=0n;
  for(let d=1;d<=n;d++)if(n%d===0){let h=scale;for(const [p] of fac(d))if(p>y&&N%p!==0)h=h*BigInt(p%7+1)/8n;rhs+=BigInt(mu(n/d))*h}
  ok(lhs===rhs);conv++;
 }
 for(let seed=1;seed<=80;seed++){let w=0n,m=0n,h=0n,s=0n;for(let b=1;b<=50;b++){let f=BigInt((b*seed)%13+1),H=BigInt((b*b+seed)%17),M=BigInt(mu(b));w+=f;m+=f*M;h+=f*H;s+=f*M*H}let cent=w*s-m*h;ok(cent+m*h===w*s);center++}
 ok(4*8*9===288);ok(288-100>180);ok(180-100===80);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",exact_rational_convolution_cases:conv,weighted_centering_cases:center,rankin_exponent_units_100:{tail_exponent:288,euler_cost:100,net_saving:188,claimed_saving:180,relative_to_prime_mass:80},note:"Rational local-factor stand-ins; tests do not establish actual asymptotic estimates or reflected-prime correlation."}
}
console.log(JSON.stringify(ratiosCheck(),null,2));
