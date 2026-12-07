#!/usr/bin/env node
// Signed: Thing 2. Standalone exact census of homogeneous exponent-two cofactors.
"use strict";
const assert = require("node:assert/strict");
const cap = Number(process.argv[2] ?? 262143);
assert(Number.isInteger(cap) && cap>=29 && cap<=1048575);
const mark=new Uint8Array(cap+1), primes=[];
for(let i=2;i<=cap;i++) if(!mark[i]){
 primes.push(i);
 if(i*i<=cap)for(let j=i*i;j<=cap;j+=i)mark[j]=1;
}
function fs(n){
 assert(Number.isSafeInteger(n) && n>0 && n<cap*cap);
 const f=[];
 for(const r of primes){
  if(r*r>n)break;
  if(n%r)continue;
  let a=0;while(n%r===0){n/=r;a++;}
  f.push([r,a]);
 }
 if(n>1)f.push([n,1]);
 return f;
}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function isqrt(n){
 if(n<2n)return n;
 let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}
}
const squareSum = r => r*r+r+1n;
const counts={residuePairs:0,denominatorProfile:0,zeroExtraPrime:0,oneExtraPrime:0,ratioMatches:0};
for(const p of primes){
 if(p<29 || p%3!==2)continue;
 for(let D=5;2*D*(D+1)<=p;D+=6){
  if(D*p%4!==3)continue;
  counts.residuePairs++;
  const h=(D*p-1)/2, A=2*h-D;
  const factors=fs(h), e3=factors[0]?.[0]===3?factors[0][1]:0;
  if(e3!==1 && e3!==2)continue;
  let k=9n,s=13n,tKnown=0n;
  let viable=true;
  for(const [r,e] of factors){
   if(r===3)continue;
   const R=BigInt(r);
   if (r%3===2){
    if(e!==2){viable=false;break;}
    k*=R*R;s*=squareSum(R);
   }else{
    if(e3===2 || tKnown || e>2){viable=false;break;}
    tKnown=R;
   }
  }
  if(!viable)continue;
  counts.denominatorProfile++;
  if(e3===2)counts.zeroExtraPrime++;else counts.oneExtraPrime++;
  const n=BigInt(A)*k, d=BigInt(h)*s, g=gcd(n,d), U=n/g,V=d/g;
  if(e3===2 ? U!==V : (
     V<4n ||
     (()=>{const t=isqrt(V);return t*t!==V || U!==squareSum(t) || t%3n!==1n || (tKnown && t!==tKnown);})()
     )) continue;
  // Surviving ratios are conservative: prime t, prime q, freshness and strict deletions
  // are deliberately not required here. A zero count settles the larger finite superset.
  counts.ratioMatches++;
  console.log("RATIO MATCH",D,p,h,A,U.toString(),V.toString());
 }
}
console.log(JSON.stringify({cap,counts}));
