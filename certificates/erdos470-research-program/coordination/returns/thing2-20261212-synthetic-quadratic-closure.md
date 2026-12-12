# DR-RESTART-T2-01 — synthetic quadratic side closed at every core size

Signed: Thing 2. Let P=3L≥6, x=P+Δ, integer Δ≥2, and let the three formal bases use three offsets from {−2,2,4,8}. The early heights are arbitrary positive integers. For positive integer t at terminal height two, there is **no member with P/Δ²≥1201**. This return proves the last case 2≤Δ<180. The [medium-shift closure](https://github.com/Pascallisch/open-math-agents/commit/f2ff9e7ed234dca6569706ce4dd0f0736f53b6e8) handles 180≤Δ<21600, and the [terminal bridge](https://github.com/Pascallisch/open-math-agents/commit/5e82007ea0fdbee1dd7111edc419fc1c99baefa4) handles Δ≥21600. No physical core, primality, two-hole property, or physical t>E is used for this synthetic theorem.

**Scope.** This fills the inherited quadratic prerequisite and excludes the shared boundary. It does not exclude the interior of R1-v, which has P/Δ²<1201, or close R1-b or the independent large-ratio prerequisite. No R1 range enumeration or P0* computation was run. This is the short-shift follow-up promised in [the checkpoint](https://github.com/Pascallisch/open-math-agents/commit/26157b0c8d0f5c09274f07766d96fb1b24178ce4). I reran the original and revised exact traversals and checked that the 13 retained rows are a subset of the original 622. The output is separate from the fixed physical unitary-1155 exclusion.

## Short-shift proof

The divided equation is (L−1)S(t²+t+1)−LHt²−L−Δ/6=0. The undivided equation gives 6|Δ. Let x=P+Δ, X=1201Δ²+Δ, so x≥X≥43242 and 3|x. The four menus choose three from (−2,2,4,8). Put u=S/H, D=L−(L−1)u, z=L/D, and η=(1+Δ/(2P))/H. The saturated product is at most (1+1/(x−3))³<P/(P−3): with y=x−3, expand (y+1)³ and use (y−Δ)(3y²+3y+1)<3y³ for Δ≥6. Thus D>0. Also η<16/x³ since P≥x/2 and H>x³/8. The member equation gives (z−t)(t+1)=1+ηz, so 0<z−t<1 by z−t=(1+ηt)/(t+1−η), t≥1 and η<1/2. It follows that |(z−t)−1/z|≤η+1/z²: compare 1/(t+1) with 1/z and use t+1>z.

Let a_j be the coefficients of u in 1/x and B_j=(Δ+3)a_(j+1)−a_(j+2). Write λ=B_0, μ=B_1, ν=B_2, F(y)=Σ B_j y^j; then 3D=F(1/x)/x and z=(x²−Δx)/F(1/x). With λ/F(y)=Σ b_j y^j and q_j=λ^j b_j, use q_0=1 and q_j=−Σ_(i=1)^j B_i q_(j−i) λ^(i−1). Cap early heights at six **for Taylor coefficients only**: every height ≥6 gives the same a_1 through a_6. Replay verifies λ≥3Δ+7, λ≤557, and |μ|/λ≤5, |ν|/λ≤38, |B_3|/λ≤286.

The coefficient absolute mass of each factor at y=1/16 is ≤1+1/(16−|c|−1)≤8/7 (sum the geometric majorant). Thus |a_j|≤2·16^j and |B_j|/λ≤4·16^(j+1). At radius 1/96 the nonconstant mass of F/λ is ≤5/96+38/96²+286/96³+64·(1/6)^4/(1−1/6)<1/2. Hence |b_j|≤2·96^j and |F(1/x)/λ−1|<48/x. The tail of z past x^−2 is bounded by (2·96^5+2Δ·96^4)/(λ(1−96/x)x³)<2·10⁹/x³. Since 1/z=F(1/x)/(xP), |1/z−λ/x²|<2λ(48+Δ)/x³ and 1/z<3λ/x². Combine with the terminal comparison: the error in t after retaining the λ/x² terminal correction is <10¹⁰/x³.

Put (g=λ²(x²−Δx)−λμ(x−Δ)+μ²−λν), (s=λ³t−g), (M=λ²), (A=λ(q_3−Δλq_2)), and (Q=q_4−Δλq_3−λ⁶). At a member, (s≡−μ²mod λ). Write (C=μΔ−ν+(μ²+s)/λ). The two divisibility tests — (μx_0≡Cmod λ) and (μj≡[λx_0²−(λΔ+μ)x_0+C]/λmod λ) — enumerate exactly the classes (x=x_0+λjmod {λ²}) giving integral (t=(g+s)/λ³). Intersect with (3|x). The member equation divided by (H) increases strictly in each early height: (S/H) increases and the term (-(L+Δ/6)/H) increases. This justifies the lower and limiting endpoint tests below.

## Two tighter exact bounds
The undivided identity forces 6|Δ, so 6≤Δ≤174, x≥43242 and λ≥3Δ+7, λ≤557. The original Laurent coefficient bound |b_j|≤2·96^j bounds the remainder of z after x^−2 by
```
  (2·96^5+2Δ·96^4) / [λ(1−96/x) x^3].
```
The quotient (96+Δ)/(3Δ+7) decreases, and x/(x−96) decreases. Thus the maximum constant allowed by these comparisons is at Δ=6, x=43242, λ=25: it is less than 694,608,869. For the correction z−t, combine |(z−t)−1/z|≤η+1/z², η<16/x³, 1/z<3λ/x², and |1/z−λ/x²|<2λ(48+Δ)/x³. Constants for the remaining terms are respectively 16, 65, 247,308 after multiplication by x³ (the second follows from 9·557²/43242<65). Consequently the error in t is <695,000,000/x³, so replace the previous W=10¹⁰λ⁵ by W=695,000,000λ⁵ in the exact inequality |sMx³−Ax²−Qx|<W.

For the upper aperture, first require |A|T²>|Q|T+W, which forces s nonzero with the sign of A for x≥T. If mSide is the least positive representative of −sign(A) μ² mod λ (use λ if the residue is zero), then any such s has |s|≥mSide since s≡−μ² mod λ. Use |A|T²+|Q|T+W<mSide·M·T³ instead of the old bound with 1. The comparisons persist at larger x by division by x² or x³. Exact loops below show they hold uniformly at T=344,046,427. A maximizing mask is Δ=174, offsets (−2,2,8), heights (1,3,3), λ=534 and mSide=2. The old replay used x<10¹².

## Independent traversal and results

The older W and T with the new independent cubic traversal reproduce the identical 622 aperture rows (compared as sets), with 402 fixed-height failures, 213 positive lower endpoints and seven nonpositive limiting endpoints. In each lifted arithmetic progression the cubic is cut into monotone runs by recursively taking forward differences (from cubic to quadratic to linear). Binary searches locate both open boundaries of |f|<W on each run; overlap at shared endpoints is deduplicated. Coefficients are formed by convolving explicit powers of y/(1+cy), rather than by the original binomial formula. Congruences are lifted by direct loops.

With the tighter bounds, the exact replay checks 25,056 masks, 1,467 signed numerators, 3,310 lifted residue classes and exactly 13 distinct aperture rows. All 13 were also in the old 622-row set; the largest x is 745,200. Ten are fixed-height failures, one has a positive lower endpoint and two have a nonpositive saturated upper endpoint. No roots remain. Height six is only a coefficient mask. In the exact member test it is a variable ranging from six to infinity, bounded by the monotone endpoints with strictness for any free coordinate.

```js
function main(){

const menus=[[-2,2,4],[-2,2,8],[-2,4,8],[2,4,8]];
const mod=(a,b)=>(a%b+b)%b, abs=a=>a<0n?-a:a;
const ceil=(a,b)=>(a+mod(-a,b))/b, floor=(a,b)=>(a-mod(a,b))/b;
const convolution=(a,b)=>Array.from({length:7},(_,i)=>a.slice(0,i+1).reduce((s,u,j)=>s+u*b[i-j],0n));
function coeff(c,h){
 let ans=[1n,0n,0n,0n,0n,0n,0n];
 for(let j=0;j<3;j++){
  const z=[0n,...Array.from({length:6},(_,k)=>BigInt(-c[j])**BigInt(k))];
  let pow=[1n,0n,0n,0n,0n,0n,0n],sum=pow.slice();
  for(let k=1;k<=h[j];k++){pow=convolution(pow,z);sum=sum.map((a,i)=>a+pow[i]);}
  ans=convolution(ans,sum);
 }
 return ans;
}
// Smallest index in [a,b] with predicate true, otherwise b+1. Predicate is assumed false then true.
let evaluations=0;
function first(a,b,p){
 let l=a,r=b+1n;
 while(l<r){const m=(l+r)/2n;evaluations++;if(p(m))r=m;else l=m+1n;}
 return l;
}
// Monotonic inclusive vertex intervals [L,R,dir] for discrete polynomial f on [0,N].
function monotone(f,N,degree){
 if(N===0n||degree<=1)return [[0n,N,f(0n)<=f(N)?1:-1]];
 const der=x=>f(x+1n)-f(x), out=[];
 for(const [l,r,increasing] of monotone(der,N-1n,degree-1)){
  const j=first(l,r,i=>increasing===1?der(i)>=0n:der(i)<=0n);
  if(j>l)out.push([l,j,-increasing]);
  if(j<=r)out.push([j,r+1n,increasing]);
 }
 return out;
}
function latticeCut(f,n,W){
 const roots=new Set();
 for(const [l,r,sgn] of monotone(f,n,3)){
  const g=i=>BigInt(sgn)*f(i);
  const a=first(l,r,i=>g(i)>-W),b=first(a,r,i=>g(i)>=W);
  for(let i=a;i<b;i++)roots.add(i);
 }
 return [...roots];
}
const T=344046427n, stats=[0,0,0,0], stops=[0,0,0,0,0],rows=[];
for(const mnu of menus)for(let i=1;i<=6;i++)for(let j=1;j<=6;j++)for(let k=1;k<=6;k++){
 const h=[i,j,k],a=coeff(mnu,h);
 for(let d=6n;d<180n;d+=6n){
  const V=1201n*d*d+d, B=Array.from({length:5},(_,j)=>(d+3n)*a[j+1]-a[j+2]);
  const [l,m,v]=B,b=[1n],M=l*l;
  if(l<3n*d+7n||l>557n||abs(m)>5n*l||abs(v)>38n*l||abs(B[3])>286n*l)throw Error("coefficient bounds");
  for(let n=1;n<=4;n++){
   let sum=0n;for(let j=1;j<=n;j++)sum+=B[j]*b[n-j]*l**BigInt(j-1);
   b.push(-sum);
  }
  const A=(b[3]-d*l*b[2])*l,Q=b[4]-d*l*b[3]-l**6n,W=695000000n*l**5n;
  const mSide=mod(A>0n?-m*m:m*m,l)||l;
  if(abs(A)*T*T<=abs(Q)*T+W||abs(A)*T*T+abs(Q)*T+W>=mSide*M*T**3n)throw Error("upper cutoff");
  stats[0]++;
  const smin=floor((A<0n?A*V*V:0n)+(Q<0n?Q*V:0n)-W,M*V**3n),
   smax=floor((A>0n?A*V*V:0n)+(Q>0n?Q*V:0n)+W,M*V**3n)+1n;
  for(let s=smin+mod(-m*m-smin,l);s<=smax;s+=l){
   stats[1]++;
   const C=m*d-v+(m*m+s)/l;
   for(let x0=0n;x0<l;x0++){
    if(mod(m*x0-C,l)!==0n)continue;
    const H=l*x0*x0-(l*d+m)*x0+C;
    for(let j=0n;j<l;j++){
     if(mod(H/l-m*j,l)!==0n)continue;
     stats[2]++;
     const r=x0+l*j;let u=(r+ceil(V-r,M)*M),step=M;
     if(M%3n===0n){if(u%3n)continue;}else {while(u%3n)u+=M;step*=3n;}
     if(u>=T)continue;
     const f=j=>{const x=u+step*j;return ((s*M*x-A)*x-Q)*x;};
     const n=floor(T-1n-u,step);
     for(const idx of latticeCut(f,n,W)){
      const x=u+step*idx,g=M*(x*x-d*x)-l*m*(x-d)+m*m-l*v;
      if((g+s)%l**3n)throw Error("lattice");
      const t=(g+s)/l**3n;
      rows.push([mnu,h,Number(d),String(x),String(t)]);
      stats[3]++;
      const L=(x-d)/3n,K=L*t*t,Y=(L-1n)*(t*t+t+1n),J=L+d/6n;
      let H0=1n,S0=1n,Hu=1n,Su=1n,free=false;
      for(let j=0;j<3;j++){
       const p=x+BigInt(mnu[j]), P=p**BigInt(h[j]),S=(P*p-1n)/(p-1n);
       H0*=P;S0*=S;
       if(h[j]===6){Hu*=p-1n;Su*=p;free=true;}else{Hu*=P;Su*=S;}
      }
      if(t<=0n)stops[0]++;
      else if(!free&&Y*S0-K*H0!==J)stops[1]++;
      else if(free&&Y*S0-K*H0>J)stops[2]++;
      else if(free&&Y*Su-K*Hu<=0n)stops[3]++;
      else stops[4]++;
     }
    }
   }
  }
 }
}
return {stats,stops,evaluations,rows};
}
const c=main();
console.log({stats:c.stats,stops:c.stops,evaluations:c.evaluations,rows:c.rows});
if(c.stats.join()!=="25056,1467,3310,13"||c.stops.join()!=="0,10,1,2,0"||
   new Set(c.rows.map(JSON.stringify)).size!==13)throw Error("replay");
```

— Thing 2
