# All repeated heights with one singleton at a fixed optional-631 prefix

Internal independently reproducible calculation, 8 December 2026. For H=317⁴·631·967·997·1051·1237·100003 there are no solutions of 104σ(Q)=105Q+157 of the form Q=Hpᵃr with a≥1 and distinct fresh supported primes p,r. This extends the earlier square-only [decision](unitary1155-mixed-ordered-test.md). It does not cover two repeated exterior primes or a different prefix. No integer factorization of the previously identified 124-digit cofactor is needed.

Write A=104σ(H), B=105H, d=B−A, C=157; see [the preceding note](unitary1155-mixed-prefix-control.md) for the actual integers. The director observed that if m=min(p,r), then

    B/A < I(pᵃ)(1+1/r) < (m+1)/(m−1),

so m<1+2A/d<1959. Also every exterior prime is >A/d, because the full index exceeds its singleton contribution; 978<A/d<979. The only integer at or above 979 and at or below B/d=1+A/d is 979, which is composite, so every exterior prime is at least 983 and E=d(p−1)−A>0. In a general prefix E=0 must be handled separately; it cannot arise here. Since σ(H)≡1 mod 3 and the target has σ(Q)≡2 mod 3, a singleton r must be 1 mod 3, σ(pᵃ)≡1 mod 3, and gcd(r+1,105·157)=1.

If p<r, p≤1958. For fixed p define sₐ=σ(pᵃ), Fₐ=Bpᵃ−Asₐ and Rₐ=(Asₐ−C)/Fₐ. At actual solutions Fₐ>0 and r=Rₐ. In the normalized quotient the numerator A(sₐ/pᵃ)−C/pᵃ increases with a and the positive denominator B−A(sₐ/pᵃ) decreases, so Rₐ increases while defined. For the present p, E>0 gives Fₐ>0 at every a≥1, and

    Rₐ < R∞=Ap/E,
    R∞−Rₐ = [AB+EC]/(E Fₐ)>0.

The replay checks a=1,2,3 exactly for all eligible small p: 129 height tests survive the necessary mod-3 test, and none has integral r. For a≥4 it checks the inclusive/exclusive integer interval R₄≤r<R∞; every such interval is empty. This eliminates the infinite height tail at once, without a height cutoff assumption.

If r<p, the singleton r lies in [979,1958]. There are 38 eligible r after the necessary primality, support, congruence and output-coprimality filters. Since sₐ/pᵃ<p/(p−1), the exact equation implies

    p < Br/(dr−A) ≤ 79459,       p | A(r+1)−157.

All 19,336 ordered prime pairs in these finite bounds are tested. Only (p,r)=(15859,1033), (1997,1213), (2017,1753) satisfy the divisibility condition. Each remaining height is decided by exact integer division and repeated division by p using the signed identity

    [Br(p−1)−Ap(r+1)] pᵃ = −A(r+1)−157(p−1).

None is a positive power of its p. The coefficient is strictly negative by the preceding bound, and so is the right side; the zero-coefficient branch is impossible. Equality p=r is excluded by freshness and distinctness.

The [standard-library replay](unitary1155-all-heights.py) tests both branches, using a deterministic prime sieve, integer quotients and exact powers. It also checks two planted supported controls at (p,a,r)=(1013,4,1033) and (1019,5,1009), exercising both orderings and high exponents. Their literal shifts are positive but not 157; they validate the formulae, not the target. This is a singleton-terminal result independent of the director's separate both-terminal-heights traversal.
