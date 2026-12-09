function checkSpectral(){
  function ok(x){if(!x)throw Error("diagnostic failure")}
  function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
  function pow(a,k,p){let t=1;while(k){if(k%2)t=t*a%p;a=a*a%p;k=Math.floor(k/2)}return t}
  function mod(x,p){return (x%p+p)%p}
  function prime(n){if(n<2)return false;for(let j=2;j*j<=n;j++)if(n%j===0)return false;return true}
  let boxes=0,rows=0,multi=0,low=0,labels=0;
  for(const p of [11,29,101])for(let a=1;a<p;a++)for(const [U,V] of [[1,1],[3,7],[7,3],[Math.floor(p/3),Math.floor(p/4)],[p+2,3]]){
    let count=0,m=Infinity;
    for(let u=-U;u<=U;u++)for(let v=-V;v<=V;v++)if(mod(v-a*u,p)===0){count++;if(u||v)m=Math.min(m,Math.max(Math.abs(u)*V,Math.abs(v)*U))}
    if(count>1)ok((count-1)*m*p<=2*U*V*p+12*U*V*m);boxes++;
  }
  const p=1000003,U=200,V=1;ok(prime(p));
  for(let k=2;k<=4;k++){
    const qs=[2,3,5,7],ds=qs.map(q=>q**k);ok(2*Math.max(...ds)*U*V<p);
    const rs=new Set(Array.from({length:50},(_,i)=>i+1));
    for(const d of ds)for(const e of ds)rs.add(pow(d*e%p,p-2,p));
    for(const r of rs){
      let w=[];
      for(let i=0;i<ds.length;i++){
        let d=ds[i],found=null;
        for(let u=1;u<=U&&!found;u++){let v=mod(r*d%p*u,p);if(v>p/2)v-=p;if(v&&Math.abs(v)<=V)found=[d,u,v]}
        if(found)w.push(found)
      }
      if(w.length>1){multi++;let [d0,u0,v0]=w[0],prod=1;for(const [d,u,v] of w.slice(1)){ok(v*d0*u0===v0*d*u);ok(u0%d===0);prod*=d}ok(u0%prod===0)}
      rows++;
    }
    // In the finite no-wrap model all calculations are integer; this does not test an asymptotic threshold.
  }
  for(let code=0;code<81;code++){
    let F=Array.from({length:4},(_,i)=>[1,2,4][Math.floor(code/3**i)%3]),P=F.reduce((a,b)=>a*b,1),z=F.reduce((a,b)=>a+P/b,0);
    for(let i=1;i<16;i++)if(F.every((f,j)=>!(i>>j&1)||f<=2))for(let j=0;j<16;j++){
      let ni=0,nj=0,di=0;for(let k=0;k<4;k++){ni+=i>>k&1;nj+=j>>k&1;if((i>>k&1)&&(j>>k&1))di+=F[k]}
      ok(di*z+ni*nj*P<=2*(ni+nj)*z);low++;
    }
  }
  for(let D=1;D<=3000;D++){
    const ds=[];
    for(let q=2;q<=D;q++)if(D%q===0&&prime(q))for(let d=q;d<=D&&D%d===0;d*=q){if(d>=4&&d<=8)ds.push([q,d])}
    let representatives=new Map();for(const [q,d] of ds)representatives.set(q,d);
    let prod=[...representatives.values()].reduce((a,b)=>a*b,1);ok(D%prod===0);ok(ds.length<=2*representatives.size);labels++;
  }
  // Exponent units 1/1000; multiply k-dependent inequalities by k.
  for(let k=2;k<=100;k++){ok(311*k+350<650*k);ok((326-345)*k+175<175);ok(176*k+175<345*k);ok(345*k-175>0)}
  ok(325+345===675-5);ok(2*650+200===1500);ok(2*1350===2700);
  // Exact units 1/480, counting-measure fourth moment under the hypothetical global local-price bound.
  ok(1296+2*763-2544===278);ok(278/480===139/240);
  return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",lattice_boxes:boxes,power_group_rows:rows,multi_exception_rows:multi,low_row_rectangles:low,label_divisibility_cases:labels,exponent_checks:99,raw_row_saving:"1/200",stated_row_saving:"1/250",canonical_U_exponent:"27/10",low_row_price:"3/2",counting_measure_hypothetical_exponent:"139/240"};
}
console.log(JSON.stringify(checkSpectral(),null,2));
