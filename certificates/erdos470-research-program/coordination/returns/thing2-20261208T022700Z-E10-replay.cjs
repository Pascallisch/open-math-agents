"use strict";
// Signed: Thing 2. Fixed and moving-terminal replays from background synthesis.
{
function isPrime(p){if(p<2||p%2===0)return p===2;for(let q=3;q*q<=p;q+=2)if(p%q===0)return false;return true;}
function sigma(p,a){return (p**BigInt(a+1)-1n)/(p-1n);}
function scan(t0,M0,supports){
 const t=BigInt(t0),M=BigInt(M0),u=(t+1n)/2n;
 const stats={supports:0,nodes:0,lowReject:0,characterReject:0,terminal:0,maxSelectedExponent:0,solutions:[]},solutions=new Set();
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
    dfs(v*x,S*sig,rest,[...trace,[String(p),a]]);
   }
  }
 }
 for(const J of supports){stats.supports++;dfs(1n,1n,J,[]);}
 stats.solutions=[...solutions];return stats;
}
const t=7n,u=4n;const first6=[5n,11n,13n,17n,19n,23n];
const L=first6.reduce((a,p)=>a*p,1n),D=first6.reduce((a,p)=>a*(p-1n),1n);
const gap=t*D-u*L;
if(gap<=0n)throw Error("six-base bound");
const cap=1n+u*L/gap;
const ps=[];for(let p=5;p<=Number(cap);p+=2)if(p!==7&&isPrime(p))ps.push(BigInt(p));
const lists=[];
function support(J,i,N,D){
 const k=7-J.length;
 if(!k){lists.push(J);return;}
 for(;i<ps.length;i++){
  const p=ps[i],a=BigInt(k);
  if(u*N*p**a<=t*D*(p-1n)**a)break;
  support([...J,p],i+1,N*p,D*(p-1n));
 }
}
support([],0,1n,1n);
const main=scan(7,5,lists);
const c74=scan(7,37,[[3n,5n]]);
const c512=scan(13,256,[[3n,5n]]);
if(!c74.solutions.includes("1575")||!c512.solutions.includes("236925")||main.solutions.length)throw Error("acceptance");
function floor(t,banned){let n=1n,d=1n,p=1,count=0;
 while(BigInt(t+1)*n<=2n*BigInt(t)*d){
  p+=2;if(!isPrime(p)||banned.includes(p))continue;
  n*=BigInt(p);d*=BigInt(p-1);count++;
 }
 return {t,banned,coreFloor:count,last:p};
}
console.log(JSON.stringify({cap:String(cap),main,c74,c512,ranges:[floor(7,[3,7]),floor(7,[3,5,7]),floor(103,[3]),floor(103,[3,5])]},null,2));
}
{
function prime(n){
 if(n<2n||n%2n===0n)return n===2n;
 for(let d=3n;d*d<=n;d+=2n)if(n%d===0n)return false;
 return true;
}
const pmin=151n,Tnum=151n,Tden=76n;
const best=[5n,7n,11n,13n,17n,19n];
const A=best.reduce((x,p)=>x*p,1n),B=best.reduce((x,p)=>x*(p-1n),1n);
const cap=1n+Tden*A/(Tnum*B-Tden*A);
const ps=[];for(let p=5n;p<=cap;p+=2n)if(prime(p))ps.push(p);
const counts={cap:String(cap),supports:0,nodes:0,offTarget:0,boundBelow:0,boundAbove:0,leaf:0,powerTests:0,terminalIntegers:0,terminalCongruent:0,terminalPrimes:0,positiveK:0,negativeC:0};
const solutions=new Set();
function* mobius(v,S,p,E,statistics){
 const C=2n*v*(p-1n)-S*p;
 if(C===0n)throw Error("fresh odd denominator coefficient cannot vanish");
 const K=(p-1n)*(2n*v*S+E*C);
 let upper;
 if(C>0n){if(statistics)statistics.positiveK++;upper=(K-S)/C;}
 else {if(statistics)statistics.negativeC++;upper=(S-1n)/(-C);}
 for(let x=p*p;x<=upper;x*=p*p){
  if(statistics)statistics.powerTests++;
  const den=C*x+S,num=S*p*x-S-E*(p-1n);
  if(den<=0n||num<=0n||num%den)continue;
  const t=num/den;
  if(statistics)statistics.terminalIntegers++;
  yield {x,t};
 }
}
function visit(v,S,J,whole){
 counts.nodes++;
 if(S>=2n*v){counts.offTarget++;return;}
 if(J.length===1){
  counts.leaf++;
  const p=J[0];
  for(const {x,t} of mobius(v,S,p,10n,counts)){
   if(t<pmin||t%48n!==7n||whole.includes(t))continue;
   counts.terminalCongruent++;
   if(!prime(t))continue;
   counts.terminalPrimes++;
   const sig=S*(p*x-1n)/(p-1n);
   if((t+1n)*sig-2n*t*v*x!==10n)throw Error("bad physical candidate");
   solutions.add(String(t*v*x));
  }
  return;
 }
 let N=S,Q=1n,P2=1n;
 for(const p of J){N*=p;Q*=p-1n;P2*=p*p;}
 const D=v*Q,G=N-2n*D;
 let W;
 if(G>0n){
  counts.boundAbove++;
  W=BigInt(J.length)*N/G;
 }else{
  if(G===0n)throw Error("largest free prime excludes equality");
  const U=(N-1n)/(-G);
  if(U<pmin){counts.offTarget++;return;}
  counts.boundBelow++;
  const H=(N*(U+1n)-2n*D*U)*P2-10n*Q;
  if(H<=0n)throw Error("positive shift overwhelms saturation gap");
  W=BigInt(J.length)*N*(U+1n)*P2/H;
 }
 for(let j=0;j<J.length;j++){
  const p=J[j],next=J.filter((_,k)=>j!==k);
  for(let x=p*p;x*p<=W;x*=p*p)visit(v*x,S*(p*x-1n)/(p-1n),next,whole);
 }
}
function build(J,j,N,D){
 const k=7-J.length;
 if(!k){
  counts.supports++;
  visit(1n,1n,J,J);
  return;
 }
 for(;j<ps.length;j++){
  const p=ps[j],e=BigInt(k);
  if(Tden*N*p**e<=Tnum*D*(p-1n)**e)break;
  build([...J,p],j+1,N*p,D*(p-1n));
 }
}
build([],0,1n,1n);
const z74=[...mobius(9n,13n,5n,74n)].some(o=>o.t===7n&&o.x===25n);
const z512=[...mobius(729n,1093n,5n,512n)].some(o=>o.t===13n&&o.x===25n);
if(!z74||!z512||counts.supports!==9||counts.leaf!==1748745||solutions.size)throw Error("moving certificate");
console.log(JSON.stringify({counts,solutions:[...solutions],z74,z512},null,2));
}
