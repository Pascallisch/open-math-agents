const {exactDominant:exactSignedExcess}=require('./rank13-signed-dominant.cjs');
const mod=128n;
const fs=require('node:fs');
const [, , pathname, direction, index, lowRaw, highRaw] = process.argv;
const box=JSON.parse(fs.readFileSync(pathname,'utf8'))[direction][1][+index];
const base=box.P.map(BigInt),exp=box.A;
const P=[],L=[],steps=[];
let T=105n,S=192n;
for (let i=0;i<base.length;i++) {
 const p=base[i],e=exp[i],X=p**BigInt(e);
 if(box.free.includes(i)){P.push(p);L.push(e);steps.push(box.steps[i]);}
 else {T*=X;S*=(p*X-1n)/(p-1n);}
}
const begin=Math.max(box.lo,Number(lowRaw||box.lo));
const end=Math.min(box.hi,Number(highRaw||box.hi));
if(!Number.isSafeInteger(begin)||!Number.isSafeInteger(end))throw Error("unsafe prime interval");
const t=base.join('/')+':'+direction+':'+index;
// For odd l|S with l != 3, every completion has H = 3 modulo l.
// Check feasibility in each local cyclic group. The modulus set is fixed by the
// original exact part; omitting other factors only weakens the sieve.
const logs=[];
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a;}
for(let l=5;l<=127;l+=2){
 if(S%BigInt(l)||Array.from({length:Math.floor(Math.sqrt(l))-1},(_,i)=>i+2).some(d=>l%d===0))continue;
 for(let g=2;g<l;g++){
  const r=new Int16Array(l).fill(-1);let x=1, count=0;
  do{r[x]=count++;x=x*g%l;}while(x!==1);
  if(count===l-1){logs.push([BigInt(l),r,count]);break;}
 }
}
function oddFilter(C,P,L,step,q) {
 for(const [l,r,k] of logs){
  const c=r[Number(C%l)],ql=r[Number(q%l)];
  if(c<0||ql<0)return false;
  let n=r[3]-c-ql, d=gcd(k,ql);
  for(let j=0;j<P.length;j++){
   const z=r[Number(P[j]%l)];if(z<0)return false;
   n-=z*L[j];d=gcd(d,z*step[j]);
  }
  if(n%d)return false;
 }
 return true;
}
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
const u128sign=new Uint8Array(128),u128log=new Uint8Array(128);
for(let i=0,v=1;i<32;i++,v=v*5%128){
 u128log[v]=u128log[128-v]=i;
 u128sign[128-v]=1;
}
function allow128(C,P,L,step,q){
 const s=Number(C%128n);
 let parity=u128sign[3]^u128sign[s], log=u128log[3]-u128log[s];
 let d=32, witness=-1;
 for(let j=0;j<=P.length;j++){
  const x=Number((j===P.length?q:P[j])%128n),e=j===P.length?1:L[j],k=j===P.length?1:step[j];
  const w=u128log[x],v=w*k;
  parity^=u128sign[x]&(e&1);log-=w*e;
  if(!(u128sign[x]&(k&1)))d=gcd(d,v);
  else if(witness===-1){witness=v;d=gcd(d,2*v);}
  else d=gcd(d,Math.abs(v-witness));
 }
 return !(parity&&witness===-1)&&(log-(parity?witness:0))%d===0;
}
function solve(p,q,C,SC,P,L,step){
 oddq++;if(q>maxQ)maxQ=q;
 if(!allow128(C,P,L,step,q)||!oddFilter(C,P,L,step,q)||!prime64(q))return;
 candidates++;
 const qEven=oldSupport.some(v=>(q+1n)%v===0n)||(q+1n)%p===0n;
 const h=exactSignedExcess(C,SC,P.concat(q),L.concat(qEven?2:1),-6n,step.concat(qEven?2:1));
 if(h.length){
  hits+=h.length;console.log('HIT',String(t),String(p),String(q),String(C),JSON.stringify(h));
 }
}
const oldSupport=[5n,7n,...base];
const staticResidues=new Map();
function fixedAllowed(r,e,rp,p){
 if(r===p)return !oldSupport.some(q=>rp%q===0n);
 const k=`${r}:${e}`;
 if(!staticResidues.has(k))staticResidues.set(k,!oldSupport.some(q=>q!==r&&rp%q===0n));
 return staticResidues.get(k)&&rp%p!==0n;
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
 const rp=rep(r,e);
 if(fixedAllowed(r,e,rp,p))visit(p,C*r**BigInt(e),SC*rp,Pr,Lr,Sr,depth+1);
 visit(p,C,SC,Pr.concat(r),Lr.concat(e+s),Sr.concat(s),depth+1);
}
function run(p){
 pcount++;
 if(S%p===0n)return;
 const pEven=oldSupport.some(q=>(p+1n)%q===0n);
 if(!pEven)visit(p,T*p,S*(p+1n),P,L,steps);
 visit(p,T,S,P.concat(p),L.concat(2),steps.concat(pEven?2:1));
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
