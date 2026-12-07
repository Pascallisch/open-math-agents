"use strict";
// Complete 11122 normalized-core census for 105*13^e times the five
// ordered fresh prime powers, under the stated first-prime cap.
// Usage: node ed470-repeated-square-census.cjs
// Optional flags: --seed=E, --first=101, --lower=INTEGER, --upper=INTEGER.
const {gcd,power,sigma,evenTerminalGate,kthRoot,lastTrue,equalPowerTerminalBand,
  reciprocalTerminalPlan,scanReciprocal}=require("./erdos470-thing2-reciprocal-terminal.cjs");
const flag=(key,fallback)=>process.argv.find(s=>s.startsWith("--"+key+"="))?.split("=")[1]??fallback;
const seed=Number(flag("seed","0")),first=Number(flag("first","0"));
const lower=BigInt(flag("lower","0")),upper=BigInt(flag("upper","30000000000000000000000000000000000"));
if(!Number.isSafeInteger(seed)||seed<0||!Number.isSafeInteger(first)||first<0||first>211||lower<0n||upper<=lower)
 throw Error("Invalid census scope");
const results=[];
function run(e,pLo,pHi,lower,upper,OUTPUT){

function nextCeiling(t,s,exps,height,lower){
 const degree=exps.reduce((x,y)=>x+y,0);
 let hi=kthRoot(height/(3n*t),degree);
 if(hi<lower)return lower-1n;
 const possible=z=>t*power(z,degree)<=s*exps.reduce((n,e)=>n*sigma(z,e),1n)+1n;
 if(!possible(lower))return lower-1n;
 return lastTrue(lower,hi,possible);
}
const sieve=2200000,composite=new Uint8Array(sieve+1),primes=[];
for(let p=3;p*p<=sieve;p+=2)if(!composite[p])for(let z=p*p;z<=sieve;z+=2*p)composite[z]=1;
for(let p=11;p<=sieve;p+=2)if(p!==13&&!composite[p]&&p%5!==4&&p%7!==6&&p%13!==12)primes.push(p);
function firstIndex(x){
 let l=0,h=primes.length;
 while(l<h){const m=Math.floor((l+h)/2);if(primes[m]<x)l=m+1;else h=m;}
 return l;
}
const count={pairs:0,thirds:0,positivePrefix:0,modGate:0,heightBand:0,noPlan:0,inverseSplits:0};
const byFirst=[];
const pos={direct:0n,inverse:0n};const hits=[];
const start=Date.now();
for(const p of primes){
 if(p>pHi)break;
 if(p<pLo)continue;
 const P=BigInt(p),T=35n*power(13n,e),S=32n*sigma(13n,e),t1=T*P,s1=S*(P+1n);
 if(t1<=s1||gcd(t1,s1)!==1n)continue;
 const capQ=nextCeiling(t1,s1,[1,1,2,2],upper,P+2n);
 if(capQ>BigInt(sieve))throw Error("Second-prime sieve does not cover endpoint");
 let thisThird=0,thisActive=0;
 for(let j=firstIndex(p+2);j<primes.length&&BigInt(primes[j])<=capQ;j++){
  const q=primes[j],Q=BigInt(q),t0=t1*Q,s0=s1*(Q+1n),D=t0-s0;
  if(D<=0n||gcd(t0,s0)!==1n)continue;
  // The third prime must itself leave the three-fresh-prime prefix deficient.
  const rMin=s0/D+1n>Q+2n?s0/D+1n:Q+2n;
  const capR=nextCeiling(t0,s0,[1,2,2],upper,rMin);
  if(rMin>capR)continue;
  if(capR>BigInt(sieve))throw Error("Third-prime sieve does not cover endpoint");
  count.pairs++;
  for(let k=firstIndex(Number(rMin));k<primes.length&&BigInt(primes[k])<=capR;k++){
   const r=primes[k],R=BigInt(r),t=t0*R,s=s0*(R+1n);
   count.thirds++;thisThird++;
   if(t<=s||gcd(t,s)!==1n)continue;
   count.positivePrefix++;
   if(!evenTerminalGate(t,s,2,2,[S,P+1n,Q+1n,R+1n]))continue;
   count.modGate++;
   const minV=R+2n;
   const band=equalPowerTerminalBand(t,s,2,minV,kthRoot(kthRoot(upper/(3n*t),2)+1n,2)-1n,lower,upper);
   if(!band)continue;
   count.heightBand++;thisActive++;
   const maxV=band.upperProduct/minV;
   const plan=reciprocalTerminalPlan(t,s,2,2,band.lo,band.hi,minV,maxV);
   if(!plan.direct&&!plan.inverse){count.noPlan++;continue;}
   if(plan.direct+plan.inverse<plan.pure)count.inverseSplits++;
   pos.direct+=plan.direct;pos.inverse+=plan.inverse;
   scanReciprocal(t,s,2,2,plan,{minV,maxV,minHeight:lower,maxHeight:upper},
      (u,v,arm)=>hits.push([p,q,r,String(u),String(v),arm]));
  }
 }
 byFirst.push({p,thirds:thisThird,heightBands:thisActive});
}
OUTPUT({e,scope:[pLo,pHi],band:[String(lower),String(upper)],count,positions:{direct:String(pos.direct),inverse:String(pos.inverse)},hits,byFirst,ms:Date.now()-start});

}
for(let e=1;105n*13n**BigInt(e)*11n**7n<=upper;e++){
 if(seed!==0&&seed!==e)continue;
 run(e,first||11,first||211,lower,upper,x=>results.push(x));
}
console.log(JSON.stringify(results,null,2));
if(results.some(r=>r.hits.length))process.exitCode=2;
