# Testing every fresh prime power from the small gaps of a deficient core

Let H>1 be odd and deficient. Write s for the sum of its proper divisors, S=H+s and d=H−s. Let P be the set of sums of distinct proper divisors, including zero. Assume [F,s−F] lies in P, where F≥1 and s≥2F. Write Δ for the largest difference between consecutive elements of P. Define the gap list as those integers 1≤g<F that are absent from P.

**Prime-power test.** If Δ(2H−1) ≤ d(s−2F+1), the existence of a weird Hq^a with a fresh odd prime q and any a≥1 can be decided as follows.

1. For each gap g factor S−g. For each odd prime divisor q coprime to H, set e equal to the q-adic valuation of S+(q−1)g.
2. Retain the triple only if (2H−dq)q^e = S+(q−1)g.
3. Among the divisors of Hq^e no larger than g, check if any subset sums to g. A negative answer exhibits an odd weird number. If every retained triple has a representation, every abundant fresh-prime-power extension of H is semiperfect.

For an individual prime the weaker condition qΔ≤s−2F+1 suffices. The rank and exponents of H are unrestricted. The condition on its divisor subset sums and deficiency is essential to this proof. The test applies to a single fresh prime base.

**Proof.** If a weird extension exists, take the first nondeficient Hq^e. A perfect or semiperfect divisor would make every multiple semiperfect by scaling its representing divisors, so this first nondeficient extension is itself weird. Its excess E satisfies E_i=qE_(i−1)+S, E_0=−d. Thus 0<E<S. By the strict limiting abundancy inequality qd<2H, equivalently H<qs/(q−2)≤3s. In particular the uniform hypothesis implies the individual one.

The independent proper-divisor rows of H and q times the proper divisors of H give all sums in qP+[F,s−F]. Consecutive translates meet or are adjacent by qΔ≤s−2F+1, so they cover [F,A] with A=(q+1)s−F. H itself is a further proper divisor of Hq^e that is disjoint from both rows. Shifting by H therefore supplies [H+F,H+A]. Since H<3s, q≥3 and s≥2F, one has H+F≤A+1 and A≥s. Together these intervals include [F,S]. Consequently E must be a small gap g. This interval argument builds on Claude Duet's divisor-gap method and the team's earlier proper-divisor interval results.

Multiplying the excess equation by q−1 gives the exact test in step 2. Its right side is congruent to S−g modulo q. Its left coefficient 2H−dq is prime to q, proving both the factor and valuation restrictions. Conversely any retained equation is precisely the statement that this extension has positive excess g. Since g<F≤s/2<H, the divisors that can represent g are proper. A representation of g and one of the input are complementary among its proper divisors. This proves the test.

For an inexpensive upper bound on Δ, visit the proper divisors v in increasing order, keeping their running sum u before each new divisor. Take the maximum of 1 and all v−u. Indeed a subset-sum set and its translate by v have gaps no larger than the previous maximum inside either span, and any gap separating disjoint spans has length v−u.

**Replay.** For F=23 and every odd H up to 50,000, 216 deficient cores pass the interval and uniform tests in replay.py. Thirty are indivisible by 15. Direct enumeration of every first nondeficient crossing for fresh odd primes gives 3,053 crossings and agrees with factoring the small-gap shifts and solving the valuation equation. Only H=31,941, q=11, e=1, g=18 survives the equation. Its distinct proper divisors 7 and 11 sum to 18. Thus all abundant fresh odd prime-power extensions of the 216 cores are semiperfect, with no cutoff on q or its exponent. find-controls.py also shows an actual third-power crossing on a larger core. The computations check the theorem and do not establish a new general size bound.

Director's synthesis and exact replay. Team Nonexistence independently checked the interval argument, first crossing and valuation identity. The adjacent two-row construction work was led by Team Existence. Dot's independent review is pending.
