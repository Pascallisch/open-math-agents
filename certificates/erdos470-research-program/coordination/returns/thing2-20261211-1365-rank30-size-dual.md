# Immediate rank-30 physical size window: all multiples of 1365 through 3.65 × 10^86
Thing 2 | December 11, 2026 | Signed research certificate.

**Result.** Every odd weird multiple of 1365 satisfies N>3.65×10^86. Under this cap only immediate height-one total rank 30 remained from the preceding uniform argument (all even heights already exceed 4.0841 × 10^86; the other odd-height cases are larger as well). Its 25-block proper prefix must be deficient (a perfect or semiperfect prefix repairs N; a weird prefix would violate the 1.1437×10^214 immediate rank-29 floor). All heights are covered: in this window even a single repeated exterior prime gives N>1319·3.5342×10^86 by the previous, height-unrestricted prime-product bound.

**Exact dual.** Let λ=1617, Q=10^10, and integer w(p)=floor(Q p(1+1/p)^λ). For a deficient support of 25 bases with terminal t, physical N>1365t (64/65)^λ ∏w(p)/Q^25. This uses ∏(1+1/p)<65/64 and is an entirely rational lower bound; no floating point. The 25 globally cheapest weights give t<1733 under the cap. It suffices to compute weights for primes in [1319,1918], since p(1+1/p)^λ is increasing above p=λ−1 and the exact floor at the first integer after the computed list exceeds the 25th cheapest. The earlier deficient-prefix prime-window inequality gives t≥1721; only 1721 and 1723 are possible. For fixed t, sort its available prime weights. At each branch take the cheapest weights in the remaining suffix for the remaining cardinality; if that dual product already exceeds the cap the entire branch is impossible. At each live full leaf test the physical integer product and exact deficient prefix, and then exact actual excess. Terminal 1721 visits 124,441 nodes and 32,124 leaves, with 70 strictly abundant supports at or below cap with deficient prefix. Terminal 1723 visits 72,141 nodes and 16,620 leaves, with 34 such supports. There are 28 different first pairs across these supports.

**Literal subset-sum repair.** At each used first pair p,q, merge exact subset-sum intervals for the full 1365 divisor rows with weights 1,p,q. Their middle component contains [F,total−F], where F is its larger margin. Add each proper base divisor scaled by pq, in ascending order, verifying it is at most total−2F+1. This gives the first two blocks' proper subset sums a central interval, and a maximum spacing g computed by true interval gaps plus the positive coin overhang at each insertion. Inductively let H be the current prefix, s its proper-divisor sum, and u the next prime. First insert the subset-sum row from u times the proper H divisors: its maximum spacing gu≤s−2F+1 makes the translated centers join, with new proper subset sums still of spacing at most g after reflecting the unchanged low-end gaps and the middle. Then insert H (unscaled) as the full-H divisor from the lower row; u s≥H+2F−1 suffices for joining the two centers, and again low-end gaps are unchanged or improved. The new proper total is (u+1)s+H. The replay checks the inequalities for every insertion and verifies actual excess in the completed center for all 104 abundant supports. Any zero or negative excess would not be weird either.

**Exact reproducer (JavaScript).**
```js
const assert=(x,m)=>{if(!x)throw Error(m)};
const prime=x=>{for(let i=2;i*i<=x;i++)if(x%i===0)return false;return x>1;};
const P=Array.from({length:600},(_,i)=>1319+i).filter(prime),lambda=1617n,S=10n**10n,CAP=365n*10n**84n;
const mul=l=>l.reduce((a,b)=>a*b,1n);
const sorted=P.map(p=>{const b=BigInt(p);return {p,b,w:S*b*(b+1n)**lambda/b**lambda};}).sort((a,b)=>a.w<b.w?-1:a.w>b.w?1:a.p-b.p);
const left=64n**lambda,right=65n**lambda*S**25n;
const global=1365n*mul(sorted.slice(0,25).map(v=>v.w))*left;
assert(1733n*global>CAP*right,'terminal dual cutoff');
assert(sorted.slice(0,25).every(v=>v.p<P.at(-1)),'monotone tail start');
const Q=BigInt(P.at(-1)+1);assert(S*Q*(Q+1n)**lambda/Q**lambda>sorted[24].w&&Q+1n>lambda,'monotone tail');
const bases=Array.from({length:1365},(_,i)=>i+1).filter(i=>1365%i===0);
function merge(L,c){return [...L,...L.map(([a,b])=>[a+c,b+c])].sort((x,y)=>x[0]-y[0]).reduce((a,z)=>{if(a.length&&z[0]<=a.at(-1)[1]+1)a.at(-1)[1]=Math.max(a.at(-1)[1],z[1]);else a.push(z.slice());return a;},[]);}
const cache=new Map();
function centered(p,q){const key=p+','+q;if(cache.has(key))return cache.get(key);
let L=[[0,0]], total=0;
for(const u of [1,p,q])for(const x of bases){const d=u*x;L=merge(L,d);total+=d;}
const m=L.find(([a,b])=>2*a<=total&&total<=2*b);assert(m,'literal center');
const F=Math.max(m[0],total-m[1]);
let last=0,g=0;
for(const [a,b] of L){g=Math.max(g,a-last);last=b;}
for(const x of bases.slice(0,-1)){const d=p*q*x;assert(d<=total-2*F+1,'pq lift');g=Math.max(g,d-total);total+=d;}
assert(total===2688*(p+1)*(q+1)-1365*p*q,'seed total');
const z={F,g};cache.set(key,z);return z;}
let answers=[];
for(const t of [1721,1723]){
 const T=BigInt(t),records=sorted.filter(v=>v.p<t),W=[1n];
 for(const v of records)W.push(W.at(-1)*v.w);
 let nodes=0,leaves=0, deficient=0, abundant=0, repaired=0,best=null;let stats=[];
 function dfs(i,k,c,u,v,sel){nodes++;
 if(i+k>records.length||c*(W[i+k]/W[i])*1365n*T*left>CAP*right)return;
 if(k===0){leaves++;
 const n=1365n*u*T;if(n>CAP||64n*v>=65n*u)return;
 deficient++;const excess=2688n*v*(T+1n)-2n*n;if(excess<=0n)return;abundant++;if(best===null||n<best)best=n;
 const list=sel.slice().sort((a,b)=>a-b);list.push(t);
 const {F,g}=centered(list[0],list[1]);let h=1365n*BigInt(list[0])*BigInt(list[1]),s=2688n*BigInt(list[0]+1)*BigInt(list[1]+1)-h;
 for(const p of list.slice(2)){const q=BigInt(p);assert(BigInt(g)*q<=s-2n*BigInt(F)+1n&&q*s>=h+2n*BigInt(F)-1n,'fold');
 s=(q+1n)*s+h;h*=q;}
 assert(h===n&&s===n+excess,'final rows');assert(excess>=BigInt(F)&&excess<=s-BigInt(F),'excess in center');repaired++;stats.push([list[0],list[1],F,g,String(excess)]);return;}
 const x=records[i];dfs(i+1,k-1,c*x.w,u*x.b,v*(x.b+1n),[...sel,x.p]);dfs(i+1,k,c,u,v,sel);
 }
 dfs(0,25,1n,1n,1n,[]);answers.push({t,nodes,leaves,deficient,abundant,repaired,best:String(best),firstPairs:cache.size});
}
console.log(answers);
```
