// Signed: Thing 2 research draft. Independent Node 18+ audit.
// Uses an exact prime sieve and tests every prime s; no factorization or probable-prime test.
// Sole ordered integer completion has r=727*1925781601 and therefore fails.

const cap=543756290,B=32768, flags=new Uint32Array(Math.ceil((cap+1)/64)), ps=[];
const marked=i=>flags[i>>>6]&(1<<((i>>>1)&31));
for(let p=3;p*p<=cap;p+=2)if(!marked(p))for(let z=p*p;z<=cap;z+=2*p)flags[z>>>6]|=1<<((z>>>1)&31);
for(let p=389;p<=200000;p+=2)if(!marked(p))ps.push(p);
let pairs=0,trips=0,integers=[];
for(const pn of ps){const p=BigInt(pn),lb=p**4n;
 if(384n*(p+1n)**4n+1n<=385n*lb)break;
 for(const qn of ps){if(qn<=pn)continue; const q=BigInt(qn),base=p*q**3n;
  if(384n*(p+1n)*(q+1n)**3n+1n<=385n*base)break;
  const Sb=384n*(p+1n)*(q+1n),Fb=385n*p*q-Sb;
  if(Fb<=0n)continue;
  const start=Sb/Fb+1n,lo=Number(start>q?start:q+1n),hi=Number(2n*Sb/Fb+2n);
  if(hi<lo)continue;
  if(hi>cap)throw Error('cap');
  pairs++;
  const S=Number(Sb),F=Number(Fb),C=Sb*Sb+Fb*(Sb+1n),cs=[];
  for(let x=C;x;x>>=15n)cs.unshift(Number(x&32767n));
  if((F*hi-S)*B>=Number.MAX_SAFE_INTEGER)throw Error('precision');
  for(let s=lo|1;s<=hi;s+=2)if(!marked(s)){
    trips++;
    const d=F*s-S;
    let m=0;for(let i=0;i<cs.length;i++)m=(m*B+cs[i])%d;
    if(m!==0)continue;
    const den=Fb*BigInt(s)-Sb,num=Sb*BigInt(s+1)+1n;
    if(num%den!==0n)continue;
    const r=num/den;if(r>BigInt(s))integers.push([pn,qn,s,String(r)]);
  }
 }
}
console.log({pairs,trips,integers});
