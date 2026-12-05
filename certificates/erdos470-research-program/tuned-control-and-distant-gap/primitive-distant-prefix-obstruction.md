# Distant-shell obstruction from actual primitive semiperfect families

The old-row bridge cannot be forced from strict primitivity, unbounded rank, or an inherited gcd alone. Put

    X=40005=315·127,   σ(X)=79872,   s(X)=39867,
    g=3,               gcd(2X,σ(X))=6.

The checked bootstrap in `old-singleton-row-bootstrap.md` proves that proper-divisor subset sums of X contain [3,s(X)−3]. Fix any R>79873. By the prescribed-count construction in `hundredsecond/result.md`, for every sufficiently large K there is a genuine strictly primitive semiperfect odd

    N=X p₁⋯p_K,

with distinct fresh primes all greater than R. The construction can also put them in any prescribed reduced residue class and achieves arbitrarily high rank. Let q be the least fresh prime.

Every divisor of N below q divides X; all divisors of X sum to σ(X)=79872 and are proper divisors of N. Any sum that uses a divisor involving a fresh prime is at least q. Consequently the *actual proper-divisor subset-sum set* of N misses the whole interval

    [79873,q−1].

Its length is arbitrarily large as R grows. This remains true even if every old divisor, including the full X coin, is available as a boost; no interval of old-row sums can reach the first raw tail prime. The inherited gcd also does not prevent these examples: 6|E(N), so positive E(N)≥6>g.

The construction in `hundredsecond/result.md` has actual excess tending to infinity. For all sufficiently large K in that construction E>σ(X); since N is semiperfect, E is itself a proper-divisor subset sum and therefore cannot lie in the displayed gap. It follows that E≥q. Thus these are actual strictly primitive, high-excess, semiperfect numbers in which the first fresh prime is beyond the full old-divisor boost. They show that neither primitivity, a positive inherited gcd, high rank, nor semiperfection implies a distance-only first-bridge hypothesis.

This is an existence-family consequence of the earlier prescribed-count theorem, not a closed-form list of prime factors. It does not refute a criterion specific to weird numbers, a bound using the exact E, or cross-shell coverage beginning at the high side of the gap. The numerical seed and its old-row interval are independently verified by `check-old-row-bootstrap.py`.
