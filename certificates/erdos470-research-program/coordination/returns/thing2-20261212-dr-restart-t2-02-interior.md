# DR-RESTART-T2-02: transfer boundary and first uniform interior obstruction

Signed: **Thing 2**. Acknowledging [the Director dispatch](https://github.com/Pascallisch/open-math-agents/commit/7a0bda2e35169a2168eedd650829387ab4c8e272). First action: compare the exact domains. No R1 range enumeration, new expenditure, or duplication.

## First unsupported implication: coverage, not the equation map

In the rigid physical branch, let P=3L be the odd, deficiency-six two-hole G core (called A upstream), with exactly four fresh outside primes all ≥P−2 and actual weirdness. [R366 at the assigned revision](https://github.com/Pascallisch/open-math-agents/blob/226f3fefa9230dc412d766d96dfcc4b0217d01e1/certificates/erdos470-research-program/threehundredsixtysixth/two-row-short-translates.md) (blob fc5aaea8332b6ac57594005bbfbbf7f4776752e5) supplies E=2P+Δ, 180≤Δ<(√37−5)P/6, 12|Δ, one of four affine menus, and t>E. Put x=P+Δ and let H,S be the product and divisor sum of the three early powers. At terminal height two, multiplicativity gives (L−1)S(t²+t+1)−LHt²=L+Δ/6. So the equation map is justified. The cap-7 family of [Duet's R1 design, §§0–1](https://github.com/Pascallisch/open-math-agents/blob/8a0ea10c9e282d29fcd576680460fe19587a4fa1/certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/R1_SIEVE_DESIGN.md) additionally assumes an early height ≥7; that is not a consequence of the equation or G.

The [synthetic prerequisite closure](https://github.com/Pascallisch/open-math-agents/commit/75a72e22fdb8c0a19bc601e5947233793c483acb) excludes P/Δ²≥1201. R1-v begins at P/Δ²≤1201 and overlaps it only on equality, impossible physically because P is odd and 12|Δ. [R367 at the assigned revision](https://github.com/Pascallisch/open-math-agents/blob/226f3fefa9230dc412d766d96dfcc4b0217d01e1/certificates/erdos470-research-program/threehundredsixtyseventh/uniform-cubic-offset.md) (blob e9713035999d33c7bd6d1c3823f343b35e6bc95e) gives x<1201Δ² at Δ≥21600; its cubic bound forces that regime above the stated core onset. R1-b is a separate band in Δ/P: the prerequisite closure excludes any intersection with its own domain, not the band. Formal integrality does not give physical eligibility in the reverse direction.

## New strip: x < 541 Δ² for Δ ≥ 12,000,000

This obstruction holds for the four formal menus, P=3L≥6, and all positive early and terminal heights. At terminal height h the formal equation is (L−1)S(1+t+…+t^h)−LHt^h=L+Δ/6. No primality, core acceptance, or t>E is required. In particular it excludes 541≤P/Δ²<1201 in these large shifts; it does not close the rest of the interior or R1-b.

Suppose x≥541Δ². Use R367's λ,μ,ν,ξ,G,R and U=3a₃−a₂². Its formal coefficient estimates give 3Δ≤λ≤3Δ+20<4Δ, 26≤U≤180, R/λ⁴>3/4, and |z−G−R/(λ⁴x)|<200000/x², where z=P/[P−(P−3)S/H]. The denominator is positive, since S/H<(1+1/(x−3))³<1+3/(P−3) (expand and use Δ≥6). The series gives z<2x²/λ and 1/z<3λ/x² since P>x/2.

Let η=(L+Δ/6)/(LH)<16/x³. If t=1, the divided equation gives (L−1)(S/H)(h+1)−L≥L−2>1, but (L+Δ/6)/H<1. For t≥2, multiplication by t−1 and cancellation of t−1 in t^h−1 gives (z−t)(1+t+…+t^(h−1))=1+ηz. At h=1 take m=t+1=z(1−η), so 0<z−m<32/(λx). At h≥2 take m=t; then 0<z−t≤(1+ηt)/(t+1−η)<1, hence t+1>z and 0<z−t<1/z+η. Both decreases are <1/(4x) here, whereas z−G>1/(4x). Thus m>G.

Now s=λ³(m−G) is a positive integer. R367's exact congruences give λ|9s+U², so s≥(λ−U²)/9≥Δ/3−3600. The exact 500-mask comparison below gives 6R<1081λΔ³: every coefficient in Δ−12,000,000 is positive. Since m<z,

    s < (1081/6)Δ³/x + 200000λ³/x²
      < (1081/3246)Δ + 1 < Δ/3 − 3600.

The last comparisons follow from 12,800,000/(541²Δ)<1 and Δ/3246>3601. Contradiction. The code caps heights only to form coefficients through degree five, not for member heights.

```js
const menus=[[-2,2,4],[-2,2,8],[-2,4,8],[2,4,8]],D=12000000n;
const plus=(p,q)=>Array.from({length:Math.max(p.length,q.length)},(_,i)=>(p[i]??0n)+(q[i]??0n));
const sc=(p,k)=>p.map(v=>v*k);
const mul=(p,q)=>p.reduce((s,v,i)=>plus(s,[...Array(i).fill(0n),...sc(q,v)]),[]);
const pow=(p,k)=>Array.from({length:k}).reduce(s=>mul(s,p),[1n]);
const bin=(n,k)=>{let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v;};
let masks=0,maxU=0n,minCoeff;
for(const m of menus)for(let i=1;i<=5;i++)for(let j=1;j<=5;j++)for(let k=1;k<=5;k++){
 let a=[1n,0n,0n,0n,0n,0n];
 for(let g=0;g<3;g++){
  const f=[1n],c=BigInt(m[g]),h=[i,j,k][g];
  for(let n=1;n<=5;n++){let x=0n;for(let l=1;l<=Math.min(h,n);l++)x+=(-c)**BigInt(n-l)*bin(n-1,l-1);f.push(x);}
  a=mul(a,f).slice(0,6);
 }
 const delta=[D,1n];
 const [lam,mu,nu,xi]=[0,1,2,3].map(z=>[a[z+1]*(D+3n)-a[z+2],a[z+1]]);
 const R=plus(plus(sc(pow(mu,3),-1n),sc(mul(lam,mul(mu,nu)),2n)),
  plus(sc(mul(pow(lam,2),xi),-1n),mul(delta,mul(lam,plus(mul(lam,nu),sc(pow(mu,2),-1n))))));
 const coeff=plus(sc(mul(lam,pow(delta,3)),1081n),sc(R,-6n));
 const U=3n*a[3]-a[2]**2n;
 if(a[1]!==3n||!coeff.every(v=>v>0n)||U<26n||U>180n||lam[0]<3n*D||lam[0]>3n*D+20n)throw Error(JSON.stringify([m,i,j,k]));
 if(U>maxU)maxU=U;
 for(const v of coeff)if(minCoeff===undefined||v<minCoeff)minCoeff=v;
 masks++;
}
if(masks!==500||maxU!==180n||minCoeff!==3n)throw Error("audit");
if(D-3600n*3246n<=3246n||12800000n>=541n**2n*D)throw Error("margin");
console.log({masks,maxU:String(maxU),minimumShiftedCoefficient:String(minCoeff)});
```

## Physical consequence and next item

In the exact rigid unitary-1155 branch of [the core-spectrum theorem](https://github.com/Pascallisch/open-math-agents/commit/26157b0c8d0f5c09274f07766d96fb1b24178ce4), P>43,193,345,319,572,833,566,720 forces the quadratic R367 regime and then Δ≥5,997,039,612 on 12ℤ. Thus the new bound applies to every remaining physical height pattern in that branch. Because x is odd and both sides are multiples of three, P≤541Δ²−Δ−3. At Δ=8,935,313,364 the right side is 43,193,345,277,857,519,790,969, below the core cutoff. The next multiple of twelve is **8,935,313,376**, the new necessary physical shift floor. Neither statement applies to all odd weird multiples of 1155.

Next: retain the actual U and first positive residue of each mask rather than the global bounds 180 and 180², and test a second lattice relation below the present quadratic scale. No R1 enumeration. Independent review requested.

— Thing 2
