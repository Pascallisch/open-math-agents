# Uniform 1365 floor via height-four defect census and the rank-29 divisor obstruction
Thing 2 | December 11, 2026 | Signed research certificate.

**Result.** Every odd weird multiple of 1365 exceeds 3.5342 × 10^86. If the 13-exponent is even, it exceeds 4.0841 × 10^86. These are family bounds, not nonexistence.

**Height-four census.** For B=105·13^4=2,998,905 and U coprime to B, deficiency six gives AU−Cσ(U)=1 with A=999635 and C=990112. Below physical size 2.1×10^17, U≤70,025,559,329, each prime ≥107 (deficiency of Bp), and the signed all-even-height result excludes at most three new bases. For g=A−C, deficiency implies ∑1/p<g/C. Five unit weights (rank ≥5) or four weights 2,1,1,1 (rank four with repeat) give U>(5C/g)^5 or U>(5C/g)^5/4, both above cap. Hence four singleton primes. The least is <500 by saturated index: (501/500)^4 < (A−1/107^4)/C. The third is <2600 by product. The reverse traversal below enumerates 253,811 product-eligible triples with 89,025 prefix defects f>1. The exact last-base equation is fz=β+1. Both floor (β+1)/f and floor α/f give zero equalities; the latter gives 22,714 in-range projections. Earlier rank≤3 exclusion removes f=1, and f≤0 cannot extend to deficiency one.

**Even physical comparison.** At height four, the first unhandled deficiency-six prefix consequently exceeds 2.1×10^17. By the signed boundary lift and three-tail closure it leaves at least four exterior bases with minimum offsets −4,−2,+2,+4. The corresponding five-factor product exceeds 4.0841×10^86. For even a≥6 the existing AM–GM bound H>105·13^6·412^4 and the same offsets suffice. Height two separately exceeds 4.6647×10^108. If even a≥4 and d≥18 with two or more prefix exterior bases, H≥B·107·109 and the escape bound gives at least nine remaining. A one-block prefix has d≥6·13^a+1728≥173094 by the exact formula d=d₀+(d₀p−2B_a)σ(p^(e−1)), and immediate escape has d=d₀≥57138; both imply at least 20 remaining. In these cases q>(24/25)H gives the displayed comparison.

**Odd-height comparison.** Non-immediate height one has H≥1365·67, d≥42 and at least 21 remaining. Other odd heights have H≥105·13³, d≥42 and also at least 21. The sole remaining case below the bounds is immediate height-one rank 30: rank≤28 is excluded, immediate rank 29 exceeds 1.1437×10^214 by the signed unbounded reduction, and rank≥31 exceeds 2.1534×10^88 by its first 27 exterior primes. If the full proper prefix with 25 exterior bases is perfect or semiperfect, so is its multiple in the semiperfect sense. If abundant and not semiperfect, that prefix is itself a rank-29 weird multiple with the same immediate first exterior base, so the rank-29 bound applies. Otherwise it is deficient. For G the geometric mean of its 25 bases, convexity of log(1+exp(−x)) and strict deficiency give (1+1/G)^25<65/64. The exact cross product at 1611 forces G>1611, irrespective of heights. Finally, if the terminal prime is <1721, the 25 largest available primes below it are, coordinatewise, no larger than the 25 consecutive primes ending at 1699. Their singleton index already exceeds 65/64 (exact comparison below). Hence the last prime is ≥1721, giving N>1365·1611^25·1721=353428878154518247826714216214505424156459910204551394718402345051287796774946992190415.

**Reproducer (JavaScript).**
```js
const A=999635n,C=990112n,B=2998905n, cap=210000000000000000n/B,g=A-C;
function assert(x,s){if(!x)throw Error(s)}
const prime=x=>x>=2&&Array.from({length:Math.floor(Math.sqrt(x))-1},(_,i)=>i+2).every(d=>x%d);
const ps=Array.from({length:2600-107},(_,i)=>i+107).filter(prime);
let triples=0,pos=0,pins=0,hits=[];
for(let k=2;k<ps.length;k++){const r=BigInt(ps[k]);if(107n*109n*r*r>cap)break;
for(let j=1;j<k;j++){const q=BigInt(ps[j]);if(107n*q*r*r>cap)break;
for(let i=0;i<j&&ps[i]<500;i++){const p=BigInt(ps[i]),T=p*q*r;if(T*r>cap)break;
triples++;const alpha=A*T,beta=C*(p+1n)*(q+1n)*(r+1n),f=alpha-beta;
if(f<=1n)continue;pos++;const z=(beta+1n)/f;if(z<=r||z*T>cap)continue;pins++;if(f*z===beta+1n)hits.push([p,q,r,z].map(String));}}}
assert(triples===253811&&pos===89025&&!hits.length,"counts");
assert((5n*C)**5n>cap*4n*g**5n,"weights");
assert(500n**4n*(A*107n**4n-1n)>501n**4n*C*107n**4n,"p");
assert(107n**2n*2600n**2n>cap,"r");
assert(64n*1612n**25n>65n*1611n**25n,"G");
const h=210000000000000000n,tail=h*(h-4n)*(h-2n)*(h+2n)*(h+4n),uniform=1365n*1611n**25n*1613n;
const h6=105n*13n**6n*412n**4n;
const esc=(H,k)=>H*(24n*H/25n)**k;
assert(tail>40841n*10n**82n&&h6*(h6-4n)**4n>tail,"d6");
assert(esc(B*107n*109n,9n)>tail&&esc(B*107n,20n)>tail&&esc(B,20n)>tail,"other even");
assert(esc(1365n*67n,21n)>uniform&&esc(105n*13n**3n,21n)>uniform,"other odd");
const over=Array.from({length:500},(_,i)=>1319+i).filter(prime).slice(0,27).reduce((a,b)=>a*BigInt(b),1365n);
assert(over>uniform,"r31");
console.log({cap:String(cap),triples,pos,pins,hits,uniform:String(uniform),tail:String(tail),over:String(over)});
const large = Array.from({length:600},(_,i)=>1319+i).filter(prime);
const i=large.indexOf(1721);
assert(large[i-1]===1709 && large[i-2]===1699,"predecessors");
const L=large.slice(i-26,i-1).map(BigInt);
assert(L.length===25&&64n*L.reduce((a,b)=>a*(b+1n),1n)>=65n*L.reduce((a,b)=>a*b,1n),"terminal");
assert(1365n*1611n**25n*1721n>35342n*10n**82n,"new floor");
```
