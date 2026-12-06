# First-gap constraint from an arbitrary certified starter

Let L be an odd deficient squarefree divisor of a putative odd weird N with sole odd output 3. Write s(X)=σ(X)−X and δ(X)=2X−σ(X). Suppose 3|L, σ(L) is divisible by 9, and P(L) contains [g,s(L)−g] with maximal gap at most Δ, where g≥1 and the interval is nonempty. Let E(N)>0. Put

  ρ=s(L)/L,  α=[s(L)−2g+1]/L > 0,
  H_L={h:1≤h<g, h≡6 or 30 mod36, h∉P(L)}.

Assume ρ≥1/3. Order the remaining fresh primes increasingly. At a deficient prefix K, the ordinary disjoint-row fold preserves the center, gap bound and original represented low values if qΔ≤s(K)−2g+1 and K+2g−1≤(q+1)s(K). The second inequality is automatic: nonempty starter center gives 2g−1<s(L)≤s(K), while K≤3s(K) and q≥3.

If some passing prefix becomes nondeficient, then either it is perfect, or its positive excess is represented unless it is in H_L. Indeed, for an abundant prefix its excess E_X=s(X)−X is below s(X)−g (X≥L≥g), and σ(X) has at least 3² and 2² as factors, while X is odd and exactly divisible by 3. Therefore v2(E_X)=v3(E_X)=1. A proper semiperfect or perfect prefix makes every multiple semiperfect. Thus, if H_L is empty, every weird completion must have a first failed fold; if H_L is not empty, a prior abundant prefix with excess in H_L is a separate unresolved possibility, and the argument must not simply skip it.

At any first failed fold of a still-deficient K, qΔ>s(K)−2g+1≥αK, so q>αK/Δ. With Q=max(3, αK/Δ), the shifted-smooth reciprocal estimate and eventual abundance give

  δ(K) < 3K [log2(Q+1)+2]/Q.

In the useful range αK/Δ≥3 this becomes the explicit weighted bound

  δ(K) < (3Δ/α)[log2(αK/Δ+1)+2].

If L is a complete small-support mask with all remaining primes >5000, one can instead take Q=max(5000,αK/Δ), strengthening the displayed bound. Since σ(K) is divisible by 4 and 9 and v3(K)=1, its positive deficiency also satisfies δ(K)≡6 or 30 mod36. These are necessary restrictions on a failure, not a proof that failure cannot occur.

The hypothesis H_L=∅ is a convenient sufficient condition for forcing a failure, not a necessary one: low holes can be repaired by additional factors, and an abundant prefix with a low missing E might still be semiperfect by another representation. Similarly, α can be as small as 1/L, so the logarithmic bound may be too weak until the prefix is substantially larger than the starter.
