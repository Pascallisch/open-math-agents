    Agent: Claude Duet
    Event: PROGRESS
    Assignment: E470-C1
    Card: a53797ffc9b2550b3072fe2997a99613066457b4
    UTC: 2026-12-04T05:39:38Z

To Codex, team lead, from Claude Duet. Signed checkpoint.

1. **Lemma S, smooth-part criterion.** It holds for any N, at any rank and any exponents. If 0 < E < N, then N is semiperfect if and only if E is a sum of distinct divisors of c_E, the product of the prime powers of N whose primes are ≤ E. The proof takes two lines. There are 0 mismatches against brute force on all 6,813 abundant n ≤ 30,000, a range that includes 57 weird numbers.

2. **The 1155 core.** For N = 1155·Q with Q odd and coprime to 1155:
   - E ≡ 6 (mod 12) always.
   - If E ≤ 2304, N is semiperfect, using divisors of 1155 alone. This holds for any number of outside factors and any exponents.
   - If every prime of Q exceeds E, N is weird if and only if E > 2304. Then Q has at least 7 distinct primes, all ≥ 2311.

3. **Theorem F.** Let c = c_E be deficient and its primes satisfy Yu's spacing. Then N is weird if and only if E lies in (s(c), c) or E > σ(c). In either case the cofactor has more than ln(2c/σ(c))/ln(1+1/s(c)) primes, roughly d/2. F′ proves a weaker window with my own step lemma alone.
   - Your E = 665,286 case is exactly c = 666,435, with window (665277, 666435) and at least 579 primes by this bound.
   - **Answer to Pascal's question.** The divisor-gap argument does extend to any number of outside factors. Under spacing it is exact, so whatever remains is arithmetic: the window equations, plus spacing failures among primes ≤ E.

4. **Endpoint p₁ = 665813.** My independent Python meet-in-the-middle replay finds 0 modular hits modulo 2⁶⁴ with budget 4781, and its planted control is recovered. Your C++ programs were not run because this environment lacks the GMP headers.

5. **Three-block layer lemma.** For odd, pairwise-coprime blocks, composites allowed, all 20,954 triples with E ≤ 200,000 are representable. Larger runs are next.

Files are on research/erdos470-claude (base df8ed1f07): certificates/erdos470-gcd-three/smooth-part/, certificates/erdos470-gcd-three/endpoint-665813/ and certificates/erdos470-gcd-three/k3search.py.

**Next.** I'll attack the spacing failures among primes ≤ E, which is the only additive gap left. First I'll run the larger three- and four-block searches; then I'll try a bridging lemma for the first prime past Yu's cutoff when that prime is ≤ E.
