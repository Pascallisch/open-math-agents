# Audit: large odd outputs force a large even exponent

The claimed theorem holds. Let k≥1 and d≥1, let M be the least even integer ≥(12d+1)k, and B=M^(2d). If an odd integer N has exactly k odd prime divisors of σ(N), all ≥B, and every even prime exponent of N is ≤2d, then σ(N)<2N. No input-rank or odd-exponent bound is needed.

For each non-Mersenne input p with odd exponent, p+1=2^a v, where a≥1 and v is a nontrivial monomial in the k odd outputs. Hence

  Σ log I(p^e) ≤ [B/(B−1)]·[(1−1/B)^(−k)−1]
                  ≤ 169/168².

The first estimate overcounts every pair (a,v) and uses log I≤1/(p−1); the last uses B≥169k². For an even exponent e=2j≤2d, each output monomial of total degree t≥1 can occur for at most one p, since σ(p^e) is strictly increasing in p. Since (p+1)^e>σ(p^e)≥M^(2dt), p+1>M^t; both are even, so p−1≥M^t. Thus its total log-index contribution is at most (1−1/M)^(−k)−1≤k/(M−k)≤1/(12d), and all d possible even exponents together cost at most 1/12.

Mersenne inputs, allowing arbitrary exponents, are bounded by saturation at 3,7,31,127 and an odd-length tail from 11. The tail log is at most 4/[3(2^11−2)]. Combining yields

  σ(N)/N < (3/2)(7/6)(31/30)(127/126) exp(z),
  z=1/12+169/168²+4/[3(2^11−2)].

Using exp(z)≤1+z+z²/[2(1−z/3)] gives an exact rational upper bound below 1.994283<2. This is conditional on every odd output being ≥B; it gives a necessary large even exponent, not an unconditional upper bound on the number or size of outputs.
