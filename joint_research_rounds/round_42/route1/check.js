function spectralCheck(){
 const ok=x=>{if(!x)throw Error("spectral diagnostic failed")};
 // Rational nonnegative bump stand-in; this is not the historical smooth bump.
 let norm=0,coherent=0,proj=0;
 for(const H of [24,60,120,240,480]){
  let w=Array.from({length:H+1},(_,m)=>2*m>H&&m<H?(2*m-H)*(H-m):0);
  const z=w.reduce((a,b)=>a+b,0);ok(z>0);ok(Math.max(...w)*H<=4*z);norm++;
 }
 // Exact complex-free check at the focused point uses a rational sign and
 // the formula for the rank-one term after Fourier synthesis at N=0 mod p.
 for(const p of [3,5,7,11,17,29,43]){
  for(let k=1;k<p;k++){
   let F=Array.from({length:p-1},(_,i)=>BigInt(1+(i+k)%4));
   let P=F.reduce((a,b)=>a*b,1n),Z=F.reduce((a,b)=>a+P/b,0n);
   let C=F.map((_,i)=>i<k?1n:0n),ell=C.reduce((a,c,i)=>a+c*P/F[i],0n);
   let an=C.map(c=>c*Z-ell);
   ok(an.reduce((a,c,i)=>a+c*P/F[i],0n)===0n);ok(ell>=0n&&ell<=Z);
   ok(an.reduce((a,c)=>a+c,0n)===BigInt(k)*Z-BigInt(p-1)*ell);proj++;
  }
  for(let n=1;n<p;n++){
   let residues=new Set(Array.from({length:p-1},(_,i)=>n*(i+1)%p));
   ok(residues.size===p-1&&!residues.has(0));coherent++;
  }
 }
 // exact exponent audit, units 1/20: Q=13, F=14, A=8, X=20.
 ok(2*13+2*8-14===28);ok(13+8-20===1);
 ok(2*13+2*7-14===26);ok(13+7-20===0);
 ok(25-2*13===-1);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",normalized_positive_weight_examples:norm,rank_one_exact_projection_cases:proj,nonzero_residue_cases:coherent,focused_envelope_energy_exponent:"7/5",focused_value_exponent:"1/20",sharp_threshold_in_abstract_class:"13/10",note:"finite rational stand-in weight, not recovered smooth window; exact exponent audit, no claim of arithmetic counterexample"};
}
console.log(JSON.stringify(spectralCheck(),null,2));
