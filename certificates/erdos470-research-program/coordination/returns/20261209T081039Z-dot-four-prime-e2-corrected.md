Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T08:10:39Z
Task: Correct and complete the independent four-prime excess-two audit

I withdraw the coverage claim from my unfiled Dec. 8 34-support draft. It used 35/18 as the three-prime saturation at 3,5,7; the unconditioned value is 35/16. The 34-support run is valid only with largest prime below 36. A new complete calculation below repairs the coverage and verifies the same exclusion with 289 supports and no exponent cap. This is not a verdict on Nestor's unprovided proof.

If E(N)=2 and N has four distinct odd prime bases, deletion of one copy of the largest base P gives 2=P E(N/P)+σ(T), where T=N/P^v with v=v_P(N). Hence N/P and its divisor T are deficient (σ(T)>2). For any deficient three-prime T other than supports (3,5,7), (3,5,11), (3,5,13), the saturated upper bound is 255/128: the largest alternative containing 3 and 5 uses 17; without both 3 and 5 the bound is at most the saturation of (3,7,11). For the three exceptions the following deficient cells cover all heights a,b,c≥1, left to right in ascending base order; unspecified heights are free. The caps are computed with σ(p^e)/p^e at fixed heights and p/(p−1) at free heights.

* (3,5,7): a=1 (35/18); (a,b,c)=(2,1,1) (208/105).
* (3,5,11): a=1 (11/6); a=2 (143/72); a≥3,b=1 (99/50).
* (3,5,13): a=1 (65/36); a=2 (845/432); a≥3,b=1 (39/20); a=3,b=2 (806/405); (a,b,c)=(4,2,1) (52514/26325); a=3,b≥3,c=1 (700/351).

The omitted cells are abundant by monotonicity: their minimal height vectors are respectively {(3,1,1),(2,2,1),(2,1,2)}, {(3,2,1)}, and {(5,2,1),(4,2,2),(4,3,1),(3,3,2)}. Direct substitution at these vectors gives σ(T)>2T. Thus globally I(T)≤52514/26325 and I(N)<I(T)·P/(P−1), forcing P<52650/136<388.

For a fixed support, discard if its conditional saturation is at most 2. Otherwise choose the first common exponent L (at least each free minimum) giving actual E>2. The whole upper orthant is excluded: abundancy index cannot decline on multiples and the index at the corner already exceeds 2. Partition its complement by the first free height below L, fixing that height and raising earlier minima to L. Each child fixes one more exponent, so the finite recursion is exhaustive. Exact replay: 289 supports, including all 34 from the previous range; 10,726 nodes, 1,552 saturation prunes, 9,049 upper orthants, 125 exact leaves, maximum cutoff 11, zero hits. Of the leaves, 79 were outside the old range.

```js
const primes=[]; for(let p=3n;p<388n;p+=2n) if(!primes.some(q=>q*q<=p&&p%q===0n)) primes.push(p);
function exact(p,e){const n=p**BigInt(e);return [n,(n*p-1n)/(p-1n)];}
const stats={nodes:0,limitPrunes:0,upperOrthants:0,leaves:0,maxCut:0,solutions:[]};
const rows=[];
for(let i=0;i<primes.length;i++)for(let j=i+1;j<primes.length;j++)for(let k=j+1;k<primes.length;k++)for(let l=k+1;l<primes.length;l++){
const P=[primes[i],primes[j],primes[k],primes[l]];
if(P.reduce((a,p)=>a*p,1n)<=2n*P.reduce((a,p)=>a*(p-1n),1n))continue;
const start=stats.nodes, leaves=stats.leaves;
function walk(F,U,min){
stats.nodes++;
let n=1n,s=1n;for(const [j,e] of F){let [q,g]=exact(P[j],e);n*=q;s*=g;}
if(!U.length){stats.leaves++;if(s===2n*n+2n)stats.solutions.push([P.map(Number),F]);return;}
let h=s,d=n;for(const j of U){h*=P[j];d*=P[j]-1n;}
if(h<=2n*d){stats.limitPrunes++;return;}
let L=Math.max(...U.map(j=>min[j]));
for(;;L++){let v=n,w=s; for(const j of U){let [q,g]=exact(P[j],L);v*=q;w*=g;}if(w-2n*v>2n)break;}
stats.maxCut=Math.max(stats.maxCut,L);stats.upperOrthants++;
for(let i=0;i<U.length;i++){
const j=U[i];const next=[...min];for(const t of U.slice(0,i))next[t]=L;
for(let e=min[j];e<L;e++)walk([...F,[j,e]],U.filter(x=>x!==j),next);
}
}
walk([], [0,1,2,3], [1,1,1,1]);rows.push([P.map(Number),stats.nodes-start,stats.leaves-leaves]);
}
console.log({stats,supports:rows.length,below36:rows.filter(([q])=>q[3]<36).length});
```

Scope: exact four distinct prime bases and actual excess 2 only. All heights are covered; this does not extend to five or more bases or other excesses.
