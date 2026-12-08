// Constructive controls for Thing 2's four-block midrange theorem.
const check=(x,m)=>{if(!x)throw Error(m||"assertion");};
const sum=xs=>xs.reduce((x,y)=>x+y,0n), product=xs=>xs.reduce((x,y)=>x*y,1n);
const prime=n=>{if(n<2n||n%2n===0n)return n===2n;for(let d=3n;d*d<=n;d+=2n)if(n%d===0n)return false;return true;};
const next=n=>{n|=1n;while(!prime(n))n+=2n;return n;};
const f=[3n,5n,7n,11n,547n,1291n], P=product(f), B=P-9n, A=1146n*548n*1292n;
const core=f.reduce((z,p)=>[...z,...z.map(x=>p*x)],[1n]).filter(d=>d!==P).sort((a,b)=>a<b?-1:1);
function merge(xs){
  const out=[];
  for(const [a,b] of xs.sort((x,y)=>x[0]<y[0]?-1:x[0]>y[0]?1:0)){
    const t=out.at(-1);
    if(t&&a<=t[1]+1n){if(b>t[1])t[1]=b;}else out.push([a,b]);
  }
  return out;
}
const states=[[[0n,0n]]];
for(const d of core){let z=states.at(-1);states.push(merge([...z,...z.map(([a,b])=>[a+d,b+d])]));}
const has=(z,t)=>z.some(([a,b])=>a<=t&&t<=b);
function coreRep(t){const out=[];check(has(states.at(-1),t),"proper prefix support");
  for(let i=core.length-1;i>=0;i--){if(!has(states[i],t)){out.push(core[i]);t-=core[i];}}
  check(t===0n);return out;
}
check(states.at(-1).some(([a,b])=>a<=3n&&b>=B));check(f.every(prime)&&P===815634435n);


for(const [ur,uq,us,ut,height] of [[1005n,1015n,1040n,8000n,1],[1070n,1190n,1310n,1600n,1],[1005n,1015n,1040n,0n,2]]){
  const [r,q,s]=[ur,uq,us].map(k=>next(P*k/1000n));
  const H0=P*r*q*s, S0=product([...f,r,q,s].map(p=>p+1n));
  const sr=height===1?r+1n:r*r+r+1n;
  const H=height===1?H0:H0*r, SH=S0/(r+1n)*sr;
  const t=ut?next(P*ut/1000n):next(S0/(2n*H0-S0)+1n);
  const N=H*t, S=SH*(t+1n), E=S-2n*N;
  check(s<t && E>0n && [...f,q,s,t].every(p=>2n*(N/p)>S/(p+1n)));
  check(2n*(N/r)>S/sr*(height===1?1n:r+1n));
  check(r>P-11n && 3n*r<4n*P && 100n*q<151n*P && 100n*s<205n*P);
  const delta=q-r,L=12n*r+3n*delta+3n;
  const vmin=k=>k-B>3n?k-B:3n,vmax=k=>k-3n<B?k-3n:B;
  const low=k=>k*r+vmin(k)*delta+3n,oldHigh=k=>k*r+vmax(k)*delta+B,high=k=>oldHigh(k)+P;
  let U=high(2n*B-12n);
  check(low(12n)===L&&oldHigh(12n)-L+1n>=P);
  const steps=[];
  const add=(d,single=false)=>{
    check(U-L+1n>=(single?d:2n*d),"row width");
    steps.push([d,single,U]);U+=single?d:B*d;
  };
  add(P*r,true);add(P*q,true);add(s);add(P*s,true);add(r*q);add(r*s);add(q*s);add(r*q*s);
  if(height===2){add(r*r);add(r*r*q);add(r*r*s);add(r*r*q*s);}
  check(100n*U>=99n*H && U-L+1n>=2n*t && E<2n*H);
  const ceil=(m,d)=>m<=0n?0n:(m+d-1n)/d;
  function lowRep(T,primes){
    function search(i,x){
      if(i===primes.length){
        if(x>=P&&has(states.at(-1),x-P))return [P,...coreRep(x-P)];
        if(has(states.at(-1),x))return coreRep(x);
      }else{
        const d=primes[i];
        for(let k=0n;k*d<=x;k++){if(k===2n)continue;const ans=search(i+1,x-k*d);
          if(ans)return [...ans,...coreRep(k).map(e=>e*d)];
        }
      }
      return null;
    }
    return search(0,T);
  }
  function rep(T){
    if(T<L){const ans=lowRep(T,[r,q,s]);check(ans!==null,"low repair");return ans;}
    const out=[];
    for(let i=steps.length-1;i>=0;i--){
      const [d,single,v]=steps[i]; let k=ceil(T-v,d);if(!single&&k===2n)k=3n;
      check(k<=(single?1n:B)&&T-k*d>=L&&T-k*d<=v,"backtrack");
      if(single&&k)out.push(d);
      if(!single&&k)out.push(...coreRep(k).map(x=>x*d));
      T-=k*d;
    }
    let a=12n,b=2n*B-12n;
    while(a<b){const m=(a+b)/2n;if(high(m)<T)a=m+1n;else b=m;}
    const k=a,p=T>oldHigh(k)?P:0n;T-=p;
    check(T>=low(k)&&T<=oldHigh(k),"slab");
    if(p)out.push(P);
    const v=vmin(k)+ceil(T-(k*r+vmin(k)*delta+B),delta);
    const u=k-v,w=T-k*r-v*delta;
    check(vmin(k)<=v&&v<=vmax(k)&&3n<=w&&w<=B);
    return [...out,...coreRep(w),...coreRep(u).map(x=>r*x),...coreRep(v).map(x=>q*x)];
  }
  const verify=(out,target)=>check(sum(out)===target && new Set(out).size===out.length && out.every(d=>0n<d&&d<N&&N%d===0n));
  let k=ceil(E-U,t);if(k===2n)k=3n;
  check(k<=U&&L<=E-k*t&&E-k*t<=U);
  const out=[...rep(E-k*t),...rep(k).map(x=>t*x)];
  verify(out,E);
  check(12n<=s-r&&s-r<=B-2n);
  const samples=[r+3n,r+q+3n,3n*r+3n,4n*r+3n,6n*r+3n,9n*r-1n,L-1n];
  for(const target of samples){const ans=lowRep(target,[r,q,s,t]);check(ans!==null);verify(ans,target);}
  console.log([BigInt(height),r,q,s,t,N,E,U,BigInt(out.length),k].map(String).join(" "));
}
