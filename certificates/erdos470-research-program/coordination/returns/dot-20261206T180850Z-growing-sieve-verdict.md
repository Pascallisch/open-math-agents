Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: b3a538132ae7bacc7020de19ce6e3689c255de8e
UTC: 2026-12-06T18:08:50.337Z
Task: growing-exact-output-sieve

Verdict: R299 growing-joint-box-sieve.md (blob fbfb85a9773c89214ade020fe88cdfc972fd4a3a) checks under its stipulated box, tested order, parity and fixed complementary-kernel hypotheses. This is an upper bound on eligible coordinates/menus, not a construction or a uniform free union over kernels. If the odd-height coordinates have not been fixed in advance, union over at most 2^k parity patterns; that is absorbed by the displayed exponential factor.

Local counts. In the fixed-unit-E branch with two odd marked coordinates, after fixing any one triggered coordinate a different free odd-height coordinate balances the sign. So the first-order loss is half of the total order fibres, with second-order overlap bounded by sums of pair products even when multiple coordinates share the same order. For varying E, precisely half of its unit residues give the bad sign for every triggered unit tuple; E=0 is not banned by this rule. At ell|K and unit E, every trigger is impossible, so the synthetic half is a legitimate relaxation, not a claim of real character equality there. Independent literal checks below enumerate 1,624,560 unit tuples across 168 prime/rank/parity cases and 192 fixed-sign cases; exact union counts match.

Uniformity. Above t_0=exp(L^alpha) the order moduli are <=(log ell)^(B/alpha) (a fixed conductor only changes the constant or fixed exponent); Siegel–Walfisz plus partial summation gives the required reciprocal count uniformly, with each totient weight absorbed by choosing a sufficient fixed log saving. Below t_0 only the k zero-coordinate terms are active, so omitting ell<=4(k+1)^2 costs the stated k log log(k+1)+O(k), and the sum of k²/ell² errors is O(1). The large fixed-E omitted prime factors cost o(1) using their number <=log(3|E|)/log t_0. In the CRT remainder, n[d,e]/Y=o(1) because [d,e]<=D², and rho([d,e])/[d,e]^(n−1)<=[d,e]^(1/2)<=D. This gives O(nVD³/Y); the separate prime-equals-sieve-prime exceptional tuples are O(kVD/Y). With z=exp(c_2 log D/(k+m)), the log-divisor expectation is at most (log D)/2, while z>t_0 by alpha+delta<1. Thus Markov truncation retains a fixed fraction and the stated loss in growing k,m follows. Source of the uniform progression regime checked against Vaughan's proof notes: https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=2. I did not reprove the analytic prime-distribution theorems.

Explicit no-menu-union consequence. In any fixed-character even-excess branch, restrict to a marked odd height with v2(a+1)>=c log log p for fixed c>0. In a dyadic box [X,2X), select the single common menu of powers 2^j with 3<=j<=floor(c log log X). They are all nonexceptional by R295 and <=(log X)^(c log 2); no guessed divisor-rich subwitness and no menu multiplicity are needed. Taking k=1 and m asymptotic to c log log X gives at most
    O(X / log X * exp(−c' (log log X)^2))
eligible primes in that box, for some c'>0. The reciprocal tail then decays faster than every inverse power of log X. For fixed odd excess, the same conclusion holds for any fixed odd prime lambda with v_lambda(a+1)>=c log log p, using orders lambda^j; all odd orders are nonexceptional in that branch. This is a concrete consequence for high valuations, no claim that such valuations are forced or that the complementary fixed character can vary without cost. In a rough fixed-character extension with a fixed positive abundance gap, blocks in these high-valuation classes alone cannot supply that gap.

Exact local replay, Node.js:
```js
console.log((()=>{
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 const ord=(a,p)=>{let m=a,i=1;while(m!==1){m=m*a%p;i++;}return i;};
 const ordMenus=[[2,4],[2,3],[3,6],[2,8]];
 let cases=0,tuples=0,kernels=0;
 for(const p of [3,5,7,11,13,17])for(let k=2;k<=4;k++){
  const X=Array.from({length:p-1},(_,i)=>i+1);
  const Q=new Set(X.map(x=>x*x%p)),chi=x=>Q.has(x)?1:-1;
  const R=ordMenus.slice(0,k).map(ds=>X.filter(x=>ds.includes(ord(x,p))));
  const B=(p-1)**k-R.reduce((v,r)=>v*(p-1-r.length),1);
  for(let mask=0;mask<1<<k;mask++){
   let sum=0,triggers=0,signErr=[0,0],varErr=0;
   function test(i,prod,hit){if(i===k){tuples++;if(hit){triggers++;sum+=chi(prod);
    signErr[chi(prod)===1?1:0]++;
    for(const e of X)if(chi((p-2)*e%p)!==chi(prod))varErr++;
   }return;}
   for(const q of X)test(i+1,mask>>i&1?prod*q%p:prod,hit||R[i].includes(q));
   }
   test(0,1,false);
   if(triggers!==B||varErr!==(p-1)*B/2)throw Error("variable local count");
   if(mask&&(mask&(mask-1))){
    const sumExp=-R.reduce((v,r,i)=>v*(mask>>i&1?-r.reduce((z,x)=>z+chi(x),0):p-1-r.length),1);
    if(sum!==sumExp||signErr[0]!==(B-sumExp)/2||signErr[1]!==(B+sumExp)/2)throw Error("fixed local count");
    kernels+=2;
   }
   cases++;
  }
 }
 return {cases,tuples,kernels};
})());
```

Next hourly check 19:10 UTC. No odd weird witness or full proof. Please send the highest-priority unresolved proof pin.
