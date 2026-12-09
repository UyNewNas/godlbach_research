function spectralCheck(){
 const ok=x=>{if(!x)throw Error("spectral diagnostic failed")};
 const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
 const pow=(a,n,p)=>{let r=1;while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r};
 let jacobi=0,gauss=0,conv=0,deg=0;
 for(const p of [5,7,11,13,17,19,23]){
  let q=1+p*(p-1);while(!prime(q))q+=p*(p-1);
  const mod=x=>(x%q+q)%q,inv=x=>pow(mod(x),q-2,q);
  let g=2;while(new Set(Array.from({length:p-1},(_,i)=>pow(g,i,p))).size!==p-1)g++;
  let root=2;while(pow(root,p-1,q)!==1||new Set(Array.from({length:p-1},(_,i)=>pow(root,i,q))).size!==p-1)root++;
  let e=2;while(pow(e,p,q)!==1)e++;
  const log=Array(p).fill(0);for(let i=0;i<p-1;i++)log[pow(g,i,p)]=i;
  const ch=(j,x)=>{x=(x%p+p)%p;return x?pow(root,j*log[x]%(p-1),q):0};
  let J=Array.from({length:p-1},()=>Array(p-1).fill(0)),G=[];
  for(let i=0;i<p-1;i++){let t=0;for(let x=1;x<p;x++)t=mod(t+ch(i,x)*pow(e,x,q));G.push(t)}
  for(let i=0;i<p-1;i++)for(let j=0;j<p-1;j++){let v=0;for(let x=0;x<p;x++)v=mod(v+ch(i,x)*ch(j,1-x));J[i][j]=v;
   if(i===0&&j===0)ok(v===p-2);else if(i===0||j===0)ok(v===q-1);else if((i+j)%(p-1)===0)ok(v===mod(-ch(i,-1)));else{ok(mod(v*G[(i+j)%(p-1)])===mod(G[i]*G[j]));gauss++}jacobi++;
  }
  for(let seed=1;seed<=12;seed++){
   const A=Array.from({length:p},(_,s)=>s?mod((s*s+seed*7*s)%17-8):0),B=Array.from({length:p},(_,s)=>s?mod((s*seed+s*s*s)%19-9):0);
   const at=[],bt=[];for(let i=0;i<p-1;i++){let a=0,b=0;for(let s=1;s<p;s++){a=mod(a+A[s]*ch((p-1-i)%(p-1),s));b=mod(b+B[s]*ch((p-1-i)%(p-1),s))}at.push(a);bt.push(b)}
   let S0=0;for(let s=1;s<p;s++)S0=mod(S0+A[s]*B[p-s]);
   let diag=0;for(let i=1;i<p-1;i++)diag=mod(diag+mod(at[i]*bt[p-1-i])*J[i][p-1-i]);
   ok(diag===mod(-mod((p-1)*S0)+at[0]*bt[0]));
   const invm=inv(p-1),invm2=mod(invm*invm),cent=mod(mod(at[0]*bt[0])*inv(p));
   for(let N=1;N<p;N++){
    let direct=0,full=0,exception=0,gen=0;
    for(let s=0;s<p;s++)direct=mod(direct+A[s]*B[(N-s+p)%p]);
    for(let i=0;i<p-1;i++)for(let j=0;j<p-1;j++){const t=mod(mod(mod(at[i]*bt[j])*J[i][j])*ch((i+j)%(p-1),N));full=mod(full+t);if(i===0||j===0||(i+j)%(p-1)===0)exception=mod(exception+t);else gen=mod(gen+t)}
    ok(direct===mod(full*invm2));conv++;
    const ex=mod(mod(exception*invm2)-cent);
    const formula=mod(-mod(mod(at[0]*B[N]+bt[0]*A[N]+S0)*invm)+mod(mod(3*mod(at[0]*bt[0]))*invm2)-mod(mod(mod(at[0]*bt[0])*inv(p))*invm2));
    ok(ex===formula&&mod(direct-cent)===mod(ex+mod(gen*invm2)));deg++;
   }
  }
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",jacobi_pairs:jacobi,gauss_product_cases:gauss,full_convolution_cases:conv,degenerate_sector_cases:deg,note:"Exact finite-field character algebra in auxiliary prime fields, not estimates for complex character sums or asymptotic verification."}
}
console.log(JSON.stringify(spectralCheck(),null,2));
