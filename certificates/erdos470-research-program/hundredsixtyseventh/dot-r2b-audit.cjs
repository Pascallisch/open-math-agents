console.log((()=>{
const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;};
const q=(n,d)=>{const g=gcd(n,d);return [n/g,d/g]};
const mul=([a,b],[c,d])=>q(a*c,b*d);
const sum=([a,b],[c,d])=>q(a*d+b*c,b*d);
const fac=n=>{let out=[];for(let p=3;p*p<=n;p+=2)if(n%p===0){let a=0;while(n%p===0){n/=p;a++;}out.push([p,a]);}if(n>1)out.push([n,1]);return out;};
let runs=0,stages=0,tied=0,nondividing=0,tieDistinct=0;let sample=null;
function verify(n,om){
 const f=fac(n),r=f.length,t=om.length;
 const ev=f.flatMap(([p,e])=>{const h=BigInt(p)**BigInt(e+1);return [[BigInt(p),0,BigInt(p),BigInt(p-1)],[h,1,h-1n,h]];}).concat(om.map(d=>[BigInt(n/d),2,1n,BigInt(n/d)]));
 if(ev.some((x,i)=>ev.slice(i+1).some(y=>y[0]===x[0]&&y[1]!==x[1])))tieDistinct++;
 const ar=q(3n**BigInt(r),2n**BigInt(r)), C=sum([BigInt(t),1n],mul([5n*BigInt(r),2n],ar));
 for(const sign of [-1,1]){
  const es=ev.slice().sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:sign*(a[1]-b[1]));
  let J=[1n,1n],U=[0n,1n],F=1n,active=0; runs++;
  for(let k=0;k<es.length;k++){
   const [X,type,un,ud]=es[k], [a,b]=sum(J,U), z=a-2n*b, A=z<0n?-z:z;
   if(k>0&&es[k-1][0]===X)tied++;
   if(F%b){nondividing++;if(!sample)sample={n,k,a:String(a),b:String(b),F:String(F)};}
   if(active>0&&b%2n!==0n)throw Error("parity");
   if(active===0&&z>=0n)throw Error("monotonicity");
   if(!A||A*F<b||A*X*C[1]>b*C[0]||b>F)throw Error("distance/bound");
   if(type===2)U=sum(U,[un,ud]);else{J=mul(J,[un,ud]);active+=type===0?1:-1;}
   if(X*C[1]>C[0]*F)throw Error("recurrence");
   F*=X;stages++;
  }
  const [a,b]=sum(J,U);if(a!==2n*b||active!==0||F%BigInt(n))throw Error("final");
 }
}
const counts={};let squares=0;
for(let h=3;h*h<=100000;h+=2){
 const n=h*h, f=fac(n);let ds=[1];
 for(const [p,a] of f){const old=ds.slice();for(let j=1;j<=a;j++)ds.push(...old.map(d=>d*p**j));}
 const D=2*n-ds.reduce((a,b)=>a+b,0);squares++;
 if(D<=0)continue;
 const sets=Array.from({length:8},()=>new Map());sets[0].set(0,[]);
 for(const d of ds.slice().sort((a,b)=>a-b).slice(0,-1))
 for(let k=7;k>=1;k--)for(const [x,w] of sets[k-1])
 if(d+x<=D&&!sets[k].has(d+x))sets[k].set(d+x,[...w,d]);
 for(const k of [1,3,5,7])if(sets[k].has(D)){verify(n,sets[k].get(D));counts[k]=(counts[k]??0)+1;}
}
verify(9,[1,1,3]);verify(1521,[507,117,39]);verify(9018009,[819]);
return {squares,counts,runs,stages,tied,tieDistinct,nondividing,sample};
})());
