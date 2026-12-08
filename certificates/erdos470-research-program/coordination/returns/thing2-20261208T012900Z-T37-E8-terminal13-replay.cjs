// Signed: Thing 2, with background rank-five engine. Run with Node.js.
"use strict";
function isPrime(p){if(p<2||p%2===0)return p===2;for(let q=3;q*q<=p;q+=2)if(p%q===0)return false;return true;}
function sigma(p,a){return (p**BigInt(a+1)-1n)/(p-1n);}
function scan(t0,m0,supports,characters=true){
 const t=BigInt(t0),m=BigInt(m0),M=m*m,u=(t+1n)/2n;
 const stats={supports:0,nodes:0,lowReject:0,characterReject:0,terminal:0,maxSelectedExponent:0,solutions:[]},solutions=new Set();
 function jacobi(a,n){a=(a%n+n)%n;let s=1;while(a){while(!(a%2n)){a/=2n;if(n%8n===3n||n%8n===5n)s=-s;}[a,n]=[n,a];if(a%4n===3n&&n%4n===3n)s=-s;a%=n;}return n===1n?s:0;}
 function dfs(v,S,J,trace){
  stats.nodes++;
  if(J.length===1){
   stats.terminal++;
   const p=J[0],k=u*S*p-t*v*(p-1n),b=u*S+M*(p-1n);
   if(k<=0n||b%k)return;
   let y=b/k,a=0;
   while(y%p===0n){y/=p;a++;}
   if(y!==1n||a<2||a%2)return;
   const x=p**BigInt(a);
   if(u*S*sigma(p,a)!==t*v*x+M)throw Error("terminal identity failed");
   const n=t*v*x;
   solutions.add(n.toString());
   return;
  }
  let Q=1n,P2=1n,N=S;
  for(const p of J){Q*=p-1n;P2*=p*p;N*=p;}
  const D=v*Q, G=u*N-t*D;
  if(G<=0n||(u*S-t*v)*P2>M){stats.lowReject++;return;}
  const gap=G*P2-M*Q;
  for(let j=0;j<J.length;j++){
   const p=J[j],rest=J.filter((_,k)=>j!==k);
   let W;
   if(gap>0n)W=BigInt(J.length)*u*N*P2/gap;
   else {
    const top=2n*BigInt(J.length)*u*N/G;
    const small=2n*M*Q*p*p*p/(G*P2);
    W=top>small?top:small;
   }
   for(let a=2,x=p*p;x*p<=W;a+=2,x*=p*p){
    stats.maxSelectedExponent=Math.max(a,stats.maxSelectedExponent);
    const sig=sigma(p,a);
    if(characters&&m%t!==0n&&sig%t===0n){stats.characterReject++;continue;}
    if(characters&&m===2n&&jacobi(-t,sig)!==1){stats.characterReject++;continue;}
    dfs(v*x,S*sig,rest,[...trace,[String(p),a]]);
   }
  }
 }
 for(const J of supports){stats.supports++;dfs(1n,1n,J,[]);}
 stats.solutions=[...solutions];return stats;
}
function prime(p){if(p<2||!(p%2))return p===2;for(let q=3;q*q<=p;q+=2)if(p%q===0)return false;return true;}
function pow(p,a){return p**BigInt(a);}

