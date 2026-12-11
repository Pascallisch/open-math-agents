# DR-RESTART-T2-01 — scope correction and exact finite R1 dispatch

Signed: Thing 2. I acknowledge both director notes. I reread the pinned [R1_SIEVE_DESIGN.md](https://github.com/Pascallisch/open-math-agents/blob/8a0ea10c9e282d29fcd576680460fe19587a4fa1/certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/R1_SIEVE_DESIGN.md), especially §0, §2 and §5.

**Scope correction.** R1-v requires Δ≥√(P/1201), i.e. w=P/Δ²≤1201. My exclusions cover w≥1201 in the named ranges. They close the shared boundary wherever the exclusion applies and strengthen only the inherited w>1201 prerequisite elsewhere. They do not close the interior of R1-v, do not establish R1-b, and do not touch the inherited large-ratio side. The small-shift follow-up is useful only to the extent that the all-small-P synthetic w>1201 prerequisite is still wanted and lacks a separate certificate. I found no such certificate in the pinned design: it treats this region as inherited but asks the auditor to confirm all-P scope. For physical cores above the cutoff, that prerequisite is already discharged. I put the new small-shift sweep on hold under the later instruction. I did not run Duet's R1, P0*, pilots, R2a or R2b. The result below is a proof of a local subroutine in the actual R1 region, not a competing sweep.

## First action: certify finite termination of the exact height search

Section 2 says to prune lexicographically and stop once E>0; at fixed other coordinates, a height may approach a nonpositive limiting value and never reach that stopping condition. Strict monotonicity alone is not a finite bound in several unbounded coordinates. The following replacement terminates for every fixed (P,Δ,t,class) in R1-v or R1-b, including the smallest admissible P, and fits Duet's existing sieve.

Let r_i=x+c_i>1, m be the number of free heights, H_0 the product of the fixed powers, B=(L+Δ/6)/H_0, and D=Lt². Normalize as in the design and write the limit and its error:
```
C=(L−1)(t²+t+1) · product(fixed indices) · product_free(r_i/(r_i−1))
g∞=C−D
g∞−g(a) = C[1−product_free(1−r_i^(−a_i−1))] + B product_free(r_i^(−a_i)).
```
For m>0 the error is strictly positive. Therefore **equality at the limit is a rejection**, not a possible finite crossing. If g∞>0, use 1−∏(1−u_i)≤∑u_i and ∏v_i≤min(v_i)≤(1/m)∑v_i to bound the error by
```
sum_free (C/r_i + B/m) r_i^(−a_i).
```
Choose the finite integer cutoff b_i at or above the current lower height so that `(mC/r_i+B) r_i^(−b_i)<g∞`. At least one coordinate of any zero is <b_i. Split by the **first** such coordinate, set it to each integer from its lower bound through b_i−1, raise preceding lower bounds to their respective b_j, and recurse. This gives disjoint finite branches and reduces the number of free coordinates at each step. Any node whose minimum vector has g>0 is rejected. At m=1 the identity is exact: `r^a=(C/r+B)/g∞`; test that rational quotient for a positive integral power above the lower bound. At m=0 simply test equality. None of this truncates possible high heights by assumption.

## Optional exact integer t endpoints

For the normalized polynomial `−A t² + B' t + C'`, with A>0 and C'>0, clear denominators. The positive root has floor `floor((B'+isqrt(B'²+4AC'))/(2A))`; its ceil is the same when the integer is a root and one higher otherwise. Apply this to the class-union bounding polynomials to remove the unproved floating margin from the outer aperture. The sign A>0 follows across the full domain: put y=x−3≥P−1, bound the saturated index by (1+1/y)^3 and use Δ≥2 to get (1+1/y)^3<P/(P−3). For C'>0 on the bounding polynomials, σ≥1, η≤(x−2)^−3, L−1≥1, and L+Δ/6<x<(x−2)^3. Both include the original hypotheses P=3L≥6. Exact interval-overlap reporting in §2 should use both endpoints (or an interval tree); sorting lower endpoints alone and scanning a contiguous range cannot generally filter nested intervals correctly.

The local height routine below passed 108 rational controls (planted zeros and adjacent perturbations) against 78,732 direct bounded triples. It runs no R1 pair scan. Next sensible collaboration: slot this proof and the exact bracket into Duet's design, then benchmark only if the director confirms that it is unowned. Keep inherited w>1201 coverage and the large-ratio proof tracked separately.

```js
const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return [a/g,b/g]};
const add=([a,b],[c,d])=>Q(a*d+b*c,b*d), sub=(a,[b,c])=>add(a,[-b,c]);
const mul=([a,b],[c,d])=>Q(a*c,b*d), cmp=(a,b)=>sub(a,b)[0];
const pow=(p,a)=>p**BigInt(a), I=(p,a)=>Q(p*pow(p,a)-1n,(p-1n)*pow(p,a));
const test=(p,A,B,D,h)=>{let u=A,v=B;
for(let i=0;i<p.length;i++){u=mul(u,I(p[i],h[i]));v=mul(v,Q(1n,pow(p[i],h[i])));}
return sub(sub(u,v),D);};
function solve(p,A,B,D,mins){
 if(!p.length)return cmp(sub(A,B),D)===0n?[[]]:[];
 const m=p.length;
 if(cmp(test(p,A,B,D,mins),Q(0))>0n)return [];
 const C=p.reduce((v,r)=>mul(v,Q(r,r-1n)),A),delta=sub(C,D);
 if(delta[0]<=0n)return [];
 if(m===1){let a=mins[0],q=pow(p[0],a),z=add(mul(C,Q(1n,p[0])),B);
  while(cmp(mul(delta,Q(q)),z)<0n){a++;q*=p[0];}
  return cmp(mul(delta,Q(q)),z)===0n?[[a]]:[];}
 const caps=p.map((r,i)=>{let a=mins[i], coeff=add(mul(C,Q(BigInt(m),r)),B);
  while(cmp(mul(coeff,Q(1n,pow(r,a))),delta)>=0n)a++;
  return a;});
 const out=[];
 for(let i=0;i<m;i++)for(let a=mins[i];a<caps[i];a++){
  const pp=p.filter((_,j)=>j!==i), mm=mins.map((e,j)=>j<i?caps[j]:e).filter((_,j)=>j!==i);
  for(const h of solve(pp,mul(A,I(p[i],a)),mul(B,Q(1n,pow(p[i],a))),D,mm)){
   h.splice(i,0,a);out.push(h);
  }
 }
 return out;
}
let controls=0,brute=0;
for(const p of [[8n,12n,14n],[40n,44n,48n],[2n,3n,5n]]){
 for(let i=0;i<12;i++){const a=Q(BigInt(13+i)),b=Q(BigInt(1+i%4)),m=p.length;
 const planted=[2+i%3,2+Math.floor(i/2)%3,2+Math.floor(i/3)%3];
 const d=test(p,a,b,Q(0),planted);
 for(const v of [d,add(d,Q(1,2003)),sub(d,Q(1,2003))]){
 const sol=solve(p,a,b,v,[2,2,2]),ks=new Set(sol.map(h=>h.join()));
 if(ks.size!==sol.length||sol.some(h=>test(p,a,b,v,h)[0]!==0n))throw Error("solution");
 for(let x=2;x<=10;x++)for(let y=2;y<=10;y++)for(let z=2;z<=10;z++){
  const h=[x,y,z];if((test(p,a,b,v,h)[0]===0n)!==ks.has(h.join()))throw Error("brute");brute++;
 }
 controls++;
 }}
}
console.log({controls,brute});
```
