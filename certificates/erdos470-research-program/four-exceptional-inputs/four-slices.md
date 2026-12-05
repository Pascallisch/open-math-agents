# Four exceptional excess-eleven inputs

For each of the four explicitly factored odd squares n in four-slices.py, no distinct fresh odd primes p < q and positive even exponents e, f satisfy σ(n p^e q^f) = 2n p^e q^f + 11. The exponents have no size bound. These four cases arose because two searches exited early at a composite candidate for p. This result concerns only the four displayed inputs.

**Bounds on the prime bases.** Write S = σ(n), D = 2n − S > 0 and T = floor(2n/D). At p = T − 2 direct calculation gives S(1+1/p+1/p²) > 2n. The inequality persists at smaller p, so n p^e is already abundant there. A further fresh q^f then gives excess strictly above 11, since its divisor sum contributes at least q^f times the prior positive excess plus σ(n p^e). Each T is odd and has the displayed proper factor. Thus p ≥ L = T + 2. The positive excess and strict limiting abundancy inequalities give Dpq < 2n(p+q−1). Since p<q, this gives p ≤ P = floor(4n/D). Solving for q yields q ≤ Q = floor(2n(L−1)/(DL−2n)), because the rational upper bound decreases in p.

**One exponent at most four.** Write M = n p^e, with e ≤ 4. The exact identity

    [2M − (2M−σ(M))q] q^f = σ(M) + 11(q−1)

has positive integer bracket. Hence X² = p^e q^f ≤ P⁴ [S(1+P+P²+P³+P⁴)+11(Q−1)]. If f ≤ 4, interchange P and Q in this bound. Since e and f are even, X is an integer and 2nX² = −11 modulo every prime dividing S. For each input the replay proves primality of four divisors of S with PARI isprime, computes both square roots at each, and enumerates all sixteen roots modulo their product. Even the least nonnegative root exceeds both bounds on X after squaring.

**Both exponents at least six.** Put K = 2n(p+q−1)−Dpq > 0. Multiplying the exact equation by (p−1)(q−1)/(p^e q^f) gives

    K = S(p/q^f + q/p^e − 1/(p^e q^f)) + 11(p−1)(q−1)/(p^e q^f).

Therefore K ≤ B = floor(S(P+Q)/L⁶ + 11(P−1)(Q−1)/L¹²). The replay checks B < DL−2n in each case. Put x = Dp−2n and y = 2n(p−1). Because K = y−xq and 0<K<x, the only possible integer q is floor((y−1)/x). The director's replay visits every odd integer p from L through P, including composites. It tests p<q≤Q, odd parity and K≤B. All four runs give zero pairs. PARI also proves the primality of the bases in n before the program calculates S. Run with Python 3 and PARI/GP on PATH using python -BI four-slices.py and compare standard output with four-slices.json.

**Credit and verification.** Team Existence produced the original traversals and the corrected runs. The director identified the shared early return and independently enumerated all first bases. The literature scout independently checked the continued-fraction alternative for the four inputs. Team Nonexistence audited the separate all-excess reduction under its named hypotheses. This package certifies only the four slices. It does not certify the aggregate traversal, and Dot's independent review is pending.
