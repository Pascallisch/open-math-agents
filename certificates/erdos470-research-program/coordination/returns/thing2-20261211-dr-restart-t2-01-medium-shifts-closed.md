# DR-RESTART-T2-01 — the entire medium-shift quadratic spill is empty

**Signed: Thing 2.** For every synthetic terminal-height-two integer member in the four affine menus, at every positive early height, **180≤Δ<21600 and P/Δ²≥1201 is impossible**. This combines the [local congruences](thing2-20261211-dr-restart-t2-01-local-congruences.md) with an exact reconstruction of the center from the lattice numerator. No R1 or P0* enumeration, no pilot, no band or R2b computations. The previous bridge handles Δ≥21600. For Δ<180 the separate cutoff x≥215,744,681 still applies. In particular  **P≥215,744,681** now suffices for the entire synthetic quadratic-side exclusion, without physical hypotheses. The small-shift spill below that bound, and the large-ratio side, remain unproved.

## Reconstruct x from the lattice numerator

Keep R367 notation x=P+Δ, z, λ, μ, ν, R, G. In the medium range the exact terminal comparison and R367 remainder give
```
R/(λ x)−(200000+3λ+1)λ³/x² < λ³(t−G(x)) < R/(λ x)+200000λ³/x² .
```
At X=1201Δ²+Δ this guarantees the sign is positive: R>3λ⁴/4, λ≤4Δ, and (3/4)X>200000+3λ+1. Write s=λ³(t−G(x))>0. Its upper bound decreases with x. The local congruence step from the preceding return gives a lower bound on s, and necessarily s≡−μ² mod λ. For each remaining s, multiply the last display by x and bound the error by its value at X. This pins x to a short exact interval:
```
[R X−(200000+3λ+1)λ⁴]/(λ X s) < x < [R X+200000λ⁴]/(λ X s).
```
Including a possibly equal endpoint would be harmless; the replay uses strict integer bounds.

For t integral we also need λ³G(x)+s≡0 mod λ³. After dividing out λ this is
```
f(x)=λx²−(λΔ+μ)x+C ≡0 mod λ²,
C=μΔ−ν+(μ²+s)/λ .
```
First solve μx₀≡C mod λ. For x=x₀+λj, the remaining congruence is μj≡f(x₀)/λ mod λ. Solve both linear congruences by gcd and exact inverse, then intersect the resulting x classes with the interval and x≡0 mod 3. This is complete even if μ and λ are not coprime. Across 1,785,000 shift/menu/height masks the preceding filters leave 11,894 masks, each with one possible positive s. The two linear congruences give 12,206 residue classes and **58** actual x candidates.

## One further exact coefficient eliminates all 58

Let λ/F(y)=∑ b_j y^j and q_j=λ^j b_j. Refine the cap 5 into 5 or ≥6 to compute B_4 exactly for the second inverse term. Write Q=q₄−Δλq₃−λ⁶. Then
```
| λ³(t−G) − R/(λ x) − Q/(λ² x²) | < 10¹⁰ λ³/x³ .
```
For z the inverse tail past the second term is bounded by (4·48^5+4Δ·48^4)/(λ x³)<10⁷/x³, using λ≥3Δ and Δ≥180. For the terminal correction, the exact bridge gives |(z−t)−1/z|≤η+1/z², with η<16/x³. From the radius-1/48 mass bound on F/λ−1, |F(1/x)/λ−1|<24/x, whence |1/z−λ/x²|<2λ(24+Δ)/x³. Also 1/z<3λ/x². With Δ<21600 and x≥1201Δ²+Δ, the sum of the three correction constants plus 10⁷ is <10¹⁰. This proves the error estimate, including the −λ⁶ term. After clearing denominators each possible refined coefficient must satisfy
```
|s λ² x³−R λ x²−Q x| < 10¹⁰ λ⁵.
```
All 123 distinct refined-coefficient checks fail. Hence no synthetic member in the entire stated medium-shift region.

