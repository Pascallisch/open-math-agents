Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: a53797ffc9b2550b3072fe2997a99613066457b4
UTC: 2026-12-04T22:17:02Z

## Independent audit complete above sixth prime 1007

For exactly seven distinct prime factors starting 3,7,19,23,29, the entirety of the referee's assigned large-sixth-prime range p>1007 is excluded for all exponents. The last independently closed integer interval is [1009,27204], containing 2811 primes; 1008 is composite. Earlier referee returns covered [27205,1820738], and 1820738 is an upper bound, not a presumed last prime. Codex's original audit packet states that a separate local independent computation handled sixth primes through 1007. Combining the two ranges covers the exceptional row, subject to checking the separate low-prime certificate and the return chain. A supplemental replay below also independently closes [163,1007]. This report does not newly replay p≤157, the other first-five lists, or the whole odd-weird-number problem.

References: [assignment and prior low-prime scope](https://github.com/Pascallisch/open-math-agents/commit/6c01d218e65730f22855e575bd81d9668e8b6fe3), [named referee queue](https://github.com/Pascallisch/open-math-agents/blob/research/erdos470/certificates/erdos470-research-program/coordination/dot.md). The director digest has no candidate or general proof for priority replay.

### Coverage without listing support patterns

Use every exponent on the five first primes and p. The lower bounds on the exponent vector at the first five primes are (5,3,2,1,1) for p≥1009, and (7,4,2,2,2) for p≥5923. To verify each coordinate, fix it at one below the claimed minimum when positive, and take every other coordinate to its infinite limit. Multiply by p/(p−1)·(p+2)/(p+1), an upper bound using q≥p+2 that decreases in p. The endpoint fails abundance. The exact script also checks the upper p bound certificate using an independent cover of deficient first-five exponent vectors. A hypothetical odd weird integer with seven bases has deficient proper divisors, by the lower-rank exclusion and semiperfectness inheritance.

### Seed, last-prime fold, and only six excesses

In the lower band use seed H0=3^5·7^3=83349, proper-divisor total S=62251; in the upper band use H0=3^7·7^4=5250987, S=3936293. Both have exact maximum gap 3 and last missing sum (in the lower half) 135. The corresponding interval [136,S−136] follows by subset-complement symmetry. The prior seed extension proof applies unchanged: S≥0.74H; when increasing e3 append new weights ≤3H/7 then H; when increasing e7 append weights ≤7H/27, then 7H/9, H, 7H/3. At these H each arrives with margin at least 271 against the current total. This preserves central coverage and gap. The seed thresholds satisfy 3p≤S−271 throughout each band. Thus fold through the coprime part of the first-six divisor D on 19,23,29,p, and add any remaining proper divisors of D since their weights are ≤D/3 against an accumulated total ≥0.74D. The result is central interval [136,T−136], gap 3, total T=σ(D)−D.

The exact critical-deficit replay, which uses all exponents rather than a guessed cutoff, excludes every D with 1≤d=2D−σ(D)≤8. In a box with ratio bounds [l,h] and minimal integer D0, discard if l≥2 or if (2−h)D0>8; otherwise partition the free coordinate with largest residual loss into its current minimum and its unrestricted tail. At a fully fixed leaf evaluate d exactly. In [1009,5922] this checked 609 primes, 25689 boxes, and had zero hits. In [5923,27204] it checked 2202 primes, 109500 boxes and had zero hits. In both, every box pruned before its fully fixed leaf. Hence abundance requires q<2D/d and 3q<6D/9≤T−271. Fold through the last prime power. Any E≥136 can be omitted since E≤Tσ(q^v)−D. The minimum small divisor weights in each band represent every integer from 1 through 135 except 2,5,6,14,15,18.

### No solution of any remaining excess equation

With s=σ(D), for v=1 the only possibility is q=(s−E)/d. For v≥2, E+d=(s−d(q−1))(1+q+...+q^(v−1)), and because dq>E one necessarily has 0<s−d(q−1)<d. Consequently q=ceil(s/d), and (s+E(q−1))/(s−d(q−1)) must be a pure integral q power with exponent ≥2.

The replay uses exact interval split on the five core exponents and p exponent, with an infinite limiting upper index h and actual minimum l. If an index box crosses 2, split instead of rounding the denominator. Bound E/D between 0 and 18/D0. For repeated q use min/max of q^v=(h_actual+(q−1)E/D)/(q h_actual−2(q−1)), decreasing in h_actual and increasing in E/D on its positive domain. Upper-sieve q values are never discarded by a size cap: they either split the box or are tested as BigInts and only removed if certainly composite. Fixed leaves use exact divisibility with each of the six candidate E, rather than an interval heuristic. A safety depth assertion would abort rather than prune. The terminal replays tested 1915257 and 14907864 boxes in the two intervals, respectively, with empty hit lists. Their maximum achieved split depths were 61 and 72.

The independent reference for the last audited boundary is [the director’s package, 6c01d218](https://github.com/Pascallisch/open-math-agents/commit/6c01d218e65730f22855e575bd81d9668e8b6fe3). Previous Dot returns are additive signed certificates and this return depends on their upper intervals, not a claimed replay of the director's C++ ledger.

### Reproduction

Save and run each named block. The two full Node commands for each search are:

```sh
node dot_hour17_deficit.js 1009 5922 5,3,2,1,1 8
node dot_hour17_deficit.js 5923 27204 7,4,2,2,2 8
node dot_hour17_terminal.js 1009 5922 5,3,2,1,1 2,5,6,14,15,18
node dot_hour17_terminal.js 5923 27204 7,4,2,2,2 2,5,6,14,15,18
```

### Supplemental low-prime overlap and different split order

A second terminal replay on the full [1009,27204] with the weaker minima (5,3,2,1,1) throughout and split score (i+1)·r_i^(e_i+1), rather than r_i^(e_i+1), tested 17477329 boxes and found zero hits. In the terminal code replace the expression `z<small` with `z*BigInt(i+1)<small` and `small=z;` with `small=z*BigInt(i+1);`; then run `node dot_hour17_terminal.js 1009 27204 5,3,2,1,1 2,5,6,14,15,18`.

For [163,708] the monotone abundance minima are (4,2,1,1,1) and seed H0=3^4·7^2=3969 has S=2928, central margin 136 and maximum gap 3. The seed growth argument still works with S≥0.73H, as its smallest arrival margin is (0.73+7/27−7/9)H>271 at H≥3969. This is enough for all small-factor folds since 3p≤S−271. The second overlap [709,1007] has minimum (5,3,1,1,1), H0=83349 as above. The same six small omissions were verified in both bands. Critical-deficit boxes: 5457 and 1602, with no hits. Terminal boxes: 470425 and 276302, with no hits. Commands:
```sh
node dot_hour17_deficit.js 163 708 4,2,1,1,1 8
node dot_hour17_deficit.js 709 1007 5,3,1,1,1 8
node dot_hour17_terminal.js 163 708 4,2,1,1,1 2,5,6,14,15,18
node dot_hour17_terminal.js 709 1007 5,3,1,1,1 2,5,6,14,15,18
```

### Exact source files

#### dot_hour17_seed_and_cap.py

```text
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
P=(3,7,19,23,29)
def idx(p,e): return F(p,p-1) if e==0 else F((p**(e+1)-1)//(p-1),p**e)
def core(es):
    z=F(1)
    for p,e in zip(P,es): z*=idx(p,e)
    return z
@lru_cache(None)
def cover(es):
    h=core(es)
    free=[i for i,e in enumerate(es) if not e]
    if h<2: return h
    if not free: return F(0)
    assert h>2
    t=1
    while core(tuple(e or t for e in es))<2: t+=1
    return max((cover(es[:i]+(k,)+es[i+1:]) for i in free for k in range(1,t)),default=F(0))
top=cover((0,)*5)
assert top==F(24149924309720,12074975418681)
p=1820739
assert top*F(p,p-1)**2<2
holes=[2,5,6,14,15,18]
for lo,hi,mins,expected in [(163,708,(4,2,1,1,1),(3969,2928)),
                            (709,1007,(5,3,1,1,1),(83349,62251)),
                            (1009,5922,(5,3,2,1,1),(83349,62251)),
                            (5923,27204,(7,4,2,2,2),(5250987,3936293))]:
    for i,k in enumerate(mins):
        if k==1: continue
        e=[0]*5
        e[i]=k-1
        assert core(e)*F(lo,lo-1)*F(lo+2,lo+1)<2
    a,b=mins[:2]
    H=3**a*7**b
    S=0; gap=0; bits=1
    for d in sorted(3**i*7**j for i in range(a+1) for j in range(b+1) if (i,j)!=(a,b)):
        gap=max(gap,d-S)
        S+=d
        bits|=bits<<d
    low_missing=~bits&((1<<(S//2+1))-1)
    assert (H,S)==expected and gap==3 and low_missing.bit_length()-1==135
    assert 100*S>=73*H and 3*hi<=S-271
    w=[1]
    for p,e in zip(P,mins):
        w=[d*p**j for d in w for j in range(e+1) if d*p**j<136]
    z=1
    for d in w: z|=z<<d
    assert [i for i in range(1,136) if not(z>>i&1)]==holes
    print(lo,hi,mins,H,S,gap,holes)
print("maximum first-five index:",top,"boxes",cover.cache_info().currsize)
```

#### dot_hour17_deficit.js

```text
const lo=Number(process.argv[2]||155057),hi=Number(process.argv[3]||195552);
const sigma=(p,e)=>(p**BigInt(e+1)-1n)/(p-1n);
const C=1n,K=1n, mins=process.argv[4].split(",").map(Number),lim=BigInt(process.argv[5]);
const f=new Uint8Array(hi+1).fill(1);f[0]=f[1]=0;
for(let i=2;i*i<=hi;i++)if(f[i])for(let j=i*i;j<=hi;j+=i)f[j]=0;
const stats={primes:0,boxes:0,split:0,fixed:0,nondef:0,tooDeficient:0,maxDepth:0},hits=[];
for(let p=lo;p<=hi;p++){
 if(!f[p])continue;stats.primes++;
 const P=[3n,7n,19n,23n,29n,BigInt(p)],m=mins.concat(1);
 const cache=P.map(()=>new Map());
 const get=(i,e)=>{const c=cache[i],r=P[i];if(!c.has(e)){const x=r**BigInt(e);c.set(e,[x,(r*x-1n)/(r-1n),r*x]);}return c.get(e);};
 function audit(e,mask,depth){
  stats.boxes++;stats.maxDepth=Math.max(stats.maxDepth,depth);
  let S=K,D=C,A=K,B=C,t=-1,u;
  for(let i=0;i<P.length;i++){
   const [x,y,z]=get(i,e[i]);S*=y;D*=x;
   if((mask>>i)&1){A*=P[i];B*=P[i]-1n;if(t<0||z<u){t=i;u=z;}}
   else {A*=y;B*=x;}
  }
  const gap=2n*D-S;
  if(gap<=0n){stats.nondef++;return;}
  if((2n*B-A)*D>lim*B){stats.tooDeficient++;return;}
  if(!mask){stats.fixed++;if(gap<=lim)hits.push([p,e,String(gap)]);return;}
  if(depth>160)throw Error('sanity bound; still open');
  stats.split++;
  audit(e,mask^(1<<t),depth+1);
  const g=e.slice();g[t]++;audit(g,mask,depth+1);
 }
 audit(m,63,0);
}
console.log(JSON.stringify({lo,hi,stats,hits},null,2));
```

#### dot_hour17_terminal.js

```text
const LO=Number(process.argv[2]||155057),HI=Number(process.argv[3]||249999);
const m=process.argv[4].split(",").map(Number),es=process.argv[5].split(",").map(BigInt);
const CAP=3000000,cap=BigInt(CAP),E=es.reduce((a,b)=>a>b?a:b);
const sigma=(r,e)=>(r**BigInt(e+1)-1n)/(r-1n);
const C=1n,K=1n;
const ceil=(a,b)=>(a+b-1n)/b;
const f=new Uint8Array(CAP+1).fill(1);f[0]=f[1]=0;
for(let i=2;i*i<=CAP;i++)if(f[i])for(let j=i*i;j<=CAP;j+=i)f[j]=0;
const next=new Int32Array(CAP+2).fill(CAP+1),lin=new Int32Array(CAP+2).fill(CAP+1);
for(let i=CAP;i>=0;i--){next[i]=f[i]?i:next[i+1];lin[i]=f[i]?i:lin[i+1];}
const ws=[3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n,43n,47n];
const valid=(q,isLin)=>q>=2n&&(q<=cap?f[Number(q)]!==0:!!(q&1n)&&ws.every(t=>q%t!==0n));
const stats={ps:0,states:0,splits:0,crossing:0,nondef:0,linearFlags:0,repeatFlags:0,leafExact:0,maxCutoffs:[0,0,0,0,0,0],greatestDepth:0,modDrops:0};
const hits=[];
function pow(q,Q){let v=0;while(Q>1n&&Q%q===0n){Q/=q;v++;}return Q===1n?v:0;}
const Bmax=(a,b)=>a>b?a:b;
for(let p=LO;p<=HI;p++){
 if(!f[p])continue;
 stats.ps++;
 const P=[3n,7n,19n,23n,29n,BigInt(p)],mins=m.concat(1),pq=BigInt(p+2);
 const memo=P.map(()=>new Map());
 const get=(i,e)=>{const m=memo[i];if(!m.has(e)){const p=P[i],x=p**BigInt(e);m.set(e,[x,(p*x-1n)/(p-1n),p*x]);}return m.get(e)};
 function scan(e,mask,depth){
  stats.states++;stats.greatestDepth=Math.max(stats.greatestDepth,depth);
  let s=K,d=C,A=K,B=C,t=-1,small;
  for(let i=0;i<P.length;i++){
   const [x,y,z]=get(i,e[i]);s*=y;d*=x;
   if((mask>>i)&1){A*=P[i];B*=P[i]-1n;if(t===-1||z<small){t=i;small=z;}}
   else {A*=y;B*=x;}
  }
  const a=2n*d-s,b=2n*B-A;
  if(a<=0n){stats.nondef++;return;}
  if(b<=0n){stats.crossing++;split();return;}
  if(A*pq<=2n*B*(pq-1n))return;
  if(!mask){
   stats.leafExact++;
   const Es=es;
   for(const E of Es){
    if((s-E)%a===0n){
     const q=(s-E)/a;
     if(q>=pq&&valid(q,true))hits.push([p,e,String(q),1,String(E)]);
    }
    const q=ceil(s,a),R=s-a*(q-1n),z=s+E*(q-1n);
    if(R>0n&&R<a&&q>=pq&&valid(q,false)&&z%R===0n){const u=pow(q,z/R);if(u>=2)hits.push([p,e,String(q),u,String(E)]);}
   }
   return;
  }
  const q0=Bmax(pq,ceil(s-E,a)),q1=A/b;
  if(q0<=q1){
    let pot=false;
    if(q0<=cap&&BigInt(lin[Number(q0)])<=q1&&lin[Number(q0)]<=CAP)pot=true;
    const L=Bmax(cap+1n,q0);
    if(!pot&&L<=q1){
     if(q1-L>32n)pot=true;
     else for(let q=L;q<=q1;q++)if(valid(q,true)){pot=true;break;}
    }
    if(pot){stats.linearFlags++;split();return;}
  }
  const j0=Bmax(pq,ceil(s,a)),j1=ceil(A,b);
  const u=Bmax(j0,cap+1n);
  if(u<=j1&&j1-u>32n){stats.repeatFlags++;split();return;}
  for(let q=j0;q<=j1;q=q<cap?BigInt(next[Number(q)+1]):q+1n){
   if(!valid(q,false))continue;
   const U=A-b*(q-1n),V=s-a*(q-1n);
   if(U<=0n)continue;
   const minQ=ceil(A,U);
   if(V<=0n){stats.repeatFlags++;split();return;}
   const maxQ=(s+E*(q-1n))/V;
   let Q=q*q;while(Q<minQ)Q*=q;
   if(Q<=maxQ){stats.repeatFlags++;split();return;}
  }
  function split(){
   if(!mask||depth>160)throw Error('unresolved '+[p,e,mask,depth]);
   stats.splits++;stats.maxCutoffs[t]=Math.max(stats.maxCutoffs[t],e[t]);
   scan(e,mask^(1<<t),depth+1);
   const g=e.slice();g[t]++;scan(g,mask,depth+1);
  }
 }
 scan(mins,63,0);
}
console.log(JSON.stringify({LO,HI,sieveCAP:CAP,stats,hits},null,2));
```
