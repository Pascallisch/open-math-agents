// Thing 2: constructive squarefree controls for the asymmetric three-block repair.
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
for(const [kr,kq,ks] of [[55n,159n,161n],[52n,106n,107n]]){
  const [r,q,s]=[kr,kq,ks].map(k=>next(P*k/100n)), all=[...f,r,q,s];
  const N=product(all), S=product(all.map(p=>p+1n)), E=S-2n*N, H=P*r*q;
  check(E>0n && all.every(p=>2n*(N/p)>S/(p+1n)));
  check(2n*r>A-2n && q>A-2n && 5n*r<3n*P);
  const L=3n*r+3n, u0=B*(r+1n), u1=u0+B*q, U=u1+B*r*q;
  check(u0-L+1n>=2n*q && u1-L+1n>=2n*r*q && U===B*(r+1n)*(q+1n));
  function one(t,d,lo,hi){
    const amin=t<=hi?0n:(t-hi+d-1n)/d;
    const k=amin===2n?3n:amin;
    check(k<=B && lo<=t-k*d && t-k*d<=hi,"rectangle stage");
    return [k,t-k*d];
  }
  function rep(t){
    if(t<L){
      if(t<=B)return coreRep(t);
      if(t<=r+B)return [r,...coreRep(t-r)];
      return [P,...coreRep(t-P)];
    }
    let k1,k2;
    [k2,t]=one(t,r*q,L,u1);
    [k1,t]=one(t,q,L,u0);
    const k=(t-3n)/r>B?B:(t-3n)/r;
    check(3n<=k && k<=B && t-k*r>=3n && t-k*r<=B);
    return [...coreRep(t-k*r),...coreRep(k).map(x=>r*x),
            ...coreRep(k1).map(x=>q*x),...coreRep(k2).map(x=>r*q*x)];
  }
  let out;
  if(E<=U)out=rep(E);
  else {
    check(2n*s<=U-2n && E<2n*H && E===product(f.map(p=>p+1n))*(r+1n)*(q+1n)-s*(2n*H-product(f.map(p=>p+1n))*(r+1n)*(q+1n)));
    let k=(E-U+s-1n)/s;
    if(k===2n)k=3n;
    check(k<=U && 3n<=E-s*k && E-s*k<=U);
    out=[...rep(E-s*k),...rep(k).map(x=>s*x)];
  }
  check(sum(out)===E && new Set(out).size===out.length && out.every(d=>0n<d&&d<N&&N%d===0n));
  console.log([r,q,s,N,E,U,BigInt(out.length),out.some(d=>d%s===0n)].map(String).join(" "));
}
