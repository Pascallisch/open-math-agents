"use strict";
const H = 334327308492315994556868331522501109405319923070673n;
const S = 337541994150894980134074313910589794092818781700096n;
const p = 345874484812139n;
const cases = [
  ["trap", H, S, 59726406922559802838774n],
  ["square", H*p*p, S*(p*p+p+1n), 39264632242840641641517725174656502231n]
];
const primes = Array.from({length:1999}, (_,i)=>i+2).filter(isPrime);
function isPrime(p) {
  for(let d=2;d*d<=p;d++)if(p%d===0)return false;
  return p>1;
}
function mod(x,m) { return ((x%m)+m)%m; }
function gcd(a,b) {
  while(b) [a,b] = [b,a%b];
  return a;
}
function inverse(a,p) {
  let e=p-2, u=1;
  while(e) {
    if(e%2) u=u*a%p;
    e=Math.floor(e/2);
    a=a*a%p;
  }
  return u;
}
const encode = (_,v) => typeof v === "bigint" ? String(v) : v;
for(const [name,h,s,sourceR] of cases) {
  const A=104n*s, B=105n*h, d=B-A, y=A/d+2n;
  const K=B*(A-157n), T=157n*d;
  const L=K**4n+157n*A*(K-T)*(K*K+T*T);
  if(gcd(K,d)!==1n||gcd(L,157n*A*B*d)!==1n)throw Error("resultant gcd");
  const x = r => d*r**4n-A*(r**3n+r*r+r+1n);
  const W = r => K+T*r;
  const quotient = r => W(r)/x(r);
  for (const r of [y,y+1n,y+10n]) {
    if((T**4n*x(r)-d*L)%W(r)!==0n)throw Error("resultant");
    const identity = W(r)-B*(r-1n)*x(r);
    if(identity!==(d*r-B)*(157n-B*r**4n))throw Error("terminal identity");
  }
  let lo=y, hi=sourceR+1n;
  if (x(lo)>W(lo)||x(hi)<=W(hi)) throw Error("upper endpoint bracket");
  while(lo+1n<hi) {
    const mid=(lo+hi)/2n;
    if(x(mid)<=W(mid))lo=mid;
    else hi=mid;
  }
  const R=lo;
  const falls=r=>W(r)*x(r+1n)-W(r+1n)*x(r)>=x(r)*x(r+1n);
  lo=y;
  hi=R;
  if(!falls(y))hi=y;
  else {
    if(falls(R)) throw Error("split bracket");
    while(lo+1n<hi){
      const mid=(lo+hi)/2n;
      if(falls(mid))lo=mid;
      else hi=mid;
    }
  }
  const split=hi;
  const sieve=primes.map(l=>{
    const [a,b,f,k0,t]=[A,B,d,K,T].map(n=>Number(n%BigInt(l)));
    const bases=[],multipliers=new Set();
    for(let r=1;r<l;r++){
      const r2=r*r%l, r3=r2*r%l, r4=r3*r%l;
      const v=mod(f*r4-a*(r3+r2+r+1),l), w=(k0+t*r)%l;
      const terminal=mod(b*r4-157,l);
      if(v===0){
        if(w===0&&terminal===0){
          bases.push(r);
          for(let k=0;k<l;k++)multipliers.add(k);
        }
      } else if(terminal!==v) {
        bases.push(r);
        multipliers.add(w*inverse(v,l)%l);
      }
    }
    return {l,bases:[...bases],multipliers:[...multipliers].sort((a,b)=>a-b)};
  });
  if(process.argv.includes('--inverse-plan')||process.argv.includes('--direct-plan')) {
    console.log([name,A,B,d,K,T,y,split,R,quotient(split),sieve.length].join(' '));
    for(const row of sieve) { const a=process.argv.includes('--direct-plan')?row.bases:row.multipliers; console.log([row.l,a.length,...a].join(' ')); }
    continue;
  }
  const early=sieve.slice(0,13);
  const densityR=early.reduce((d,u)=>d*u.bases.length/u.l,1);
  const densityK=early.reduce((d,u)=>d*u.multipliers.length/u.l,1);
  const obstructions=sieve.filter(u=>!u.bases.length||!u.multipliers.length).map(u=>u.l);
  console.log(JSON.stringify({name,y,sourceR,R,kMax:quotient(y),split,direct:split-y,
    inverse:quotient(split),total:split-y+quotient(split),primesTested:sieve.length,
    obstructions,densityR,densityK,early},encode));
}

