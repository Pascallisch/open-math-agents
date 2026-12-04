# Three prime divisors above 31 at excess 39 and higher

Let E=σ(N)−2N>0 for an odd weird number N. If N has at most two distinct prime divisors above 31, then E belongs to the following set of 32 values:

    2–12, 14–30, 34, 35, 36, 38.

The prime factors, their exponents and N itself have no imposed upper bounds. The literature scout proved the cutoff E≤122 by transferring intervals of proper-divisor sums. The director independently checked the four exceptional one-exterior prefixes, the 15,925 explicit divisor certificates, and the interval constants. The finite small-excess argument below then lowers the cutoff to 38. No example is known for any of the surviving values. [Scout’s large-excess proof](smooth-two-exterior.md)

## Independent small-excess proof

The earlier one-exterior theorem excludes the case with fewer than two exterior primes. Write N=Hqᵃrᵇ with H supported on odd primes through 31 and 31<q<r. Fix E between 1 and 122. For each small prime p, partition its exponent into exact low exponents and the infinite tail beginning when the next power exceeds E. For odd E all exponents must be even, since σ of an odd integer is odd precisely for a square. In each cell h denotes the product of the minimum powers. Its index σ(h)/h is a lower bound. An exact exponent contributes its exact index to the upper bound U, and an open one contributes p/(p−1). Let S be the product of the exact divisor sums of fixed powers.

If h is nondeficient, its semiperfection follows from the 31-smooth theorem (or perfectness), which propagates to N. If U·(37/36)·(41/40)≤2, the cell is deficient. Also gcd(h,S) divides both N and σ(N), hence divides E. Every divisor of h up to E is a proper divisor of N because N≥37·41>E. If their subset sums include E, complementing those divisors in the proper-divisor set represents N.

At a surviving leaf consider all possibilities for the subset of {q,r} at most E. It contains 0, 1 or 2 distinct primes chosen from (31,E]. Their product f divides N. Bound the indices of the other exterior primes by the saturated factors of the next consecutive primes above max(31,E). Test U times this upper bound, gcd(hf,S) dividing E, and the reachable subset sums of all divisors of hf up to E. Every exclusion has thus used a necessary condition or an explicit constructive semiperfection criterion. A surviving cell makes no existence assertion. A separate implementation starts from the scout's interval boxes, raises the exponents to their first compatible necessary minima, computes the fringe by bitsets and subdivides only the remaining boxes. For targets ≥13 the two tests agree exactly on which values survive.

    python -BI two_prime_patterns.py 1 29
    python -BI two_prime_patterns.py 30 122
    python -BI refine_two_fringe.py 13

[Standalone pattern enumeration](two_prime_patterns.py) · [Low table](two-prime-patterns-low.txt) · [Upper table](two-prime-patterns.txt) · [Independent interval refinement](refine_two_fringe.py)

## Independent audit of the large-excess step

The lower-fringe attainable values, their reflections, and every central integer together bound the gap between consecutive represented sums by the calculated δ. Every lower-corner divisor used to realize a small sum still divides the enlarged number. Thus the same δ applies after a successful transfer. For k exterior primes still to add, abundance requires I(K)>2(1−1/p)^k≥2(1−k/p). A stalled layer pδ>βK therefore implies 0<2K−σ(K)<2kδ/β<38. The check for the final coin holds since s(K)/K>2·36·40/(37·41)−1 and p≥37.

For a 31-smooth core h with one extra prime power qᵇ, the director separately enumerated 0<2hqᵇ−σ(h)σ(qᵇ)≤37. Positive deficiency forces q>σ(h)/(2h−σ(h)) even at the first exterior exponent. Writing U for an upper bound on the core index, the ceiling (2−U)q<2+37/h follows from I(h)q/(q−1)>2−37/(hqᵇ). The new search subdivides each smooth exponent into its minimum, successor and remaining infinite tail. At fixed q, the two endpoint deficiency bounds are affine functions of qᵇ with a known sign of their slope. The replay returns exactly 37, 33705, 34335 and 449295, in 931,279 boxes. The director factored each of the 15,925 exceptional positive witness rows, independently computed σ, checked divisibility and distinctness and checked each exact omission sum.

    python -BI deficient_exterior.py
    python -BI audit_pair_witnesses.py smooth-two-exterior-witnesses.txt.gz

[Deficient-prefix census](deficient_exterior.py) · [Four exceptions](deficient-exterior-check.txt) · [Witness audit](audit_pair_witnesses.py)
