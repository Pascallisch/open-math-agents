// Signed, Thing 2.
const {fixedPart,rayTerminalBoxes}=require('./rank13-fixed-slices251.cjs');
const {exactSignedExcess}=require('./rank13-signed-excess.cjs');
const t=BigInt(process.argv[2]), ray=t===307n?[23527247,47054495,23533263]:[72323880,144647760,72407593];
const begin=Math.max(Number(process.argv[3]||0),ray[0]), end=Math.min(Number(process.argv[4]||ray[1]),ray[1]);
const {T,S}=fixedPart(t===307n?[4,2,0,1]:[4,0,2,1]), N=S*t,M=T*(t-1n);
const rep=(p,k)=> (p**BigInt(k+1)-1n)/(p-1n);
let pcount=0, oddq=0, candidates=0, numBoxes=0, hits=0, maxQ=0n;
function prime64(n){
 if(n>=(1n<<64n))throw Error('cannot certify q: '+n);
 if(n<2n)return false;
 for(const p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n])if(n%p===0n)return n===p;
 let d=n-1n,s=0;while(!(d&1n)){d>>=1n;s++;}
 witnesses: for(const base of [2n,325n,9375n,28178n,450775n,9780504n,1795265022n]){
  let a=base%n,x=1n;if(!a)continue;
  for(let e=d;e;e>>=1n,a=a*a%n)if(e&1n)x=x*a%n;
  if(x===1n||x===n-1n)continue;
  for(let i=1;i<s;i++){x=x*x%n;if(x===n-1n)continue witnesses;}
  return false;
 }return true;
}
function solve(p,q,C,SC,P,L,step){
 oddq++;if(q>maxQ)maxQ=q;
 if(!prime64(q))return;
 candidates++;
 const h=exactSignedExcess(C,SC,P.concat(q),L.concat(1),-6n,step.concat(1));
 if(h.length){
  hits+=h.length;console.log('HIT',String(t),String(p),String(q),String(C),JSON.stringify(h));
 }
}
function visit(p,C,SC,P,L,steps,depth=0){
 if(depth>1000)throw Error('split overflow');
 numBoxes++;
 let a=SC,b=C,c=SC,d=C;
 for(let i=0;i<P.length;i++){
   const r=P[i]; a*=rep(r,L[i]);b*=r**BigInt(L[i]);c*=r;d*=r-1n;
 }
 const gl=2n*b-a,gu=2n*d-c;
 if(gl<=0n)return;
 if(gu>0n && 2n*d*gl-2n*b*gu<gl*gu){
   let q=(2n*d-1n)/gu;if(!(q&1n))q--;
   if(q>p && (q+1n)*gl>2n*b)solve(p,q,C,SC,P,L,steps);
   return;
 }
 if(!P.length)throw Error('unsplittable');
 const [r,...Pr]=P,[e,...Lr]=L,[s,...Sr]=steps;
 visit(p,C*r**BigInt(e),SC*rep(r,e),Pr,Lr,Sr,depth+1);
 visit(p,C,SC,Pr.concat(r),Lr.concat(e+s),Sr.concat(s),depth+1);
}
function run(p){
 pcount++;
 if(Number(p)>=ray[2]){
   const bs=rayTerminalBoxes(t,N,M,p);
   if(!bs)throw Error('lost terminal box');
   for(const {leastP,q} of bs)if(leastP===1)
    solve(p,q,T*p,S*(p+1n),[t],[8],[2]);
   else solve(p,q,T,S,[t,p],[8,2],[2,1]);
 } else {
   visit(p,T*p,S*(p+1n),[t],[8],[2]);
   visit(p,T,S,[t,p],[8,2],[2,1]);
 }
}
const primes=[];for(let p=3;p*p<=end;p+=2)if(prime64(BigInt(p)))primes.push(p);
for(let a=begin|1;a<=end;a+=1000000){
 const b=Math.min(end,a+999998),mark=new Uint8Array(((b-a)>>1)+1);
 for(const p of primes) {
   let m=Math.max(p*p,Math.ceil(a/p)*p);if(!(m&1))m+=p;
   for(;m<=b;m+=2*p)mark[(m-a)>>1]=1;
 }
 for(let p=a;p<=b;p+=2)if(!mark[(p-a)>>1])run(BigInt(p));
 console.error(JSON.stringify({t:String(t),through:b,pcount,oddq,candidates,numBoxes,maxQ:String(maxQ),hits}));
}
console.log(JSON.stringify({t:String(t),begin,end,pcount,oddq,candidates,numBoxes,maxQ:String(maxQ),hits}));
