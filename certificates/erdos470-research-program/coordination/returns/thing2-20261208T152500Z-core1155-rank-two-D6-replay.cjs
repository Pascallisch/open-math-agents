function ck(x,m){if(!x)throw Error(m||"assert");}
const sieve=new Uint8Array(37346), pp=[];
for(let p=2;p<sieve.length;p++)if(!sieve[p]){pp.push(p);for(let m=p*p;m<sieve.length;m+=p)sieve[m]=1;}
const powers=(p,cap)=>{const v=[];for(let x=p;x<cap;x*=p)v.push(x);return v;};
const isPower=(n,p)=>{if(n<p)return false;while(n%p===0n)n/=p;return n===1n;};
const found=new Set();let pairs=0,nodes=0;
for(const p of pp){if(p<389||p>769)continue;
  for(const q of pp){if(q<=p)continue;if((p-385)*q>=385*(p-1))break;
    pairs++;
    const G=384*p*q-385*(p-1)*(q-1), C=384+(p-1)*(q-1);
    ck(G>0);
    for(const x of powers(p,Math.ceil(768*q/G))){
      if(G*x>=768*q)continue;nodes++;
      const a=BigInt(384*p*x-C),b=BigInt(G*x-384*q); if(b===0n){ck(a!==0n);continue;}
      if(a%b!==0n||!isPower(a/b,BigInt(q)))continue;
      const y=a/b;found.add([p,q,x,y,BigInt(x)*y].join(","));
    }
    for(const y of powers(q,Math.ceil(768*p/G))){
      if(G*y>=768*p)continue;nodes++;
      const a=BigInt(384*q*y-C),b=BigInt(G*y-384*p);if(b===0n){ck(a!==0n);continue;}
      if(a%b!==0n||!isPower(a/b,BigInt(p)))continue;
      const x=a/b;found.add([p,q,x,y,x*BigInt(y)].join(","));
    }
  }
}
emit({pairs,nodes,found:[...found]});
ck(pairs===14172&&nodes===1777&&found.size===1&&found.has("547,1291,547,1291,706177"));
function emit(x){console.log(JSON.stringify(x,(key,val)=>typeof val==="bigint"?val.toString():val));}
