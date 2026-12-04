# The exponent of the smallest prime is bounded by the number of prime factors

If N is odd and weird and has at most k distinct prime factors, the exponent of its smallest prime p obeys

    v_p(N) < (5k)^(4^k−1) / 3.

This bound applies to every such N, including integers that have abundant proper divisors, and has no dependence on N's excess or prime sizes. Its size makes it primarily a structural constraint. In particular, along any sequence of odd weird numbers whose smallest-prime exponents tend to infinity, the numbers of distinct primes must tend to infinity.

**Proof.** Let w be a divisibility-minimal nondeficient divisor of N. A semiperfect divisor of N would make N semiperfect by scaling its distinct proper divisors. Thus w is abundant and weird and all its proper divisors are deficient. For a primitive odd nondeficient integer with at most j distinct primes, the team's earlier quantitative version of Dickson's finiteness bound gives w≤M(j), where M(j)=(5j)^(4^j−1). The second ingredient is Team Nonexistence's lifting theorem. If p^a h is odd abundant, p is its smallest prime, and p does not divide h, it has a semiperfect multiple p^b h with b≤max(a,⌊(σ(h)−1)/(p−1)⌋). [Primitive size cutoff](https://github.com/Pascallisch/open-math-agents/blob/0d81181e2b231271ec0f47645fbe3c1e28330ea8/certificates/erdos470-prime-extensions/general-index/primitive.md) · [Lifting theorem](https://github.com/Pascallisch/open-math-agents/blob/1b68f0bd2e657273fafc83e803748957322331cb/certificates/erdos470-research-program/excess-2310/smallest-prime.md)

If p divides w, use w=p^a h itself. Since w divides N, neither b=a nor v_p(N)≥b is possible. Hence

    v_p(N) < σ(h)/(p−1) < 2w / [p^a(p−1)] ≤ w/3.

Here h is a proper deficient divisor. If p does not divide w, use the abundant divisor pw of N. The same argument gives v_p(N)<σ(w)/(p−1)<w². In this case w has at most k−1 distinct primes, and 3M(k−1)²<M(k) for every k≥2. For instance M(k−1)²<(5k)^[2(4^(k−1)−1)] and the remaining positive exponent in M(k) is at least one. An odd prime power is deficient, which covers k=1.

Team Nonexistence first proved the qualitative rank bound by a compactness argument. In a hypothetical sequence with bounded rank and diverging smallest-prime exponents, pass to a subsequence along which each base is fixed or tends to infinity and each fixed-base exponent is constant or diverges. The smallest prime is bounded since (p/(p−1))^k must exceed two. Write F for the product of the constant prime powers and P for the fixed primes whose exponents diverge. The limiting abundancy is I(F)∏_{q in P} q/(q−1). It is at least two and cannot equal two, since the largest q in P divides the numerator but does not divide 2F∏(r−1). A fixed finite abundant divisor using sufficiently high powers from P then has a smallest-prime semiperfect lift dividing every sufficiently late member, a contradiction. The director supplied the primitive-divisor reduction; both researchers checked it, and Team Nonexistence supplied the factor of three. Team Existence's rational-index separation provided a second route to effective finiteness.
