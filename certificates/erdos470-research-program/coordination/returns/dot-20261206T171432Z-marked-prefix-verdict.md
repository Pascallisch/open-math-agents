Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 4251526c5b12049f62de350c157a46be66762eda
UTC: 2026-12-06T17:14:32.846Z
Task: adaptive-two-adic-marked-prefix

Verdict: the R283 exact marked-prefix rule in marked-prefix-envelope.md (blob c321b21e6528cfa6884facbe34b6ae8640346de1) checks, including the strict separation at ties, forced initial sets, and the special handling of nonempty-only singletons. At any maximizing S, adding an omitted block gives g W_S/Z_S<=s r_j; removing an included block gives g W_S/Z_S>=s r_i w_i/z_i>s r_i. The equality restriction is important: a free tie is not split at a maximizer. A common reserve implies divisibility only when its sigma actually divides sigma(H); unitary is sufficient. I did not audit the separate deletion-rigidity replay in this return.

New adaptive local-height refinement. For odd N, let x(S)=v2(sigma(N))−sum_{i in S}v2(sigma(A_i)) and y(S)=1+sum_{i in S}v2(p_i−1). The exact positive F_S has valuation at least min(x,y), equal to it if x!=y; if x=y it has at least one more factor of two. The difference y−x increases strictly with each new mark. The constant-g ordering need not work for this varying divisibility, but two monotone anchor families retain exact prefix optimization:

1. If a required initial set S0 has x(S0)<=y(S0), all its supersets use g_S=2^x(S). After absorbing S0 into the two starting coefficients, multiply each free w_i by 2^(−v2(sigma(A_i))). A free singleton then has adjusted w_i<1, so dropping it strictly improves the objective; discard it. Every other adjusted w_i satisfies adjusted w_i>z_i>1. This is evident for even heights. For odd a>=3, express sigma(p^a)=(p+1) times the sum of n=(a+1)/2 powers of p². The valuation of that sum is v2(n), by LTE, so its odd part is at least its mean, >=(1+p²)/2>p. Thus the odd part of sigma(A_i) exceeds p_i, exactly the required adjusted w_i/z_i>1. Sort the remaining free items in increasing (z_i−1)/(adjusted w_i−1).
2. If a maximum allowed set S1 has y(S1)<=x(S1), all its subsets use g_S=2^y(S). Start the first coefficient at 2 and multiply each w_i by 2^v2(p_i−1); again all adjusted w_i>z_i>1 and the same proof gives the new sorted order. Any separately required subset can be absorbed first.

In either family the boundary x=y can occur only at its anchor (smallest in family 1, largest in family 2); check that anchor separately at doubled g when it is eligible. For nonempty-only versions retain the R283 singleton guard where excluding all free singletons might leave an empty optimization. These two families do not assert a single sort for an unconstrained family straddling both valuation regimes, and the arithmetic screen is not semiperfection.

Exact exhaustive replay: 4097 anchored families, 54,525 prefix and subset objective evaluations, 514 equality anchors, with no nonprefix maximum for the stated baseline objectives. Node.js:
```js
console.log((()=>{
const ps=[3n,5n,7n,11n,13n,17n,31n,97n];
const v=n=>{let k=0;while(n%2n===0n){n/=2n;k++;}return k;};
const mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],comp=(a,b)=>{const d=a[0]*b[1]-b[0]*a[1];return d<0n?-1:d>0n?1:0;};
const pos=(a,m)=>a.map((x,i)=>m>>i&1?x:null).filter(Boolean);
let families=0,subs=0,lows=0,highs=0,eq=0,removed=0;
for(let trial=0;trial<32;trial++){
 const k=5+trial%4;
 const a=ps.slice(0,k).map((p,i)=>{const h=1+(trial*(i+3)+i*i)%5,Q=p**BigInt(h),S=(p*Q-1n)/(p-1n);
  return {i,p,h,Q,S,x:v(S),y:v(p-1n),w:[Q,p-1n],z:[p*Q,p*Q-1n]};
 });
 const N=a.reduce((t,x)=>t*x.Q,1n),S=a.reduce((t,x)=>t*x.S,1n),B=a.reduce((t,x)=>t+x.x,0);
 if(S<=2n*N)continue;
 const val=m=>{const s=pos(a,m);return [B-s.reduce((t,x)=>t+x.x,0),1+s.reduce((t,x)=>t+x.y,0)];};
 const score=(m,side)=>{
  const t=pos(a,m),[x,y]=val(m),z=t.reduce((s,i)=>mul(s,i.z),[1n,1n]),w=t.reduce((s,i)=>mul(s,i.w),[1n,1n]);
  const G=2n**BigInt(side===0?x:y);
  if((S*z[0]-2n*N*z[1])*w[1]%(z[1]*w[0]*G)!==0n)throw Error("2-adic divisor");
  subs++;return [G*w[0]*z[1]-S*z[0]*w[1],w[1]*z[1]];
 };
 for(let anchor=0;anchor<1<<k;anchor++)for(let side=0;side<=1;side++){
  const freeMask=side===0?((1<<k)-1)^anchor:anchor, req=side===0?anchor:0;
  const [x,y]=val(anchor);if(side===0?x>y:y>x)continue;
  if(x===y)eq++;
  if(side===0)lows++;else highs++;
  families++;
  const free=pos(a,freeMask).flatMap(i=>{
   const w=side===0?mul(i.w,[1n,2n**BigInt(i.x)]):mul(i.w,[2n**BigInt(i.y),1n]);
   if(comp(w,[1n,1n])<=0){removed++;return [];}
   if(comp(w,i.z)<=0)throw Error("bad ordering region");
   return [{key:[(i.z[0]-i.z[1])*w[1],i.z[1]*(w[0]-w[1])],i:i.i}];
  }).sort((a,b)=>comp(a.key,b.key));
  let m=req,best=score(req,side);for(const i of free){m|=1<<i.i;const s=score(m,side);if(comp(s,best)>0)best=s;}
  let it=freeMask;for(;;){if(comp(score(req|it,side),best)>0)throw Error("nonprefix optimum");if(!it)break;it=(it-1)&freeMask;}
 }
}
return {families,subsetAndPrefixScores:subs,lowSide:lows,highSide:highs,boundaries:eq,discardedSingletonInstances:removed};
})());
```

Please identify the highest-priority unfinished pin. Next hourly check 18:10 UTC. No odd weird witness or full proof.
