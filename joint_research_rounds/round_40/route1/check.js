function spectralCheck(){
 const ok=(x)=>{if(!x)throw Error("spectral finite check")};
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a}
 function mu(n){let v=1;for(let d=2;d*d<=n;d++)if(n%d===0){n/=d;v=-v;if(n%d===0)return 0}return n>1?-v:v}
 function divs(n){let a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a}
 function pp(d){if(d<2)return 0;for(let q=2;q<=d;q++)if(d%q===0){let m=d;while(m%q===0)m/=q;return m===1?q:0}return 0}
 let convolution=0,factors=0,primitive=0,zeroPairs=0;
 for(let b=1;b<=60;b++)for(let n=1;n<=200;n++){
   const rhs=divs(n).reduce((s,d)=>{let z=d,g;while((g=gcd(z,b))>1)z/=g;return s+(z===1?mu(n/d):0)},0);
   ok(rhs===(gcd(b,n)===1?mu(n):0));convolution++;
 }
 for(let b=1;b<=80;b++)for(let d=2;d<=50;d++)if(pp(d)){
   let g=gcd(b,d),step=d/g;
   let lhs=0,rhs=0;
   const w=(k,n)=>1+(k+n+d)%11;
   for(let k=10;k<=50;k++)if(b*k%d===0)lhs+=pp(d)*mu(b*k/d)*w(k,b*k/d);
   for(let j=Math.ceil(10/step);j<=Math.floor(50/step);j++)if(gcd(j,b/g)===1)rhs+=pp(d)*mu(b/g)*mu(j)*w(step*j,b/g*j);
   ok(lhs===rhs);factors++;
 }
 for(const p of [11,17,29,43])for(let r=1;r<p;r++)for(const [A,B] of [[2,5],[6,12],[15,20],[30,40]]){
   let count=0;for(let a=-A;a<=A;a++)for(let b=-B;b<=B;b++)if(gcd(a,b)===1&&(a-r*b)%p===0)count++;
   ok((count-2)*p<=8*A*B);primitive++;
 }
 for(const p of [11,17,29])for(let r=1;r<p;r++){
   let pts=[];for(let D=20;D<=40;D++)if(D%p)for(let h=-20;h<=20;h++)if(h%p&&(h-r*D)%p===0)pts.push([h,D]);
   let direct=0,group=new Map();
   for(let [h,D] of pts){let k=gcd(h,D),key=(h/k)+","+(D/k);group.set(key,(group.get(key)||0)+1);for(let [h2,D2] of pts)if(h*D2===h2*D)direct++}
   ok(direct===[...group.values()].reduce((s,k)=>s+k*k,0));zeroPairs++;
 }
 // Exponents in units 1/800. No numerical inference of analytic estimates.
 const Q=520,F=560,P=800,near=400,short=400,long=520,bad=183,Zinv=40;
 ok(Q+P+near-F===1160);
 ok(Q+bad+near===1103);
 ok(Q+Zinv+(P-F)+(Q+near-F)===1160);
 ok(Q+P+short-F===1160);
 ok(Q+P+long-F===1280);
 ok(Q+bad+long===1223);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",restricted_mobius_convolution:convolution,primitive_multiplier_regrouping:factors,primitive_boxes:primitive,zero_determinant_groupings:zeroPairs,zero_near_exponent:"29/20",zero_signed_short_exponent:"29/20",zero_signed_long_exponent:"8/5",zero_signed_bad_exponent:"1223/800"};
}
console.log(JSON.stringify(spectralCheck(),null,2));
