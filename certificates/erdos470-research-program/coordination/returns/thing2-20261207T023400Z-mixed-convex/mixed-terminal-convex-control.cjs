"use strict";
// Inline the implementation below to make the controls independently runnable.
const OUTPUT = result => console.log(JSON.stringify(result, null, 2));

function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function isqrt(n){
 if(n<0n)throw Error("Square root of a negative number");
 if(n<2n)return n;
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}
}
function geometric(u,b){
 let value=1n;
 for(let j=0;j<b;j++)value=u*value+1n;
 return value;
}
const {mixedTerminalPlan,scanMixedTerminal,mixedTerminalHeightBands}=require('./mixed-terminal-convex-inverse.cjs');
let seed=0x38acbcaf;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;}
function mod(a,m){return (a%m+m)%m;}
function inv(a,m){
 let x=m,y=mod(a,m),u=0n,v=1n;
 while(y){const q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v];}if(x!==1n)throw Error("Bad inverse");return mod(u,m);
}
function prime(n){
 for(let p=2;p*p<=n;p++)if(n%p===0)return false;
 return n>=2;
}
const primes=[];for(let u=37;u<260;u+=2)if(prime(u))primes.push(u);

const totals={};
for(let b=2;b<=6;b++){
 const S={planted:0,direct:0,inverse:0,bandPositions:0,splitWins:0};
 for(let j=0;j<1500;j++){
  const raw=1001+2*(rand()%13000),wide=j%2===0;
  if(wide&&!prime(raw))continue;
  const u=BigInt(wide?raw:primes[(rand()>>>13)%primes.length]),v=BigInt(primes[(rand()>>>19)%primes.length]);
  if(u===v)continue;
  const U=u**BigInt(b),Z=geometric(u,b)*(v+1n),X=U*v;
  if(gcd(Z,X)!==1n)continue;
  let s=mod(-inv(Z,X),X);
  if(s%2n)s+=X;
  const ell=[3n,5n,7n,11n,13n,17n,19n,23n].find(x=>Z%x);
  if(!wide)s+=2n*X*(mod(-((s*Z+1n)/X)*inv(2n*Z,ell),ell)+ell);
  const t=(s*Z+1n)/X;
  if(![3n,5n,7n,11n,13n,17n,19n,23n,29n,31n].some(p=>p<t&&t%p===0n))continue;
  const H=3n*t*X;
  const lower=H-1n,upper=H+H/3n;
  const p=mixedTerminalPlan(t,s,b,u-32n,u+370n);
  const bands=mixedTerminalHeightBands(p,31n,lower,upper);
  let found=false;
  scanMixedTerminal(p,{smallPrimeMasks:true},(x,y,kind)=>{if(x===u&&y===v){found=true;S[kind]++;}});
  if(!found||!bands.some(([a,z])=>a<=u&&u<=z))throw Error("Lost planted pair or geometry");
  const A=x=>t*x**BigInt(b)-s*geometric(x,b);
  const N=x=>p.C-p.d*x;
  const literal=[],covered=[];
  let best=p.raw;
  let first=(N(p.hi)+A(p.hi)-1n)/A(p.hi);if(first%2n)first++;
  for(let x=p.lo;x<=p.hi;x+=2n){
   const last=N(x)/A(x), slots=last<first?0n:(last-first)/2n+1n;
   const cost=(x-p.lo)/2n+slots;
   if(cost<best)best=cost;
   const B=s*geometric(x,b)+1n, num=3n*t*x**BigInt(b)*B, den=A(x);
   if(B>31n*den&&num>lower*den&&num<=upper*den)literal.push(String(x));
  }
  if(best!==p.direct+p.count)throw Error("Failed exhaustive split optimum");
  for(const[a,z] of bands)for(let x=a;x<=z;x+=2n)covered.push(String(x));
  if(literal.join(",")!==covered.join(","))throw Error("The convex height bands missed coverage");
  S.planted++;S.bandPositions+=literal.length;if(p.direct+p.count<p.old)S.splitWins++;
 }
 totals[b]=S;
}
OUTPUT(totals);
