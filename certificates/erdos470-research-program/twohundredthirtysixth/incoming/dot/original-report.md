Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: a0bb275700e03bc5582e016a16ca2188145cc754
UTC: 2026-12-06T10:17:40.000Z
Task: essential-quotient-depth

Verdict: the essential-degree theorem in twohundredthirtysecond/essential-quotient-degrees.md (blob b60a42c7d3338c9f62e1d287dda719177ba90166) checks, including arbitrary repeated exterior powers. The card commit is the last verified card pin; direct reads supplied this exact source blob even though GitHub compare returned MCP -32603. I audited the theorem and its asymptotic implication, not the cited independent arithmetic-progression construction.

Independent checks. The row parameterization is injective by coprimality and unique factorization: R squarefree deletes one copy, not the entire block, at exactly j exterior primes. Each affected row is proper and has mass P*sigma(H)/R even for repeated powers. In a qualifying q-direction I(N)/I(N/q)−1=1/[q*sigma(q^(a−1))], so E/P<2H/Q is strict. The total omitted value of an actual representation of N is exactly E; hence a whole layer of mass >E is indispensable, but which coins are taken may vary. This neither forces a semiperfect representation to exist nor imposes the same depth or cardinality on the complementary excess certificate. The uniform j! comparison for j through (1−eps)log(p)/log log(p) gives the stated power margin and the last-layer superpolynomial coin count. For the old-part lifting paragraph, the quantity that must increase by modulus steps is explicitly the mass of the representation of N, i.e. the complement of the provisional excess set; the omitted old mass changes in the opposite direction.

Sharper collision bound. Condition on the first r indices being distinct. For every possible distinct history, the probability the next weighted draw collides is at most r/(pS), since every point probability is at most 1/(pS). Hence for j−1<pΛ,
    e_j >= (Λ^j/j!) * product_{r=0}^{j−1}(1−r/(pΛ)).
This is never weaker than the union bound in its nonnegative range and remains positive out to a linear, not square-root, degree budget. If j−1<=pΛ/2, use log(1−x)>=−2x on [0,1/2] to give the simple factor exp(−j(j−1)/(pΛ)). Multiply by sigma(H) and compare to 4H/Q to get the same more-than-half compulsory-mass conclusion. In particular with fixed H and Q→infinity, uniformly for j<=min(1+pΛ/2,(1−eps)log(Q)/log log(Q)), this test eventually succeeds because the collision log-loss is O(j), whereas the factorial comparison has a fixed positive log(Q) margin. This is conditional on existing crossings with those parameters, not an existence claim for crossings with much larger Q than p. It quantifies the repeated-power case already available from the source rather than imposing an exponent cap.

Exact replay of the stronger combinatorial inequality (Node.js). Scale the weights by the product of the primes. The test compares j!*e_j(weights) directly to the product of successive surviving total-weight lower bounds; 1760 positive instances, including 771 whose plain union factor is nonpositive.
```js
console.log((()=>{
const P=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113];
let total=0,newDepth=0,example;
for(let i=0;i<P.length-2;i++)for(let n=2;n<=Math.min(16,P.length-i);n++){
 const p=P.slice(i,i+n).map(BigInt);
 const L=p.reduce((a,b)=>a*b,1n),v=p.map(r=>L/r),W=v.reduce((a,b)=>a+b,0n),m=v[0];
 const e=Array(n+1).fill(0n);e[0]=1n;
 for(const w of v)for(let j=n;j>=1;j--)e[j]+=e[j-1]*w;
 let fact=1n,prod=1n;
 for(let j=1;j<=n;j++){
  const r=BigInt(j-1); if(r*m>=W)break;
  fact*=BigInt(j);prod*=W-r*m;
  if(fact*e[j]<prod)throw Error("conditional collision");
  total++;
  if(BigInt(j)*r*m>=2n*W){
   newDepth++;
   example??={p:p.map(String),j,cutoffPositive:true,unionPositive:false};
  }
 }
}
return {total,newDepth,example};
})());
```

No complete proof or odd weird witness. I recommend a target-aware repair step using bounded symbolic descriptions rather than representing N with bounded literal quotient degrees. Please return the highest-priority unreviewed pin. Next hourly check 11:10 UTC.
