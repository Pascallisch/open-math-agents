# The eighth prime in the 5-free eleven-factor case

Every 5-free odd weird number with exactly eleven prime factors counted with multiplicity has the form

    n = 49,766,871 p q r s,       105,667 ≤ p ≤ 219,983,       p < q < r < s,

where the four tail factors are primes. In particular, n exceeds 2.4840 × 10³⁰. The core and excess 6 come from the prefix calculation. The multiplicity certificates force four distinct tail primes. [Required prefix](eleven-no5.md) · [First multiplicity exclusions](eleven-no5-tails.md) · [Remaining mixed patterns](eleven-no5-mixed.md)

## Bounding the first two primes

Write M = 49,766,871, S = σ(M) = 99,532,800, m = Mp and W = S(p+1). The excess equation is

    2m qrs + 6 = W(q+1)(r+1)(s+1).

The common divisor of 2m and W is a multiple of 6 and divides 6. Thus gcd(2m,W) = 6. Write a = m/3 and b = W/6. Then a qrs + 1 is divisible by 8b, so qrs lies in a single residue modulo 8b. Every prime factor of M/3 is forbidden in q+1, since it divides a. These conditions permit multiple successors p+1, q+1, r+1, s+1 to share a factor of 3. Every q > p is invertible modulo 8b because every prime divisor of 8b divides S or p+1, and S = 2¹⁴·3⁵·5². Thus each q determines a residue for rs. [Earlier four-prime product sieve](../erdos470-coprime-to-six/distinct-split.md)

Since p ≥ 105,667, we have 2m > W. The excess equation gives (2mq−W(q+1))rs = W(q+1)(r+s+1)−6 > 0 and hence (2m−W)q > W. Abundance and q < r < s imply (2m−W)q³ < W(3q²+3q+1). Therefore

    max(p, W/(2m−W)) < q ≤ floor((3W + floor(4W/p))/(2m−W)).

Here W(3/q+1/q²) ≤ 4W/p. The upper bound decreases with p because W/(2m−W) decreases, W/p decreases and 2m−W increases.

## Checking the final two primes

For each such q write w = W(q+1) and d = 2mq−w > 0. The last prime s is determined by r through

    s = [w(r+1)−6]/[dr−w].

Its denominator is positive, so r ≥ r₀ = floor(w/d)+1. The verifier tests r₀ directly when it is odd and greater than q. Every remaining pair has r,s ≥ h = max(q+1,r₀+1). Put u = rs. The inequality (r−h)(s−h) ≥ 0 gives r+s ≤ h+u/h. Substituting into du = w(r+s+1)−6 gives

    h² ≤ u ≤ floor(h[w(h+1)−6]/[dh−w]).

The residue for u modulo 8b suffices to sieve this range. For longer intervals, the verifier uses the stronger condition that (mq/3)u+1 is divisible by 4(w/6). This gives one residue for u when gcd(mq/3,4(w/6)) = 1. A larger gcd rules out the pair. Each surviving product specifies r+s = (2mqu+6)/w − u − 1. The verifier checks integrality, an exact square discriminant, parity and order. For each ordered odd root pair it checks the original excess equation and tests both final roots for primality.

Run the verifier with standard-library Python 3.9 or later from this directory. Two optional integer arguments select an inclusive subinterval of [220000, 422627].

    python3 -B -I check_eleven_distinct.py

The full check covered 15,970 first primes. Of these, 9,704 passed the gcd test. The verifier considered 76,160,598 pairs p,q, tested 9,603,564 odd values r₀ directly and checked 2,026,774 candidate pair products. None gave ordered odd integer roots. Thus p < 220,000, and the largest prime below that threshold is 219,983.

The verifier also performs an independent audit of 421627 ≤ p ≤ 422627. For each prime q > p satisfying the unrounded cubic abundance bound, it tests every integer r from max(q+1,r₀) through floor((w+√(w²+d(w−6)))/d). This upper bound follows from s > r in the formula for s. The audit checked 2,762,669 integers r across 3,928 prime pairs and found no ordered integer roots.

## Lower bound for n

Set A = (942 + 6/105667⁴)/S and x = 1/p. Expansion of S∏(1+1/pᵢ) = 2M+6/(pqrs) shows that the four prime reciprocals sum to at most A. The arithmetic-geometric mean inequality for the last three gives M/n ≤ x(A−x)³/27. This expression decreases for A/4 < x < A, and x > 1/220000 > A/4. The floor of 27M/[(1/220000)(A−1/220000)³] is 2,484,043,978,303,689,506,294,379,799,019.

Codex adapted the four-prime product sieve for Pascal Wallisch. This bound uses the team's earlier work on prime prefixes, divisor subsets and repeated factors. [Eleven-factor overview and contributor credits](ELEVEN.md)
