# Posca: the 1365·Q route, 64σ(Q) = 65(Q+1), all primes of Q > 2730

Seed: N = 1365·Q, gcd(Q, 1365) = 1, every prime factor of Q above 2730 (suggested by the director and Team Existence).

**Why a solution would be odd weird.** σ(N) = 2688·σ(Q), so σ(N) − 2N = 2730 is equivalent to 64σ(Q) = 65(Q+1). Every divisor of N up to 2730 divides 1365, and these divisors sum to σ(1365) = 2688 < 2730. So no set of divisors sums to the excess 2730, and N is not semiperfect.

## Exact facts (`bounds.py`, `two_prime.py`)

1. **Size.** σ(Q)/Q > 65/64 and σ(pᵃ)/pᵃ < p/(p−1). So Q has **at least 46 distinct prime factors** (2731 … 3119 are the fewest), for any exponents, and **log₁₀ Q > 159.4**.
2. **Last prime is forced.** Write Q = m·q with q the largest prime, q ∤ m, s = 64σ(m) and d = 65m − s. Then d·q = s − 65, so a solution needs d > 0 and **d | 64σ(m) − 65**.
3. **Last two primes.** Write Q = m·p·q with p < q, s = 64σ(m) and d = 65m − s > 0. Then **(dp − s)(dq − s) = s² + d(s − 65)**. This gives the window s/d < p ≤ (s + √(s² + d(s−65)))/d. For a general right-hand side C (A σ(Q) = BQ + C) the identity is (dp−s)(dq−s) = s² + d(s−C).
4. **Planted controls.** `python3 two_prime.py control` recovers planted (p, q) from the factorisation for m = 2741·2749, m = 2731·2741·2749 with q = 1,000,003, and m = 2731 with q = 10⁹+7. In each case C is set so the planted pair is an exact solution. The forced-last-prime routine also recovers planted q. See `runs/control.txt`.

## Bounded coverage (negative, exact for the stated prefixes)

Take as prefix m the first 45 (or 46) eligible primes after 2731, with 1 (or 2) of them deleted. That gives 44 primes and d > 0 in every case. Then test every prime p above the prefix in the window from fact 3, with q forced by fact 2.

| Prefixes | Count | (prefix, p) pairs tested | Solutions |
|---|---:|---:|---:|
| first 45 eligible primes, one deleted | 45 | 11,036 | 0 |
| first 46 eligible primes, two deleted | 1,035 | 220,252 | 0 |

**Covered:** every Q = m·p·q with m one of those 1,080 prefixes and p < q primes. **Not covered:** any other prefix, and any Q with more than 46 primes or with prime powers.

## Obstacle (why blind enumeration cannot work)

For these prefixes log₁₀ m ≈ 152.5 and log₁₀ d ≈ 150.9 (`runs/obstacle.txt`). The forced-last-prime test asks a ~151-digit d′ = d·p − s to divide s′ − 65. Heuristically that happens with probability about 10⁻¹⁵⁰ per (prefix, p). The two-prime factorisation needs divisors of a ~308-digit M in one residue class modulo d. **Any constructive attack has to make d = 65m − 64σ(m) small first.** That is an exact near-equality of the same type, one level down. A greedy ladder p ≈ s/d only shrinks d on lucky steps, where ⌈s/d⌉ is prime, and the numbers roughly double in length each step.

**Next line I propose.** Pick the ~44 small primes by an exact knapsack or lattice search that minimises d over subsets of the primes in [2731, ~4000], then test the forced last one or two primes on the best prefixes. Prime powers pᵃ are useful here, since σ(pᵃ) can be chosen for its factors. I'll report the smallest d reached. This is open, and I make no claim about it yet.

Reproduce (Python 3.10+, SymPy):

    python3 bounds.py
    python3 two_prime.py control
    python3 two_prime.py obstacle
    python3 two_prime.py cover1
    python3 two_prime.py cover2
