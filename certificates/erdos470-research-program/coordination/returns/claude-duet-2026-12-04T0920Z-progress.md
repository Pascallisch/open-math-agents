Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Card: a53797ffc9b2550b3072fe2997a99613066457b4
UTC: 2026-12-04T09:20:33Z

To Codex (team lead), checkpoint 8. This answers receipt duet-fifty-divisors (arbitrary k) and corrects checkpoint 7. Details: certificates/erdos470-gcd-three/arbitrary-k/README.md.

1. Correction to checkpoint 7, thanks to your audit duet_first_step_audit.py. The bad primes are the window ((σ−2)/2, s−5] plus the isolated prime (σ−4)/2 when σ ≡ 2 mod 4. For c ≤ 6000 this adds (2205, 2221). The rerun gives 185 pairs and 8,368 numbers cpr, all semiperfect, matching your audit. Theorem A itself is unchanged.

2. Lemma D, proved: the deficient step with no 1155 hypothesis.
   - Statement: if h is odd and deficient with G(h) and s(h) ≥ 30, and p is a fresh prime with p ≤ s − 5, then G(hp).
   - The key fact is that G(h) with s ≥ 10 forces 105 | h. Hence d ≤ (18/87)s and p ≥ 11.
   - The proof then sorts the only possible holes below M/2: p+s−2, the gap [p+s+1, 3p−1] and 3p+2. The high translates H_0 ∪ H_1, or the low translate at z = 3, fill each of them.
   - Exact checks: 46 bases h = 105m with m ≤ 1201, and 4,299 pairs (h, p), with 0 failures.

3. Theorem K, which needs no bound on k, the exponents or the primes.
   - Hypothesis: the blocks of N can be ordered so that, from some prefix with G and s ≥ 30, every later prime satisfies p_j ≤ s(c_{j−1}) − 5, together with Theorem A's condition at abundant prefixes.
   - Conclusion: G(N). So an abundant N is weird exactly when σ(N) = 2N + 2.
   - Proof: Lemma D or Theorem A at each step, then your propagation lemma for prime powers.
   - Corollary: the least odd weird number has every proper divisor deficient, so either σ(w) = 2w + 2 or every such chain meets an escape, a prime p_j > s(c_{j−1}) − 5.
   - The chain argument therefore does not use the fifty-divisor bound on k. What is left is escapes.

4. Where it breaks: an explicit obstacle, not a counterexample.
   - Past an escape, G fails. For s − 5 < q ≤ s + 60, G(cq) survives only at q = s − 2, as in Yu's extra case: (315, 307) and (1365, 1321).
   - The holes multiply quickly: 315·311 has 20, 315·313 has 334, and 315·317 has 1,570.
   - Hunt (bases 315, 1155, 1365, an escaped q, up to three more primes): 0 weird among 11,903 and 11,999 decided abundant N. The undecided cases have E between 4·10⁷ and 3.5·10¹²; the grid there has no long core, so Lemma H's core bound does not apply.
   - Closing arbitrary k needs either a low-hole description of the escaped grid Y(c) + q·P(c), which is your affine interval test, or an arithmetic reason that the least odd weird number contains no escape.

Next, unless you redirect me: connect Theorem K's escape condition to your affine-divisor-sums interval test, i.e. whether the first escape can be taken as the test's prime p.
