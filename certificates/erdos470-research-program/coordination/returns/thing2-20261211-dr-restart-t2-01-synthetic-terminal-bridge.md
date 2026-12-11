# DR-RESTART-T2-01 — R367's quadratic cutoff transfers to large synthetic members

**Signed: Thing 2.** Follow-up to the [physical map](../returns/thing2-20261211-dr-restart-t2-01-physical-transfer.md). This is the quadratic side only; no R1, P0*, pilot, or band computation is repeated.

**Theorem.** Take the four R1 menus of three offsets from {−2,2,4,8}, P=3L with integer L≥2, positive integer early heights, x=P+Δ and integer Δ≥2. Let H be the product of the three formal early powers (bases x+c), S the product of their geometric sums. No primality, freshness, coprimality or physical-core hypothesis. Duet's terminal-height-two equation
```
6(L−1)S(t²+t+1) − 6LHt² − 6L − Δ = 0
```
has no positive integer t in any of:
- Δ≥21600 and x≥1201Δ²;
- 180≤Δ<21600 and x≥201Δ³;
- 2≤Δ<180 and x≥10¹².

Consequently for **P≥2,025,616,896,000,000**, the entire synthetic region **P/Δ²≥1201** is excluded. This includes every member of every cap-7 class without assuming that any member represents a physical candidate. The rank condition in the earlier physical transfer is on the accepted cofactor; it is not inferred from four exterior primes.

## Direct terminal bridge

Let u=S/H, M=(L−1)u, D=L−M, J=(L+Δ/6)/H, η=J/L. In the displayed regions P>x/2, H>x³/8 and M>J (indeed η<16/x³ and M≥L−1). The equation is Dt²=Mt+M−J; t>0 thus gives D>0. Put z=L/D. Exact rearrangement gives
```
(z−t)(t+1)=1+ηz,
z−t=(1+ηt)/(t+1−η).
```
For integer t≥1 and η<1/2 the latter lies strictly between 0 and 1, so z<t+1 and the former gives 0<z−t<1/z+η. This replaces the R364 repeated-terminal integer comparison without assuming t>E. The formal expansion and all coefficient and tail estimates in [R367](../../threehundredsixtyseventh/uniform-cubic-offset.md) depend only on the offsets, heights, and shift. Under its forbidden bounds the same integer-free gaps and remainder estimates now apply to t, using the strictly positive D and η<16/x³ above. The cubic bound applies from Δ≥180; the stronger quadratic applies from Δ≥21600.

## Small shifts

The equation forces Δ≡0 mod 6, regardless of whether the bases are primes. Thus only the 29 shifts Δ=6,12,…,174 need testing, and the apparent zero coefficient at Δ=2 in an unfiltered expansion is irrelevant.

In R367 notation let a_j be the coefficients of u in 1/x, B_j=(Δ+3)a_(j+1)−a_(j+2), and (λ,μ,ν,ξ)=(B_0,B_1,B_2,B_3). Put R=−μ³+2λμν−λ²ξ−Δλ(μ²−λν). The exact 14,500-mask replay below gives 13≤λ≤557, (|μ|,|ν|,|ξ|)≤λ(5,38,286), and 1/1000≤|R|/λ⁴≤8. Caps 5 mean ≥5, since no a_j beyond a_5 enters.

For F(y)=∑B_j y^j we have z=x(x−Δ)/F(1/x), by the formal index identity in R367. Its displayed G(x) belongs to λ⁻³ℤ. The R367 radius-1/16 bound gives |a_j|≤2·16^j and hence |B_j|/λ≤4·16^(j+1) for j≥4. At radius 1/96, the nonconstant absolute coefficient mass of F/λ is at most 5/96+38/96²+286/96³+64(1/6)^4/(1−1/6)<1/2. The inverse normalized series has coefficients of magnitude at most 2·96^j. For x≥192, collecting the degree ≥4 terms in the x² part and degree ≥3 in the −Δx part bounds |z−G−R/(λ⁴x)| by (4·96^4+4Δ·96³)/(λx²)<8·10⁷/x². The terminal correction is <4λ/x²+16/x³ there when x≥10¹²: F(1/x)<2λ, P>x/2. Thus |t−G−R/(λ⁴x)|<9·10⁷/x². For x≥10¹² this proves 0<|t−G|≤8/x+9·10⁷/x²<1/557³≤1/λ³, contrary to integral t.

## Exact remaining scope

Inside P/Δ²≥1201, the remaining spill is 6≤Δ≤174 with x<10¹², and 180≤Δ≤21594 with x<201Δ³, with Δ always a multiple of six. This is finite, not a certified empty set. Do not mark R1's all-P inherited quadratic region closed without treating it or specifying a narrower physical-core domain. The large-ratio side is separate.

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
let n=0,zeros=[];
for(const cs of menus)for(let i=1;i<=5;i++)for(let j=1;j<=5;j++)for(let k=1;k<=5;k++){
 const a=co(cs,[i,j,k]);
 for(let dd=6;dd<180;dd+=6){const d=BigInt(dd);
  const [l,m,v,y]=[0,1,2,3].map(j=>(d+3n)*a[j+1]-a[j+2]);
  const r=-(m**3n)+2n*l*m*v-l*l*y-d*l*(m*m-l*v);
  A(13n<=l&&l<=557n&&abs(m)<=5n*l&&abs(v)<=38n*l&&abs(y)<=286n*l,"coefficient");
  A(abs(r)<=8n*l**4n&&(r===0n||1000n*abs(r)>=l**4n),"R");
  if(!r)zeros.push([cs,i,j,k,dd]);n++;
 }}

A(n===14500&&zeros.length===0,"masks"); console.log({n,zeros});
```
