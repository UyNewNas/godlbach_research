function spectralCheck(){
 function ok(x){if(!x)throw Error("spectral diagnostic failed")}
 function gcd(a,b){while(b)[a,b]=[b,a%b];return Math.abs(a)}
 function mod(x,p){return (x%p+p)%p}
 function prime(n){if(n<2)return false;for(let k=2;k*k<=n;k++)if(n%k===0)return false;return true}
 let boxes=0,independent=0,columns=0,rectangles=0,phase=0;
 for(const p of [11,17,29,43])for(let r=1;r<p;r++)for(const [U,V] of [[2,2],[4,7],[8,3],[p-1,4],[Math.floor(p/2),Math.floor(p/2)]]){
   let pts=[],m=Infinity;
   for(let u=-U;u<=U;u++)for(let v=-V;v<=V;v++)if(mod(v-r*u,p)===0){pts.push([u,v]);if(u||v)m=Math.min(m,Math.max(Math.abs(u)*V,Math.abs(v)*U))}
   let w=pts.find(([u,v])=>u||v);
   if(w&&pts.some(([u,v])=>w[0]*v-w[1]*u!==0)){
     ok(2*m>=p);ok((pts.length-1)*p<=16*U*V);independent++;
   }
   boxes++;
 }
 for(const p of [11,17,29])for(let r=1;r<p;r++){
   let pts=[];for(let D=6;D<=12;D++)if(D%p)for(let h=-10;h<=10;h++)if(h%p&&mod(h-r*D,p)===0)pts.push([h,D]);
   for(const [h,D] of pts)for(let delta=1;delta<=5;delta++){
     let count=pts.filter(([k,E])=>{let d=h*E-k*D;return d!==0&&Math.abs(d)<=p*delta}).length;
     ok(count<=4*delta);columns++;
   }
 }
 // Exact integer reconstruction of weighted rank-one kernel and envelope inequality.
 for(let code=0;code<81;code++){
   let F=Array.from({length:4},(_,i)=>[1,2,4][Math.floor(code/3**i)%3]),P=F.reduce((a,b)=>a*b,1),Znum=F.reduce((a,b)=>a+P/b,0);
   for(let i=0;i<16;i++)for(let j=0;j<16;j++){
     let A=F.map((x,k)=>(i>>k&1)?x:0),B=F.map((x,k)=>(j>>k&1)?x:0);
     let num=0,abs=0,diag=0,sa=0,sb=0;
     for(let r=0;r<4;r++){sa+=A[r]/F[r];sb+=B[r]/F[r];diag+=A[r]*B[r]/F[r];
       for(let s=0;s<4;s++){let t=(r===s?Znum*A[r]*B[s]/F[r]:0)-P*(A[r]/F[r])*(B[s]/F[s]);num+=t;abs+=Math.abs(t)}}
     ok(num===diag*Znum-P*sa*sb);ok(abs<=diag*Znum+P*sa*sb);rectangles++;
   }
 }
 for(const p of [3,5,11,17,29,43])for(let N=0;N<2*p;N++){
   let counts=Array(p).fill(0);for(let r=1;r<p;r++)counts[mod(-N*r,p)]++;
   ok(N%p===0?(counts[0]===p-1&&counts.slice(1).every(v=>v===0)):(counts[0]===0&&counts.slice(1).every(v=>v===1)));phase++;
 }
 // All exponent checks in integer units 1/800.
 const B=540,T=140,H=260,Q=520,Delta=120,bad=183,F=560,near=B+H-Q+Delta,pp=B-T/2+H+Delta,zinv=2*B-2*Q;
 ok(near===400&&pp===850&&zinv===40);
 const goodDiag=Q+pp+near-F,badDiag=Q+bad+near,lowRank=Q+zinv+Math.max(pp-F,bad)+Math.max(Q+near-F,bad);
 ok(goodDiag===1210&&badDiag===1103&&lowRank===1210);
 ok(4*(2*B-Q-800)+800===-160);ok(4*(near-800)+800===-800);
 return {status:"PASS_FINITE_DIAGNOSTICS_ONLY",lattice_boxes:boxes,independent_boxes:independent,near_column_cases:columns,kernel_rectangles:rectangles,ramanujan_residue_cases:phase,good_identity:"121/80",bad_identity:"1103/800",low_rank:"121/80",physical_rank_one_full_fourth:"-1/5",physical_rank_one_near_fourth:"-1"};
}
console.log(JSON.stringify(spectralCheck(),null,2));
