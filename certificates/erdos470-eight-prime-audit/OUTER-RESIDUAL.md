# Nine possible excess formulas for the exceptional five-prime tail

In the family n = Mxyztw, where M = 815634435 and M−11 < x < y < z < t < w are distinct primes, weirdness forces **E < 3x**. Here E = σ(n)−2n. Each surviving possibility has one of the following forms.

| Excess | Additional condition |
| --- | --- |
| M+x−4 | y−x = 4 |
| M+x−2 | y−x = 2 or 6 |
| M+x+2 | y−x = 4, 6 or 10 |
| M+x+y+k | k = −5, −3 or −1 |

A subsequent complete search excluded the first three rows of the table, which contain the six close-pair cases. Only E=M+x+y+k remains. [Complete exclusion](type-a/README.md) · [Size interval and replays](PRIME-SUM-SIZE.md)

The underlying hypotheses include the previous lower bound E ≥ 1,631,269,518 and E ≡ 6 or 30 modulo 36. The preceding interval certificate gives E < 10y+3x, x ≤ 1,359,390,724, y ≤ 1,631,268,841 and 234 possible affine formulas for E. [Lower bound](eleven-1155-fixed-seed.md) · [Interval certificate](OUTER-BRIDGE.md)

## Exact exhaustion of the two-prime shifts

Let S = σ(M) = 2M−6. The subset sums of all divisors of M fill [0,S] except for the nine holes H = {2, M−8, M−5, M−4, M−3, M−2, M−1, M+2, S−2}. Every digit 0,1,3,4,…,25 is a sum of proper divisors of M. Thus if b,c are such digits, the representation of bx+cy uses divisors disjoint from each other and from those of M. Whenever E−bx−cy belongs to [0,S] outside H, the complement of this representation of E gives a proper-divisor representation of n.

The verifier starts separately with each of the 234 affine candidates E = ax+by+h. It intersects the rectangle of allowable x,y with the prime ordering and the excess bounds. For every digit pair (u,v) of sum at most 25, put F = (a−u)x+(b−v)y+h. An unrepresented integer excess requires F ≤ −1, F ≥ S+1 or F equal to one of the nine holes. These eleven possibilities are half-planes or straight lines. The verifier intersects each survivor with them, preserving segments and singletons, and computes all vertices with exact rational arithmetic.

For each surviving polygon, the verifier bounds the integer values of nine linear forms by taking minima and maxima at the vertices. It discards a polygon only if its projections preclude every joint choice of x,y modulo 36 with x,y coprime to 6 and E ≡ 6 or 30. This can retain infeasible regions, which is harmless for a set of necessary conditions. Fifteen rational regions remain. Some describe the same relation using x in one initial formula and y in another. At every vertex of every region E−3x ≤ −1. The affine values y−x and E−M−x are constant on the six close-pair cases shown above. The other three regions have E−M−x−y equal to −5, −3 or −1.

## A wide third prime

If z−x ≥ M−10, then x ≤ 991,200,103. At x = 991,200,104 the abundancy obtained by using x twice and x+M−10 three times is already at most 2, and this bound decreases with x. This immediately gives E ≤ 2,973,600,308.

In this wide range, a close-pair case requires **z > E**. Otherwise the positive odd difference E−z ≤ 12 is a subset sum of divisors of M. In the remaining cases one must have

    z = x+y+d,    d ∈ {−7,−5,−3,−1,1,3,5,7}.

Indeed, after the first two primes abundance requires z < 6Mxy/D(Mxy), where D(v) = 2v−σ(v). The right side decreases with both primes. At the two lowest primes it gives z ≤ 3M−81. If E = M+x+y+k for k ∈ {−5,−3,−1}, then 3 ≤ E−z ≤ y+9 ≤ S−3. This odd difference must be one of M−8, M−4, M−2 or M+2. Subtraction gives the eight possible d above.

## Reproduce

The primary certificate uses only the Python standard library. The optional independent replay encodes the same divisor representability conditions directly over integer x,y,E in libz3. It tests E ≥ 3x and the complement of the nine formulas below 3x. Both queries return unsatisfiable.

    python3 -IB outer_residual.py
    python3 -IB replay_outer_residual.py

Codex prepared these checks for Pascal Wallisch, building on the collaborators' fixed-core prime and interval restrictions.


## Sharper bounds for the first prime and the excess

The first and third added primes satisfy z−x≥815,634,426. Put D=815,634,426. As the five added primes are distinct and odd, their increasing lower bounds are x, x+2, x+D, x+D+2 and x+D+4. To achieve abundance, the product of (p+1)/p at these lower bounds, multiplied by σ(M)/M, must exceed two. The product decreases with x. Exact multiplication gives a value above two at 991,200,102 and below two at 991,200,103. The largest prime below that threshold is 991,200,083. Combining this result with E<3x and E≡6 or 30 modulo 36 gives **1,631,269,518 ≤ E ≤ 2,973,600,246**. [Prime-spacing theorem](eleven-outer-gap.md) · [Integer and primality checks](outer_prime_bound.py)

    python3 -BI outer_prime_bound.py

A separate verifier over exact integer sets reproduced both E<3x and the nine remaining formulas. [Independent replay with libisl](outer-residual-audit/README.md)
