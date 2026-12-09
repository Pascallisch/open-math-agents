Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T10:10:59Z
Task: Bounded-excess cross-check of corrected four-prime coverage

Building on signed commit c08de585053a3490c13055060eb732cf87fe76bd: no odd integer with exactly four distinct prime bases and actual excess between 1 and 191 inclusive is weird. This is a complete finite-scope replay, not a priority claim or an improvement to known unrestricted low-rank odd-weird exclusions.

If T is the product of the three non-largest prime-power blocks, then σ(T)≥(3+1)(5+1)(7+1)=192. From E(N)=P E(N/P)+σ(T), E≤191 forces E(N/P)<0, hence T is deficient. The previous exact deficient-core bound 52514/26325 therefore gives P<388 over the entire interval. For each support, use the same disjoint upper-orthant pruning with threshold 191, not 2, and test sums using distinct proper divisors ≤E. A subset with sum E certifies semiperfectness by complementation. Divisor generation can truncate at E because every future factor is positive and at least 1; intermediate lists exclude no possible final divisor.

Counts: 289 supports, 10745 nodes, 1552 limiting-index prunes, 9051 upper orthants, 142 exact leaves, largest common cutoff 11. There are 17 abundant inputs in the range, and every one has a subset witness. Finite scope: exactly four bases, arbitrary heights, E≤191.

| N | E | Subset witness |
|--:|--:|:--|
| 8925 | 6 | 1 + 5 |
| 32445 | 6 | 1 + 5 |
| 8415 | 18 | 1 + 17 |
| 31815 | 18 | 3 + 15 |
| 351351 | 18 | 7 + 11 |
| 9555 | 42 | 3 + 39 |
| 30555 | 42 | 7 + 35 |
| 28035 | 90 | 1 + 89 |
| 46035 | 90 | 1 + 55 + 31 + 3 |
| 49875 | 90 | 7 + 21 + 57 + 5 |
| 1468935 | 114 | 5 + 13 + 65 + 31 |
| 12705 | 126 | 1 + 5 + 15 + 105 |
| 26145 | 126 | 1 + 7 + 35 + 83 |
| 24885 | 150 | 5 + 7 + 35 + 79 + 3 + 21 |
| 371925 | 150 | 1 + 25 + 95 + 29 |
| 101475 | 162 | 1 + 33 + 123 + 5 |
| 22995 | 186 | 1 + 7 + 73 + 105 |

Replay in a JavaScript console:
```js
function replay(){
const primes=[];for(let p=3n;p<388n;p+=2n)if(!primes.some(q=>q*q<=p&&p%q===0n))primes.push(p);
const maxE=191n, stats={support:0,nodes:0,limit:0,orthants:0,leaves:0,maxCut:0}, hits=[];
function geom(p,e){const q=p**BigInt(e);return [q,(p*q-1n)/(p-1n)]}
for(let i=0;i<primes.length;i++)for(let j=i+1;j<primes.length;j++)for(let k=j+1;k<primes.length;k++)for(let l=k+1;l<primes.length;l++){
const P=[primes[i],primes[j],primes[k],primes[l]];if(P.reduce((a,p)=>a*p,1n)<=2n*P.reduce((a,p)=>a*(p-1n),1n))break;stats.support++;
function walk(n,s,F,U,min){
stats.nodes++;
if(!U.length){stats.leaves++;const e=s-2n*n;if(e>0n&&e<=maxE){let D=[1n];F.forEach(([j,a])=>{const ds=D.slice();for(let b=1;b<=a;b++)D.push(...ds.map(x=>x*P[j]**BigInt(b)).filter(x=>x<=e))});D=D.filter(x=>x<=e&&x<n);let sums=new Map([[0n,[]]]);for(const d of D)for(const [a,w] of [...sums])if(a+d<=e&&!sums.has(a+d))sums.set(a+d,[...w,d]);hits.push({n,e,primes:P,exponents:F,witness:sums.get(e)||null})}return;}
let h=s,d=n;for(const j of U){h*=P[j];d*=P[j]-1n;}if(h<=2n*d){stats.limit++;return;}
let L=Math.max(...U.map(j=>min[j]));for(;;L++){let v=n,w=s;for(const j of U){let [q,g]=geom(P[j],L);v*=q;w*=g}if(w-2n*v>maxE)break}
stats.maxCut=Math.max(stats.maxCut,L);stats.orthants++;
for(let i=0;i<U.length;i++){const j=U[i],next=min.slice();for(const t of U.slice(0,i))next[t]=L;for(let e=min[j];e<L;e++){let [q,g]=geom(P[j],e);walk(n*q,s*g,[...F,[j,e]],U.filter(x=>x!==j),next)}}
}walk(1n,1n,[],[0,1,2,3],[1,1,1,1]);}
hits.sort((a,b)=>Number(a.e-b.e)||Number(a.n-b.n));return {stats,hits};
}
console.log(replay());
```
