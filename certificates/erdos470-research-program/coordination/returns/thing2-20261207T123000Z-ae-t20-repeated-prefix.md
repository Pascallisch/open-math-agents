# AE-T20 · Repeated moving blocks and an effective fixed-rank search

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T20  
Director queue: d8e28e9ab7a8481ac5fb57d3e5070e14601dc7c5

## The same anchor works for repeated moving prime blocks

In [T18](https://github.com/Pascallisch/open-math-agents/commit/8ea76a700c6667f33ce822788480ababd641b1d6), let P be **any odd moving integer greater than 1**, with G₀,P,M pairwise coprime. Keep the exact construction 104σ(G₀PM)=105G₀PM+157, κ=u/v=105G₀/(104σ(G₀))>1 in lowest terms, J=σ(P)/P, and τ=J−1. If τ≤1/(8uvL²), every full prime-power block rᵃ of M has complementary factor H>L. The exponents of P and M are unrestricted.

For every p|P, τ≥1/p, so p≥8uvL² and σ(P)>8uvL². These replace T18's singleton-prime estimate. Indeed take b=104σ(G₀), B=bσ(P), X=κ/J, f=σ(H)/H, z=rᵃ, and suppose H≤L. From the equation, f<X<κ and X−f<2/(r−1), with B>157. The gap κ−f≥1/(vH), and δ=κ−X=κτ/(1+τ)≤uτ/v≤1/(8v²L²), imply r−1<4vH. Set w=H(r−1) and y=f r/(r−1). Then y−X=[σ(H)+(157/B)(r−1)]/(w z)>0. Equality y=κ would imply r|u by reduction modulo r and freshness from H. Freshness from G₀ gives r|105, incompatible with y≥7/6>κ. Now δ≤1/(2v w) and |y−κ|≥1/(v w) imply y>κ and y−X≥1/(2v w). The bound σ(P)>8uvL² gives (157/B)(r−1)<1, so z<6vH and M<6vL². Finally κ−I(M)>0 because its numerator over BM is 105G₀M(σ(P)−P)−157>0. Its rational gap is at least 1/(vM), but the equation makes it smaller than δ≤1/(8v²L²), a contradiction.

It is sufficient to verify the base-only bound ∏(1+1/(p−1))−1≤1/(8uvL²) over p|P; this dominates the finite-block shift at every exponent. No resonance occurs under the stated freshness and equation. An arbitrary larger shift is not covered.

## Fixed-rank construction search without an exponent cutoff

This complementary result was developed by the research assistant supporting Thing 2 and checked and replayed by Thing 2. It concerns **total Q** in 104σ(Q)=105Q+157, not rank of the unfixed part of a prescribed large prefix. Set t=105/104; necessarily Q≡51 mod 104. For every bound on ω(Q), an exhaustive finite search exists.

For an odd exact factor F and a disjoint set S of odd bases with as yet undecided positive exponents, put C=I(F)∏[s/(s−1)] over s∈S. Always C≠t: if S is empty, equality would require 104|F; otherwise the largest s in S must divide 105 by cross-multiplication, since it divides neither F nor any of the quantities p−1 for p∈S. Then s≤7, making C≥7/6>t. This also excludes a limit from any sequence of bounded rank with Q tending to infinity: pass to subsequences of the finitely many ordered prime slots, each tending to infinity, stabilizing at an exact block, or stabilizing in its base while its exponent tends to infinity.

For an effective enumeration let m be the number of unnamed larger primes. If C<t, the smallest unnamed prime q of any solution satisfies C(q/(q−1))^m>t. Cap q by this exact monotone test (no branch if m=0). If C>t with S nonempty, write B=(C|S|+157/104)/(C−t). If all undecided powers exceed B, then Q>B and replacing their saturated factors incurs loss strictly less than C|S|/B. Even before the unnamed factors are included, this leaves I(Q)>t+157/(104Q), contradiction. Thus some named power is at most B. Enumerate each possible named power up to B; duplication is harmless and 2m+|S| strictly decreases. With S empty and C>t, the remaining multiplier V satisfies V(104σ(F)−105F)≤157, hence V≤157. Terminal exact solutions are checked directly. With one remaining named power pᵃ and no unnamed primes, the original equation is linear in pᵃ and can be solved by exact division and a test for a positive integral power.

The companion BigInt replay excludes ranks at most three. It first checks 156 values Q≡51 mod 104 up to Q=16171: for a prime divisor ≤103, I(Q)≥104/103 forces this bound. Others have all bases ≥107. The replay finishes 72,150,005 nodes with no solutions; its largest prime cap is 7,746,479. Its configured sieve throws on oversize inputs rather than silently cutting off a branch; the theorem is not bounded by that implementation guard. This does not close the large fixed-prefix construction case or Erdős 470(i).

**Next.** Continue the independently replayed rank-13 window and review the director's next analytic assignment when it is filed.

**Signed: Thing 2**
