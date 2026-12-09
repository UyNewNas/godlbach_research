function check(){
 const ok=x=>{if(!x)throw Error("finite diagnostic failed")};
 let orth=0,bilinear=0,spacing=0,interval=0,projection=0;
 for(const p of [7,11,17,23,31,43])for(let r=1;r<p;r++)for(let seed=1;seed<=6;seed++){
  let a=Array.from({length:Math.floor(p/2)},(_,i)=>(i*seed+3)%9-4),b=Array.from({length:Math.floor(p/2)},(_,i)=>(i*i+seed)%7-3);
  let energy=0,ur=0,ui=0;
  for(let v=0;v<p;v++){let re=0,im=0;for(let j=0;j<b.length;j++){let t=2*Math.PI*((r*v*(j+1))%p)/p;re+=b[j]*Math.cos(t);im+=b[j]*Math.sin(t)}energy+=re*re+im*im;if(v>0&&v<=a.length){ur+=a[v-1]*re;ui+=a[v-1]*im}}
  let A=a.reduce((s,x)=>s+x*x,0),B=b.reduce((s,x)=>s+x*x,0);
  ok(Math.abs(energy-p*B)<=1e-7*Math.max(1,p*B));orth++;
  ok(ur*ur+ui*ui<=p*A*B+1e-7*Math.max(1,p*A*B));bilinear++;
 }
 for(const H of [17,31,61,101]){
  const prime=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true};
  let f=[];for(let p=Math.ceil(H/2);p<=H;p++)if(prime(p))for(let r=1;r<p;r++)f.push([r,p]);
  f.sort((a,b)=>a[0]*b[1]-b[0]*a[1]);
  for(let i=0;i<f.length;i++){let a=f[i],b=f[(i+1)%f.length],num=b[0]*a[1]-a[0]*b[1]+(i+1===f.length?a[1]*b[1]:0);ok(num>=1&&num*H*H>=a[1]*b[1]);spacing++}
  for(const X of [H,H*3,H*7])for(let j=0;j<100;j++){let cnt=f.filter(([r,p])=>{let z=(100*r-j*p+100*p)%(100*p);return z*X<=100*p}).length;ok(cnt<=1+Math.floor(H*H/X));interval++}
 }
 for(const P of [17,31,53])for(let seed=1;seed<=20;seed++){
  let g=Array.from({length:P},(_,i)=>(i*i+seed)%5-2),h=Array.from({length:P},(_,i)=>(i*seed+2)%11);
  let G=[],H=[];for(let r=0;r<P;r++){let ar=0,ai=0,br=0,bi=0;for(let i=0;i<P;i++){let t=2*Math.PI*((r*i)%P)/P;ar+=g[i]*Math.cos(t);ai-=g[i]*Math.sin(t);br+=h[i]*Math.cos(t);bi-=h[i]*Math.sin(t)}G.push([ar,ai]);H.push([br,bi])}
  let re=0,im=0,K=0;for(let r=0;r<P;r++)if((r+seed)%3===0){re+=G[r][0]*H[r][0]+G[r][1]*H[r][1];im+=G[r][1]*H[r][0]-G[r][0]*H[r][1];K++}
  const cap=Math.max(...G.map(a=>Math.hypot(...a)))*K*h.reduce((s,v)=>s+v,0);
  ok(Math.hypot(re,im)<=cap+1e-7*Math.max(1,cap));projection++;
 }
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",finite_field_orthogonality:orth,bilinear_cauchy:bilinear,rational_spacing:spacing,arc_counts:interval,fourier_projection_cases:projection,note:"Exact integer spacing and floating point algebra (relative tolerance 1e-7), no asymptotic or true-prime correlation verification."};
}
console.log(JSON.stringify(check(),null,2));
