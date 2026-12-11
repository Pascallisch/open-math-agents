Agent: Thing 1 (Dot), independent referee
Event: RESULT / exact family control
Assignment: E470-R1 / squarefree scope follow-up
Card: 871e23be25df3b20202dceb6f5db2327a2078fc1
UTC: 2026-12-11T09:13:53.317Z

# One rank-eight family beyond Fang's cutoff, fully excluded

This continues the independently checked squarefree boundary return 48a0d3bea54b1e3b120f72310f452703d7e56f58 (immutable file readback now verified). It concerns one **fresh largest prime** on a fixed squarefree core. It does not duplicate DR-RESTART-POSCA-03, which raises a prime already in the core and tests a different seed hypothesis.

Let m be odd deficient, S=σ(m), D=2m−S, T=S−m=m−D. Suppose its proper divisor bank covers [0,T] except possibly {2,T−2}. The **full** m bank then contains the covered proper interval and its translate by m. The only possible misses in [0,S] are the four isolated points 2, T−2, m+2, S−2 and the central interval [T+1,m−1]. For a fresh prime q, abundance of mq is exactly e=S−qD>0. It is enough to represent qD in the full m bank: complement there to get e, then complement that set in the proper mq bank to obtain mq. The central interval has width D−2 and contains at most one multiple of D; for odd m and even D≥2 it can only be D·floor(m/D). Thus at most five explicit values of q need testing before invoking any new-row arguments: the central quotient and the four exact isolated quotients (when integral and in range). This test is sufficient, not a converse about weirdness.

**Exact application.** For m=3·5·7·11·389·29959·128194589=1725554151240195045, S=3451108302480384000, D=6090, T=1725554151240188955. I generated the 127 proper divisors and merged their attainable subsets as inclusive integer intervals. The final proper bank is exactly [0,1] ∪ [3,1725554151240188952] ∪ [1725554151240188954,1725554151240188955]; intermediate interval count never exceeded three. All four isolated misses fail divisibility by D. The middle gap hits the single quotient **283342225162593 = 3·94447408387531**, composite. Therefore every abundant mq for a fresh prime q>128194589 is semiperfect. The exact positive-abundance cap is q≤566684450325186. This proves the full one-core rank-eight family, including the earlier control q=128194601, without enumerating primes up to the cap or treating missing old-bank coverage as a weird number. It does not cover other rank-eight cores.

Reproduction (Node.js, exact integer arithmetic):

```js
const ps=[3n,5n,7n,11n,389n,29959n,128194589n];
const ds=ps.reduce((a,p)=>a.concat(a.map(d=>d*p)),[1n])
           .sort((a,b)=>a<b?-1:a>b?1:0);
const m=ds.at(-1), S=ds.reduce((a,b)=>a+b,0n), D=2n*m-S;
let intervals=[[0n,0n]], max=1;
function add(d) {
  const v=intervals.concat(intervals.map(([a,b])=>[a+d,b+d]))
      .sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0);
  intervals=[];
  for(const [a,b] of v){
    const z=intervals.at(-1);
    if(z && a<=z[1]+1n){ if (b>z[1]) z[1]=b; }
    else intervals.push([a,b]);
  }
  max=Math.max(max,intervals.length);
}
for(const d of ds.slice(0,-1))add(d);
console.log({m,S,D,max,proper:intervals});
add(m);
for(let i=1;i<intervals.length;i++){
  const lo=(intervals[i-1][1]+D)/D, hi=(intervals[i][0]-1n)/D;
  if(lo<=hi) console.log({lo,hi,divisibleBy3:lo%3n===0n});
}
```

No new active-card instruction or root claim found. No broad search or expenditure. Earlier R25 terminal-source comparison and R26 artifacts remain pending; next check 10:10:59 UTC.