const width3=[3,11,17,19].reduce(([n,d],x)=>[n*BigInt(x),d*BigInt(x-1)],[1n,1n]);
const [ln,ld]=width3;
let p5cap=3;
while(7n*ln*pow(BigInt(p5cap),2)>13n*ld*pow(BigInt(p5cap-1),2))p5cap++;
p5cap--;
const small=[];for(let p=11;p<=p5cap;p+=2)if(p!==13&&prime(p))small.push(BigInt(p));
let leaves=0,viable=0,above=0,max=0n,upperEnumerated=0n,maxControl=null,nearAll=[],bounds=[],five=[];
function below(J) {
 let top=[0n,1n],nodes=0;
 function f(v,S,free) {
  nodes++;
  let A=S,B=v;
  for(const p of free){A*=p;B*=p-1n;}
  if(7n*A===13n*B)throw Error("saturation equality");
  if(7n*A<13n*B){if(A*top[1]>B*top[0])top=[A,B];return;}
  if(!free.length)return;
  const W=BigInt(free.length)*7n*A/(7n*A-13n*B);
  for(let k=0;k<free.length;k++){
   const p=free[k],next=free.filter((_,i)=>i!==k);
   for(let a=2,x=p*p;x*p<=W;a+=2,x*=p*p){
    const s=sigma(p,a);
    f(v*x,S*s,next);
   }
  }
 }
 f(1n,1n,J);return {top,nodes};
}
function prefixes(J,start,N,D) {
 if(J.length===5){
  leaves++;
  let A=N,B=D;
  if(7n*N>13n*D){above++;five.push(J);const R=below(J);[A,B]=R.top;nearAll.push([J.map(Number),Number(13n*B/(13n*B-7n*A)),R.nodes]);}
  if(A===0n)return;
  const cap=13n*B/(13n*B-7n*A);
  if(cap<J[4]+2n)return;
  viable++;bounds.push([J,Number(cap)]);
  upperEnumerated+=cap-J[4];
  if(cap>max){max=cap;maxControl=[J.map(Number),String(A),String(B)];}
  return;
 }
 const n=6-J.length;
 for(let i=start;i<small.length;i++){
  const p=small[i];
  if(7n*N*pow(p,n)<=13n*D*pow(p-1n,n))break;
  prefixes([...J,p],i+1,N*p,D*(p-1n));
 }
}
prefixes([3n],0,3n,2n);
for(const [i,x] of [[],[5],[5,11]].entries()){
 let A=1n,B=1n,R=0;
 for(let p=5;7n*A<=13n*B;p+=2)if(prime(p)&&p!==7&&p!==13&&!x.includes(p)){
  A*=BigInt(p); B*=BigInt(p-1);R++;
 }
 if(R!==[10,27,42][i])throw Error("no-3 saturation mismatch");
}
if(p5cap!==560||leaves!==217||five.length!==75||viable!==189||max!==3132335n)throw Error("support bound mismatch");
const fiveU=scan(13,2,five,false), fiveF=scan(13,2,five,true), ctrl=scan(13,16,[[3n,5n]]);
if(fiveU.solutions.length||fiveF.solutions.length||fiveU.terminal!==48||fiveF.terminal!==28||!ctrl.solutions.includes("236925"))throw Error("rank-five or control mismatch");
console.log(JSON.stringify({fiveU,fiveF,ctrl}));

const cap=Number(max);
const sieve=new Uint8Array(cap+1);
for(let p=2;p*p<=cap;p++)if(!sieve[p])for(let j=p*p;j<=cap;j+=p)sieve[j]=1;
const primeList=[];
for(let p=3;p<=cap;p+=2)if(p!==7&&p!==13&&!sieve[p])primeList.push(BigInt(p));
const over=bounds.reduce((n,[J,b])=>n+(7n*J.reduce((n,p)=>n*p,1n)>13n*J.reduce((n,p)=>n*(p-1n),1n)?1:0),0);
console.log(JSON.stringify({p5cap,leaves,above,viable,cap,over,maxControl,boundNodes:nearAll.reduce((s,x)=>s+x[2],0)}));
for(const chars of [false]){
 const count={supports:0,nodes:0,lowReject:0,characterReject:0,terminal:0,maxSelectedExponent:0,solutions:[]};
 for(const [J,b] of bounds){
  const last=J[4],bl=BigInt(b),qs=[];
  for(const q of primeList){if(q<=last)continue;if(q>bl)break;qs.push([...J,q]);}
  const r=scan(13,2,qs,chars);
  for(const k of ["supports","nodes","lowReject","characterReject","terminal"])count[k]+=r[k];
  count.maxSelectedExponent=Math.max(count.maxSelectedExponent,r.maxSelectedExponent);
  for(const x of r.solutions){if(!count.solutions.includes(x))count.solutions.push(x);}
 }
 if(count.supports!==573251||count.terminal!==588628||count.solutions.length)throw Error("rank-six mismatch");
 console.log(JSON.stringify({chars,count}));
}
