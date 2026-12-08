// Signed: Thing 2. Original three controls; plus a no-offset-bound control.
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

for(const [kr,kq,ks,kt,height] of [[80n,110n,130n,300n,1],[68n,110n,165n,400n,1],[80n,110n,130n,0n,2],[0n,175n,180n,190n,1],[66n,193n,197n,200n,1]]){
  const [r,q,s]=[kr,kq,ks].map(k=>next(k?P*k/100n:2n*P/3n+1n));
  const H0=P*r*q*s, S0=product([...f,r,q,s].map(p=>p+1n));
  const sr=height===1?r+1n:r*r+r+1n;
  const H=height===1?H0:H0*r, SH=S0/(r+1n)*sr;
  const t=kt?next(P*kt/100n):next(S0/(2n*H0-S0)+1n);
  const N=H*t, S=SH*(t+1n), E=S-2n*N;
  check(s<t && E>0n && [...f,q,s,t].every(p=>2n*(N/p)>S/(p+1n)));
  check(2n*(N/r)>S/sr*(height===1?1n:r+1n));
  check(2n*r>A-2n && 20n*r>13n*P && r<=B-2n);
  if(!kr)check(100n*r<67n*P && q-r>B-2n);
  const L0=3n*r+3n,L=3n*(r+q)+3n;
  const U0=B*(1n+r);
  check(r<=B-2n&&P-r<=B-2n&&P+r+B>=L0-1n);
  check(U0-L0+1n>=q && U0>=L-1n);
  const offsets=[0n,r,P,P+r],steps=[];
  let U=B*(1n+r+q);
  const add=(d,single=false)=>{
    check(U-L+1n>=(single?d:2n*d),"row width");
    steps.push([d,single,U]);U+=single?d:B*d;
  };
  add(P*r,true);add(P*q,true);add(s);add(P*s,true);add(r*q);add(r*s);add(q*s);add(r*q*s);
  if(height===2){add(r*r);add(r*r*q);add(r*r*s);add(r*r*q*s);}
  check(100n*U>=99n*H && U-2n>=2n*t && E<2n*H);
  const ceil=(m,d)=>m<=0n?0n:(m+d-1n)/d;
  function rep(T){
    if(T<=1n)return coreRep(T);
    if(T<L0){
      for(const o of offsets){
        const w=T-o;
        if(3n<=w&&w<=B){
          const tail=o===0n?[]:o===r?[r]:o===P?[P]:[P,r];
          return [...coreRep(w),...tail];
        }
      }
      throw Error("low target");
    }
    const representR=t=>{
      let u=(t-3n)/r;if(u>B)u=B;
      let w=t-r*u;
      check(3n<=u&&u<=B&&3n<=w&&w<=B,"r-row");
      return [...coreRep(w),...coreRep(u).map(x=>r*x)];
    };
    if(T<L)return representR(T);
    const out=[];
    for(let i=steps.length-1;i>=0;i--){
      const [d,single,v]=steps[i]; let k=ceil(T-v,d);if(!single&&k===2n)k=3n;
      check(k<=(single?1n:B)&&T-k*d>=L&&T-k*d<=v,"backtrack");
      if(single&&k)out.push(d);
      if(!single&&k)out.push(...coreRep(k).map(x=>x*d));
      T-=k*d;
    }
    let v=(T-L0)/q;if(v>B)v=B;
    const base=T-q*v;
    check(3n<=v&&v<=B&&L0<=base&&base<=U0,"q-row");
    return [...out,...representR(base),...coreRep(v).map(x=>q*x)];
  }
  let k=ceil(E-U,t);if(k===2n)k=3n;
  check(k<=U&&3n<=E-k*t&&E-k*t<=U);
  const out=[...rep(E-k*t),...rep(k).map(x=>t*x)];
  check(sum(out)===E && new Set(out).size===out.length && out.every(d=>0n<d&&d<N&&N%d===0n));
  console.log([BigInt(height),r,q,s,t,N,E,U,BigInt(out.length),k].map(String).join(" "));
}
