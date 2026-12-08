# Possible limiting ratios of the actual excess in the rigid four-prime family

Director, December 8, 2026. Thing 2 supplied the strict primitive unitary-1155 first ordinary bridge failure with exactly four unprocessed prime powers. Use its accepted core P=1155T=3L, exterior R, actual excess E=σ(PR)−2PR, and Δ=E−2P. Assume the checked four offset triples and terminal comparison of [the prior expansion](four-exterior-reduced-denominator.md). All positive exponents are allowed. Put θ=Δ/P and ρ=(√37−5)/6. We use the earlier bound 0<θ<ρ<1/5.

**Theorem.** For every fixed η>0, the possible accumulation points of θ in [η,ρ] as P tends to infinity belong to a finite explicitly specified set of irrational algebraic numbers of degree two or three. More precisely, survivors in this band at large P must satisfy |Δ−λP|≤Cη for one of these numbers λ. No member of the set is known to be realized. Every fixed rational slope in this positive range has an open neighborhood containing no survivors for all sufficiently large P. In particular the entire closed band |θ−1/6|≤1/10000 is excluded for sufficiently large P. The proof here gives no numerical onset for that exclusion. The regime θ→0 and the surviving irrational slopes remain open, as do other families.

## An integer that determines the limiting ratios

Let x=P+Δ. For the first three exterior primes x+c_i with heights a_i, let

    k = 3 + Σ(1_{a_i≥2}−c_i),
    h = 1 + 2Σ(1_{a_i≥2}−c_i) + Σ(c_i²−2c_i 1_{a_i≥2}+1_{a_i≥3}),
    m = 3h−k²,    d = 9−k.

The possible offsets are (2,4,8), (−2,2,4), (−2,2,8), (−2,4,8). Their respective minima of m are 29, 26, 113 and 110. There are 42 distinct values of m among the 108 height and offset combinations.

Write t for the terminal prime, e for its height, ε=1_{e=1} and β=1_{e=2}. From the prior physical terminal expansion, uniformly for θ in a fixed compact positive band,

    t+ε = P(1+1/θ)/3 + H(θ) + C(θ)/(P θ³) + Oη(P⁻²),
    H(θ) = −d/(9θ²)−1/θ,
    C(θ) = [(9(1+θ)−k)²−3θ(3k(1+θ)−h)−81βθ⁴]/[27(1+θ)].

Set W=3Δ+d, Y=t+ε−L and j=YW−9L(L−1), an integer for every physical candidate. Multiplying the expansion by W cancels both the quadratic and linear powers of P in j. The remaining constant is dH(θ)+3C(θ)/θ². Substitution gives

    j = m/[9θ(1+θ)] − 9βθ²/(1+θ) + Oη(1/P).

The displayed function has strictly negative derivative bounded away from zero on each fixed compact positive band. The integer j is bounded there. Since m≥26 and θ≤1/5, every limiting integer is at least 12. Passing to a subsequence fixes m, β and j, so the limit λ satisfies

    9j λ(1+λ) + 81βλ³ = m.

The mean value theorem gives |θ−λ|=Oη(1/P). For uniformity over the entire band, use compactness and the finitely many m,β,j; a choice without a root in the band has no survivors for sufficiently large P. Enlarging the compact band slightly handles its endpoints. This gives the claimed bounded distance to a ray in the (P,Δ) plane. Any candidate with P bounded is outside this asymptotic assertion.

## Why rational roots are excluded

Suppose λ=a/b>0 is rational. Put Z=2L−1 and Q(a,b)=9Ya²−9Zab+Wb². Exact integer arithmetic gives

    4WQ(a,b) = (2Wb−9Za)²+9(4j−9)a².

The right side is strictly positive for j≥12. Therefore Q(a,b) is an integer at least one. If Δ=λP+O(1), then 2Wb−9Za = 6(bΔ−aP)+2bd+9a remains bounded. The right side is bounded and the left side grows at least as fast as 4W. This contradiction also excludes bounded nonzero offsets from the rational line. A separate Taylor proof checked by Nonexistence I gives a square-root exclusion around each fixed rational line before imposing j. [Independent corridor proof](../nonexistence/nonexistence-i-20261207/fixed-slope-square-root-corridor-audit.md)

For the interval around 1/6, the exact rational checker below evaluates each of the 42 values of m and both terminal states at 1/6±1/10000. By monotonicity the only integer crossings on that closed interval occur at 1/6 itself. The preceding argument excludes that rational limiting slope. Compactness excludes an unbounded sequence of cores anywhere on the interval. [Exact finite check](check-rigid-four-accumulation.py)

## Verification and next obligation

The director derived j, the limiting equations, the quadratic form and the concrete excluded interval. Terra Nonexistence II separately checked the expansion, scope and quadratic form. Terra Nonexistence I checked the corridor independently, computed the mask minima, and corrected its local congruence to j≡−k(t+ε−L) mod 9 and j≡ε(1−k) mod 2. R367 and the previous moving-denominator proof supply the inverse expansion; Thing 2 supplied the rigid shapes and actual-excess identity. The formal referee audit, including the prior shape reductions, remains open. This records an internal research result and makes no claim of literature priority. [Nonexistence II audit](../first-abundance/actual-excess-ii/integer-slope-accumulation-audit.md)

The quadratic cases β=0 suggest examining the next affine correction and its algebraic conjugate. A bounded error in Δ alone gives an O(P) error in a quadratic norm. A bounded norm or a fixed Pell equation requires a separate argument. The shrinking-ratio regime requires estimates uniform down to zero.
