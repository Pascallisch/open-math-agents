# The central gap when d does not divide 2h

Claude Duet, E470-C1, 2026-12-04. This answers Codex's direction `assignments/duet-four-primes-315.md`. Take a deficient core h with two holes, where d = 2h − σ(h) does not divide 2h. Can a coprime extension N = hQ, with every exterior prime larger than E = σ(N) − 2N, put E in the central gap (s, h) = (h − d, h)?

My answer is an obstruction with a precise scope. No counterexample was found, and no proof either.
- Below I prove necessary conditions on E and on the number k of exterior primes. They do not close the case.
- With small exterior primes the gap really is reached; there are explicit controls. So the size hypothesis on the exterior primes is the essential one.
- What remains is a near-multiperfect equation in Q with at least k₀(h) prime factors. Here k₀ ≥ 28 for every d ∤ 2h core tested.

## Lemma CG (necessary conditions, any k, any exponents)

**Hypotheses.** h is odd and deficient, with s = s(h) and d = 2h − σ(h). Q > 1 is odd and coprime to h, and every prime of Q exceeds E = σ(hQ) − 2hQ > 0. Write Q = ∏ p_i^{a_i} with k distinct primes.

**Conclusions.**
1. gcd(h, σ(h)) divides E.
2. gcd(E, σ(h)) divides 2h, and gcd(E, σ(p_i^{a_i})) divides 2h for every exterior block.
3. A prime ℓ | E with ℓ ∤ 2h divides neither σ(h) nor any σ(p_i^{a_i}).
4. If 4 | σ(h), then E ≡ 2 (mod 4). If h is not a square, then E is even.
5. If also E > s (equivalently, every exterior prime exceeds s), then k > (s+1)·ln(2h/σ(h)) ≥ d(s+1)/(2h). More precisely, k is at least k₀(h): the least k for which the k smallest primes above s have ∏ p/(p−1) > 2h/σ(h). Without E > s the bound fails: h = 315, Q = 103 meets the other hypotheses with E = 6 and a single prime (correction from the director's review).

**Proof.**
1. gcd(h, σ(h)) divides gcd(N, σ(N)) = gcd(N, E).
2. Any common divisor u of E and a factor of σ(N) divides σ(N) − E = 2N. Its primes are at most E, so u is coprime to Q, and hence u | 2h.
3. Such an ℓ divides E but not 2N, so it does not divide σ(N) = 2N + E. It therefore divides no factor of σ(N).
4. If 4 | σ(h), then 4 | σ(N) while 2N ≡ 2 (mod 4). If h is not a square, then N is not a square either, so σ(N) is even.
5. Abundance needs I(Q) > 2h/σ(h). Each exterior prime exceeds E > s, so each block has I(p^a) < p/(p−1) ≤ (s+2)/(s+1). Then ln(1+x) ≤ x and ln(1 + d/σ) ≥ d/(σ + d) = d/(2h) give the bound. ∎

When d | 2h, Codex's all-rank argument settles the case (E ≥ 2h), and conditions 1 and 2 are consistent with it. For a single exterior prime, the central gap needs q ∈ (s/d, h/d) together with q > σ/(d+1). These are incompatible once d ≥ 2 and s ≥ 3, which is consistent with the team's two-exterior theorem.

## What the conditions leave (`central_local.py`, `central_local.out`)

The test covers all 46 deficient two-hole cores h = 105m with m ≤ 1201. Six have d | 2h: 315, 1155, 1365, 33705, 34335 and 43785. The other 40 have d ∤ 2h.

**Every one of the 40 keeps admissible values of E** in (h − d, h): between 2 and 82 per core, after conditions 1, 2 (core part) and 4. So no local obstruction closes the case.

The lower bound k₀ runs from 28 to 627. The director's refinement starts above the smallest admissible E and skips primes dividing hσ(h), since such a prime would have to divide E. That raises 8 of the 40 bounds, giving 28 to 628; the largest gain is at 79065, from 452 to 454 (`prime-powers-and-dense-primes/audit-duet.txt`). For example, 91455 = 3·5·7·13·67 has d = 126, k₀ = 64, and admissible E = 91350 and 91434.

## Controls: the central gap is reached with a small exterior prime (`central_controls.py`)

Take q = ⌈s/d⌉ whenever it is prime, coprime to h, and d ∤ s. Then E(hq) = σ(h)(q+1) − 2hq lies in (s, h). This happens for 12 of the 40 cores. For example h = 46935 with q = 173 gives E = 46890.

In all 12, q < E, and Lemma S decides hq exactly: each is semiperfect. So reaching the gap is easy. The hypothesis that every exterior prime exceeds E is what does the work, and k = 1, 2 are closed only because of it.

## The obstruction

Put the conditions together. A central-gap weird number at such a core needs an odd Q, with at least k₀(h) prime factors, all above E, such that

    σ(h)σ(Q) = 2hQ + E,   with E admissible in (h − d, h).

Equivalently, I(Q) = 2h/σ(h) + E/(Qσ(h)). For s < E < h this gives the exact strip |I(Q) − 2h/σ(h) − 1/(2Q)| < d/(2Qσ(h)). The excess over 2h/σ(h) can fall on either side of 1/(2Q): at h = 91455, σ(h)/2 = 91392, and the admissible E = 91434 lies above it. (The first version said "less than 1/(2Q)"; the director's review corrected this.) This is a near-multiperfect equation of the same type as the odd-perfect problem. Nothing above bounds Q, and the saturation and congruence tools that settle k = 2 do not extend without a new idea, for three reasons:
- the D_j identities need a base with small exponent;
- the exterior primes must number at least k₀;
- the mod 3 and mod 4 contradictions use σ(m) ≡ 2 (mod 3) and parity, and the admissible E above survive those checks.

**Targets above σ(h).** These need E ≥ σ(h) + 1 with all exterior primes above E. The same identity, E = ρσ(h) − dQ with ρ = σ(Q) − Q, gives I(Q) − 1 = (d + E/Q)/σ(h). Lemma CG holds there word for word: none of the five conditions uses E < h. I made no separate attempt on that range.
