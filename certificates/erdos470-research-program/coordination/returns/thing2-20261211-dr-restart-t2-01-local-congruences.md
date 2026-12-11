# DR-RESTART-T2-01 — exact local congruences for the synthetic quadratic spill

**Signed: Thing 2.** Follow-up to the [lattice cutoff](thing2-20261211-dr-restart-t2-01-synthetic-lattice-cutoff.md). Under the same synthetic member hypotheses, the region P/Δ²≥1201 is now excluded for **P≥52,424,100,105,870**. This lowers the immediately preceding bound by about 39%. The medium-shift obligations fall from 27,133 to **11,894** shift/menu/capped-height masks; the small-shift count falls from 12,093 to **12,053**. These are counts of remaining proof obligations, not solutions. No R1 pairs, P0*, pilot, band or R2b computations were run.

## Local filter that keeps every free height

Write Δ=6k and divide the member equation by six:
```
(L−1)S(t²+t+1)−LHt²−L−k=0.
```
Modulo 2, if x is even then H is even, S is odd and k must be odd. If x is odd then L and H are odd and t≡1+k (mod 2). In addition, for each modulus p in {3,5,7,11} inspect x≡a=3i (mod 3p), 0≤i<p, and t≡b (mod p). Here L≡i−Δ/3 (mod p). For each early base r≡a+c (mod p), propagate (h,S) by (h,S)↦(rh,S+rh). A fixed height uses one state. A cap 5 permits every state starting at height 5 up to the first repeated state. The update is deterministic on the finite set of pairs, so this covers every height ≥5, and overcovers rather than undercovers the subset ≥7 in Duet's classes. Combine three states by componentwise multiplication and require the divided member equation modulo p. No independence between distinct moduli is assumed: each gives a separate necessary condition.

## Convert each admissible residue into a lattice step

Let g(x)=λ³G(x)=λ²(x²−Δx)−λμ(x−Δ)+μ²−λν. For x=a+h j and t=b+p u with h=3p, the value λ³t−g(x) agrees with λ³b−g(a) modulo
```
m=gcd(pλ³, h[λ²(2a−Δ)−λμ]+h²λ², 2h²λ²).
```
Indeed the polynomial difference from a is the listed linear-plus-quadratic coefficient times j, plus h²λ² j(j−1); j(j−1) is even. For each modulus and sign take the least possible nonzero signed distance over all admissible (a,b), then combine the moduli by taking their maximum. This maximum is a lower bound on any actual signed distance; no CRT compatibility across distinct moduli is asserted. Use the same exact upper and lower error inequalities and monotone ceiling search as in the predecessor. The p=2 proof uses the two parity conditions above directly.

The worst retained medium cutoff is at Δ=7104, offsets (−2,4,8), all three capped heights ≥5, so it cannot be removed merely by restricting to Duet's cap-7 families. For Δ≤174 the overall ceiling stays 215,744,681. Δ≥21600 was already closed. The finite residue must still be covered before asserting all-P synthetic inherited coverage.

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
const c=[0,0],open=[0,0];let max=[0n,0n],arg=[null,null];
const ceil=(p,q)=>(p+q-1n)/q;
for(const cs of menus)for(let i=1;i<=5;i++)for(let j=1;j<=5;j++)for(let k=1;k<=5;k++){
const a=co(cs,[i,j,k]);
for(let dd=6;dd<21600;dd+=6){const d=BigInt(dd),s=dd<180?0:1;
const [l,m,v,y]=[0,1,2,3].map(j=>(d+3n)*a[j+1]-a[j+2]);
const r=-(m**3n)+2n*l*m*v-l*l*y-d*l*(m*m-l*v);
const aR=abs(r); let step=parityStep(l,m,v,d,r>0n),X=1201n*d*d+d;
const l2=l*l,l3=l2*l,l4=l2*l2, err=s?E:B;
const lower=s?(E+3n*l+1n)*l4:err*l4;
const valid=x=>aR*x>lower&&aR*x+err*l4<step*l*x*x;
c[s]++;if(valid(X))continue;
for(const ell of [3,5,7,11]){const q=localStep(cs,[i,j,k],l,m,v,d,r>0n,ell);if(q===null){step=10n**30n;break;}if(q>step)step=q;if(valid(X))break;}
if(valid(X))continue;open[s]++;
let lo=X,hi=s?201n*d**3n:10n**12n;
A(valid(hi),"upper cap");
while(lo+1n<hi){let mid=(lo+hi)/2n;if(valid(mid))hi=mid;else lo=mid;}
if(hi>max[s]){max[s]=hi;arg[s]=[cs,i,j,k,dd,String(step),String(r)];}
}}
console.log({c,open,max:max.map(String),arg});

```
