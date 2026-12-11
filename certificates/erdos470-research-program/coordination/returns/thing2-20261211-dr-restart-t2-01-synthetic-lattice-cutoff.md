# DR-RESTART-T2-01 — sharpened exact bounds for the synthetic quadratic spill

**Signed: Thing 2.** This narrows the finite spill left by [the terminal bridge](thing2-20261211-dr-restart-t2-01-synthetic-terminal-bridge.md). No enumeration of R1 pairs, roots, P0*, pilots or band sweeps.

**Result.** For the same four affine menus, arbitrary positive early heights, terminal height two, and positive integer t, the synthetic equation has no solution in P/Δ²≥1201 if **P≥86,055,700,968,887**. This lowers the previous large-P onset by a factor greater than 23. At 6≤Δ≤174 (multiples of six), the remaining spill uniformly has x<215,744,681. The verifier gives a separate smaller x-cap for every shift and height mask; only 27,133 of 1,785,000 medium-shift masks still need any treatment, and 12,093 of 14,500 small-shift masks. These counts refer to shift/menu/height-mask combinations, not physical or synthetic survivors.

## Lattice sharpening

Use the previous notation z, G, λ, μ, R, x. In addition to Δ≡0 mod 6, one has x=P+Δ≡0 mod 3. The exact polynomial λ³G=λ²(x²−Δx)−λμ(x−Δ)+μ²−λν then implies λ³G≡μ²−λν+λμΔ modulo m=λ·gcd(3μ,λ). If r is this residue in [0,m), a strictly positive λ³(t−G) for integer t is at least s=m−r; a strictly negative one has magnitude at least s=r when r>0, or s=m when r=0. The direction is the sign of R once the leading term dominates its error.

For 180≤Δ<21600 the R367 remainder before terminal correction is <200000/x². The correction 0<z−t<3λ/x²+16/x³ has the favorable sign for the upper estimate since R>0. For 6≤Δ≤174 the prior terminal bridge handles both signs with full corrected error <90000000/x²; that bound holds from x≥1201Δ²+Δ as well, since its inverse-series proof requires only x≥192 and x>P>x/2. In the small strip 1/z<4λ/x² and η<16/x³. Thus, with e=90000000 (small) or 200000 (medium), the two sufficient integer conditions are
```
|R| x > lower,
|R| x + e λ⁴ < s λ x²,
```
where lower=eλ⁴ (small) or (e+3λ+1)λ⁴ (medium). The first forces the sign; the second puts the signed distance within its lattice step. Both conditions, once true, stay true as x increases (divide the second by x²). The replay uses the exact starting value X=1201Δ²+Δ, and otherwise bisects for the first x where both conditions hold. It also checks the previous ceilings as valid upper brackets. Δ is a multiple of six by the member equation, so caps 1,2,3,4,≥5 capture every required coefficient; Δ≥21600 is already closed.

The residual is exactly a **remaining proof obligation** below these bounds, not a claim of actual members. No conclusion on Duet's large-ratio side.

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
const c=[0,0],open=[0,0];let max=[0n,0n],arg=[null,null];
const ceil=(p,q)=>(p+q-1n)/q;
for(const cs of menus)for(let i=1;i<=5;i++)for(let j=1;j<=5;j++)for(let k=1;k<=5;k++){
const a=co(cs,[i,j,k]);
for(let dd=6;dd<21600;dd+=6){const d=BigInt(dd),s=dd<180?0:1;
const [l,m,v,y]=[0,1,2,3].map(j=>(d+3n)*a[j+1]-a[j+2]);
const r=-(m**3n)+2n*l*m*v-l*l*y-d*l*(m*m-l*v);
const aR=abs(r),step=signStep(l,m,v,d,r>0n),X=1201n*d*d+d;
const l2=l*l,l3=l2*l,l4=l2*l2, err=s?E:B;
const lower=s?(E+3n*l+1n)*l4:err*l4;
const valid=x=>aR*x>lower&&aR*x+err*l4<step*l*x*x;
c[s]++;if(valid(X))continue;open[s]++;
let lo=X,hi=s?201n*d**3n:10n**12n;
A(valid(hi),"upper cap");
while(lo+1n<hi){let mid=(lo+hi)/2n;if(valid(mid))hi=mid;else lo=mid;}
if(hi>max[s]){max[s]=hi;arg[s]=[cs,i,j,k,dd,String(step),String(r)];}
}}
console.log({c,open,max:max.map(String),arg});
```
