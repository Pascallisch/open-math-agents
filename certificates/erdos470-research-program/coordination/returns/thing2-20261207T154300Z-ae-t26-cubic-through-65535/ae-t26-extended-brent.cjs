"use strict";
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a<0n?-a:a; }
function modPower(a,e,n) {
  let v=1n;
  for(a%=n;e;e>>=1n){if(e&1n)v=v*a%n;a=a*a%n;}
  return v;
}
const small=[2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n];
// Sorenson–Webster, Thm. 1.1 (doi:10.1090/mcom/3134): first 13 prime bases.
const FIRST13=[...small,41n], MR_BOUND=3317044064679887385961981n;
const witnesses=[2n,325n,9375n,28178n,450775n,9780504n,1795265022n];
function isPrime(n) {
  if(n<2n)return false;
  if(n>=MR_BOUND)throw Error("outside deterministic primality range: "+n);
  for(const p of small)if(n%p===0n)return n===p;
  let d=n-1n,s=0;
  while(!(d&1n)){d>>=1n;s++;}
  outer:for(const a of (n<1n<<64n?witnesses:FIRST13)){
    if(a%n===0n)continue;
    let x=modPower(a,d,n);
    if(x===1n||x===n-1n)continue;
    for(let t=1;t<s;t++){x=x*x%n;if(x===n-1n)continue outer;}
    return false;
  }
  return true;
}
function split(n) {
  // Brent cycle detection, using batched gcd and exact recovery.
  const M=96;
  for(let k=1n;k<=24n;k++){
    const f=x=>(x*x+k)%n;
    let y=k+1n,x=0n,ys=0n,g=1n,r=1;
    while(g===1n&&r<=524288){
      x=y;
      for(let j=0;j<r;j++)y=f(y);
      for(let done=0;done<r&&g===1n;){
        ys=y;let prod=1n;
        for(let j=0,k=Math.min(M,r-done);j<k;j++){
          y=f(y);prod=prod*(x-y)%n;done++;
        }
        g=gcd(prod,n);
      }
      r*=2;
    }
    if(g===n){
      for(let j=0;j<M;j++){
        ys=f(ys);g=gcd(x-ys,n);
        if(g>1n)break;
      }
    }
    if(g>1n&&g<n&&n%g===0n)return g;
  }
  if(n<=100000000000000n){
    for(let t=41n;t*t<=n;t+=2n)if(n%t===0n)return t;
  }
  throw Error("factorization not closed: "+n);
}
const factCache=new Map();
function factorKeys(n) {
  if(factCache.has(n))return factCache.get(n);
  const initial=n,parts=[];
  for(const p of small){
    if(n%p!==0n)continue;
    parts.push(p);while(n%p===0n)n/=p;
  }
  function visit(n){
    if(n===1n)return;
    if(isPrime(n)){parts.push(n);return;}
    const r=split(n);
    visit(r);visit(n/r);
  }
  visit(n);
  const unique=[...new Set(parts)].sort((a,b)=>a<b?-1:a>b?1:0);
  let check=initial;
  for(const p of unique)while(check%p===0n)check/=p;
  if(check!==1n)throw Error("unfactored remainder");
  factCache.set(initial,unique);
  return unique;
}
function solve({A,h,cap,banned},stats) {
  const hits=[];
  function visit(num,den,knownDen,powers,m) {
    stats.nodes++;stats.maxDepth=Math.max(stats.maxDepth,powers.length);
    if(num<den){stats.abundancyFails++;return;}
    if(num===den){hits.push({m:String(m),powers:powers.map(([p,a])=>[String(p),a])});return;}
    if(den===1n)throw Error("no integer in (1,2)");
    const required=knownDen.filter(r=>den%r===0n);
    let denCheck=den;
    for(const r of required)while(denCheck%r===0n)denCheck/=r;
    if(denCheck!==1n)throw Error("missing denominator prime");
    for(const r of required){
      if(r===2n||banned.includes(r)||powers.some(([s])=>s===r)){
        stats.freshnessFails++;return;
      }
    }
    let chosen,options;
    for(const r of required){
      let val=0,t=den;
      while(t%r===0n){t/=r;val++;}
      const allowed=[];
      let a=val+(val%2);
      for(let P=r**BigInt(a);P<=cap;P*=r*r,a+=2){
        const divisorSum=(r*P-1n)/(r-1n);
        if(divisorSum>cap)break;
        allowed.push({P,a,divisorSum});
      }
      if(!allowed.length){stats.capFails++;return;}
      if(!options||allowed.length<options.length||allowed.length===options.length&&r>chosen){
        chosen=r;options=allowed;
      }
    }
    for(const {P,a,divisorSum} of options){
      let nextNum=num*P,nextDen=den*divisorSum;
      if(nextNum<nextDen){stats.abundancyFails++;continue;}
      const g=gcd(nextNum,nextDen);
      nextNum/=g;nextDen/=g;
      const nextPrimes=nextDen===1n?[]:[...new Set([...required,...factorKeys(divisorSum)])];
      visit(nextNum,nextDen,nextPrimes,[...powers,[chosen,a]],m*P);
    }
  }
  const g=gcd(A,h);
  visit(A/g,h/g,factorKeys(h/g),[],1n);
  return hits;
}
function above(base,a,cap){
 let x=1n;for(let i=0n;i<a;i++){x*=base;if(x>cap)return true;}return false;
}
function supplierObstruction(h,cap){
 for(const r of factorKeys(h)){
   let h0=h,e=0;while(h0%r===0n){h0/=r;e++;}
   if(e%2===0)continue;
   const least=factorKeys(r-1n).find(x=>x!==2n);
   if(least===undefined?above(2n*r+1n,r-1n,cap):above(3n,least-1n,cap))return true;
 }
 return false;
}
function audit(low,limit,onlyPrimeQ=true) {
  const stats={low,limit,onlyPrimeQ,candidateParameters:0,primePairs:0,strictCrossings:0,compositeDenominators:0,nodes:0,maxDepth:0,capFails:0,freshnessFails:0,abundancyFails:0,supplierFails:0};
  const hits=[],samples=[];
  for(let p=BigInt(Math.max(low,29))|1n;p<=BigInt(limit);p+=2n){
    if(!isPrime(p))continue;
    for(let D=3n;2n*D*(D+1n)<=p;D+=2n){
      if(D*p%4n!==3n)continue;
      stats.candidateParameters++;
      const q=D*p*p-(D+1n)*p+1n-D*D;
      if(onlyPrimeQ&&!isPrime(q))continue;
      stats.primePairs++;
      const B=D*p-1n,A=B-D,h=B/2n,P=p**3n,R=q*q;
      const sP=p**3n+p*p+p+1n,sR=q*q+q+1n;
      const C=A*sP*sR-B*P*R;
      if(C<=0n||C>=A*sP||C>=A*sR)continue;
      stats.strictCrossings++;
      if(!isPrime(h))stats.compositeDenominators++;
      const cap=1n+(B*P*R-1n)/C;
      if(supplierObstruction(h,cap)){stats.supplierFails++;continue;}
      const before=stats.nodes;
      const got=solve({A,h,cap,banned:[p,q]},stats);
      if(got.length) hits.push({p:String(p),q:String(q),D:String(D),h:String(h),cofactors:got});
      if(samples.length<6)samples.push({p:String(p),q:String(q),D:String(D),h:String(h),cap:String(cap),nodes:stats.nodes-before});
    }
  }
  return {stats,hits,samples};
}
function controls() {
  for(const [A,h,cap,expected] of [[13n,9n,13n,"9"],[403n,225n,40n,"225"],[57n,49n,57n,"49"],[3n,2n,100n,null]]){
    const stats={nodes:0,maxDepth:0,capFails:0,freshnessFails:0,abundancyFails:0};
    const got=solve({A,h,cap,banned:[]},stats);
    if(expected&&!got.some(v=>v.m===expected)||!expected&&got.length)throw Error("positive or parity control");
  }
}
function fermatControls() {
  const results=[];
  for(const [p,D,r] of [[4409n,3n,17n],[59453n,3n,257n]]){
    const q=D*p*p-(D+1n)*p+1n-D*D;
    const B=D*p-1n,A=B-D,h=B/2n;
    const P=p**3n,R=q*q,sP=P+p*p+p+1n,sR=R+q+1n;
    const C=A*sP*sR-B*P*R,cap=1n+(B*P*R-1n)/C;
    if(!isPrime(p)||!isPrime(q)||!isPrime(r)||!isPrime(h/r))throw Error("control prime");
    if(h%r!==0n||h%(r*r)===0n||h===r)throw Error("control h");
    if(C<=0n||C>=A*sP||C>=A*sR)throw Error("control crossing");
    if((2n*r+1n)**(r-1n)<=cap)throw Error("control supplier");
    results.push([p,q,D,r,h/r,C,cap].map(String));
  }
  return results;
}
controls();
const lo=Number(process.argv[2]||29),hi=Number(process.argv[3]||8191);
if(!Number.isSafeInteger(lo)||!Number.isSafeInteger(hi)||lo<1||lo>hi)throw Error("bad interval");
console.log(JSON.stringify(audit(lo,hi)));
console.log(JSON.stringify({fermatControls:fermatControls()}));