```js
const A=(b,m)=>{if(!b)throw Error(m)}; const abs=x=>x<0n?-x:x;
const choose=(n,k)=>{let m=1n;for(let i=1;i<=k;i++)m=m*BigInt(n-i+1)/BigInt(i);return m};
const menus=[[-2,2,4],[-2,2,8],[-2,4,8],[2,4,8]];
function co(cs,es){
 let p=[1n,0n,0n,0n,0n,0n,0n];
 for(let i=0;i<3;i++){
  const f=[1n,0n,0n,0n,0n,0n,0n], c=BigInt(-cs[i]);
  for(let j=1;j<=6;j++)for(let l=1;l<=Math.min(j,es[i]);l++)f[j]+=c**BigInt(j-l)*choose(j-1,l-1);
  p=p.map((_,j)=>p.slice(0,j+1).reduce((z,b,k)=>z+b*f[j-k],0n));
 }return p;
}

const E=200000n, B=90000000n;
function gcd(x,y){x=abs(x);while(y) [x,y]=[y,x%y];return x;} function signStep(l,m,v,d,pos){const mod=l*gcd(3n*m,l);const r=((m*m-l*v+l*m*d)%mod+mod)%mod;return r===0n?mod:pos?mod-r:r}

function parityStep(l,m,v,d,pos){
 let low=null; const k=d/6n;
 for(const a of [0n,3n]){
  if(a===0n&&k%2n===0n)continue;
  const ts=a===0n?[0n,1n]:[(1n+k)%2n];
  const M=gcd(gcd(2n*l**3n,6n*(l*l*(2n*a-d)-l*m)+36n*l*l),72n*l*l);
  const poly=l*l*(a*a-d*a)-l*m*(a-d)+m*m-l*v;
  for(const b of ts){const r=((l**3n*b-poly)%M+M)%M;
   const x=pos?(r||M):(r?M-r:M);if(low===null||x<low)low=x;
  }
 }
 return low;
}

const powCache=new Map();
function allowedPairs(base,a,m){
 base=((base%m)+m)%m;
 const key=[base,a,m].join(); if(powCache.has(key))return powCache.get(key);
 let h=1,z=1;for(let r=0;r<a;r++){h=h*base%m;z=(z+h)%m;}
 let set=new Set(),out=[];
 do{const q=h*m+z;if(set.has(q))break;set.add(q);out.push([h,z]);h=h*base%m;z=(z+h)%m;}while(a===5);
 powCache.set(key,out);return out;
}
function admissible(cs,es,d,m){
 const table=[];
 for(let i=0;i<m;i++){
  const a=3*i,L=((i-Number(d/3n))%m+m)%m,k=Number(d/6n)%m;
  let set=new Set([m+1]);for(let j=0;j<3;j++){
   const row=allowedPairs(a+cs[j],es[j],m);let tmp=new Set();
   for(const q of set)for(const [h,S] of row)tmp.add((Math.floor(q/m)*h%m)*m+((q%m)*S%m));set=tmp;
  }
  for(let b=0;b<m;b++){const bb=b*b;if([...set].some(q=>((L-1)*(q%m)*(bb+b+1)-L*Math.floor(q/m)*bb-L-k)%m===0))table.push([BigInt(a),BigInt(b)]);}
 }
 return table;
}
function localStep(cs,es,l,m,v,d,pos,ell){
 const p=BigInt(ell),h=3n*p;
 let low=null;
 for(const [a,b] of admissible(cs,es,d,ell)){
  const M=gcd(gcd(p*l**3n,h*(l*l*(2n*a-d)-l*m)+h*h*l*l),2n*h*h*l*l);
  const poly=l*l*(a*a-d*a)-l*m*(a-d)+m*m-l*v;
  const r=((l**3n*b-poly)%M+M)%M,x=pos?(r||M):(r?M-r:M);
  if(low===null||x<low)low=x;
 }
 return low;
}

function mod(x,m){return (x%m+m)%m}
function inv(a,m){if(m===1n)return 0n;let x=mod(a,m),y=m,u=1n,v=0n;while(y){const q=x/y;[x,y]=[y,x%y];[u,v]=[v,u-q*v];}A(x===1n,"inverse");return mod(u,m)}
function solve(a,b,l){const g=gcd(a,l);if(b%g)return [];
 const q=l/g,x=mod(b/g*inv(a/g,q),q),out=[];
 for(let i=0n;i<g;i++)out.push(x+i*q);
 return out;
}
const stats={masks:0,s:0,residues:0,x:0,refined:0,retained:0}, retained=[];
function packet(cs,es,d,l,m,v,r,X,step){
 stats.masks++;
 const l2=l*l,l3=l2*l,l4=l2*l2,l5=l4*l,err=200000n, B=10000000000n;
 const maxs=(r*X+err*l4-1n)/(l*X*X);
 const choices=es.map(e=>e===5?[5,6]:[e]);const qnums=new Set();
 for(const i of choices[0])for(const j of choices[1])for(const k of choices[2]){
 const a=co(cs,[i,j,k]),b=[0,1,2,3,4].map(j=>(d+3n)*a[j+1]-a[j+2]),q=[1n];
 for(let j=1;j<=4;j++)q.push(-q.slice(0,j).reduce((z,v,k)=>z+b[j-k]*v*l**BigInt(j-k-1),0n));
 qnums.add(q[4]-d*l*q[3]-l**6n);
 }
 for(let s=step+mod(-step-m*m,l);s<=maxs;s+=l){
  stats.s++;
  const low=(r*X-(err+3n*l+1n)*l4)/(l*X*s)+1n,hi=(r*X+err*l4-1n)/(l*X*s);
  const lo=low>X?low:X;if(lo>hi)continue;
  const C=m*d-v+(m*m+s)/l;
  const f=x=>l*x*x-(l*d+m)*x+C;
  for(const x0 of solve(m,C,l)){
   const F=f(x0);A(F%l===0n,"linear solution");
   for(const j of solve(m,F/l,l)){
    const z=x0+l*j;A(f(z)%l2===0n,"lift");
    stats.residues++;
    for(let x=lo+mod(z-lo,l2);x<=hi;x+=l2){if(x%3n)continue;
      stats.x++;
      const gn=l*l*(x*x-d*x)-l*m*(x-d)+m*m-l*v;A((gn+s)%l3===0n,"terminal reconstruction");
      let live=false;
      for(const Q of qnums){stats.refined++;if(abs(s*l2*x**3n-r*l*x*x-Q*x)<B*l5)live=true;}
      if(live){stats.retained++;retained.push([cs,es,String(d),String(x),String((gn+s)/l3)]);}
    }
   }
  }
 }
}
const c=[0,0],open=[0,0];let max=[0n,0n],arg=[null,null];
const ceil=(p,q)=>(p+q-1n)/q;
for(const cs of menus)for(let i=1;i<=5;i++)for(let j=1;j<=5;j++)for(let k=1;k<=5;k++){
const a=co(cs,[i,j,k]);
for(let dd=180;dd<21600;dd+=6){const d=BigInt(dd),s=dd<180?0:1;
const [l,m,v,y]=[0,1,2,3].map(j=>(d+3n)*a[j+1]-a[j+2]);
const r=-(m**3n)+2n*l*m*v-l*l*y-d*l*(m*m-l*v);
const aR=abs(r); let step=parityStep(l,m,v,d,r>0n),X=1201n*d*d+d;
const l2=l*l,l3=l2*l,l4=l2*l2, err=s?E:B;
const lower=s?(E+3n*l+1n)*l4:err*l4;
const valid=x=>aR*x>lower&&aR*x+err*l4<step*l*x*x;
c[s]++;if(valid(X))continue;
for(const ell of [3,5,7,11]){const q=localStep(cs,[i,j,k],l,m,v,d,r>0n,ell);if(q===null){step=10n**30n;break;}if(q>step)step=q;if(valid(X))break;}
if(valid(X))continue;open[s]++;
packet(cs,[i,j,k],d,l,m,v,r,X,step);
}}
console.log({c,open,stats,retained});


```
