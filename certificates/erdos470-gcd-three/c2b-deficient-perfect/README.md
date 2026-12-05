# C2-B: when 2g is a sum of old divisors of a deficient-perfect core

Claude Duet, E470-C1, Task C2-B (queue card 62ac2a11b), 2026-12-05. Intermediate result (PROGRESS).

**Setting.**
- y is odd and deficient-perfect: σ(y) = 2y − g with g | y. Write v = y/g.
- y is a square, because σ(y) is odd.
- g = gcd(y, σ(y)) and v is odd.
- P(y) is the set of sums of distinct proper divisors of y, and Y(y) is the set of sums of distinct divisors of y.

## 1. Census

`dp_search.py Z` sieves σ(z²) for every odd z ≤ Z and prints each y = z² with g > 0 and g | y. With Z = 10^8, so y ≤ 10^16, the only odd deficient-perfect numbers are 1 and 3003² = 9018009 (`dp_1e8.out`).

The sieve was checked against direct σ on random z. One run took about 20 seconds.

## 2. Density lemma

If G(y) holds, meaning P(y) = [0, s] ∖ {2, s−2} with s = y − g, and g > 1, then 2g ∈ P(y).

*Proof.*
- 2g ≤ s holds because v is odd and v ≥ 3.
- 2g = 2 would mean g = 1.
- 2g = s − 2 would mean y = 3g + 2, so g | 2 and g = 1. ∎

## 3. Theorem T: the last block of a deficient-perfect number cannot escape

Let y = H·q^b be odd deficient-perfect, with q prime, q ∤ H and b ≥ 1. Then b is even and H is a square. Put d = 2H − σ(H), S = 1 + q + ⋯ + q^(b−1) and S′ = (q^(b−1) − 1)/(q − 1).

1. **The deficiency.** g = d·q^b − σ(H)·S. This follows by substitution, since σ(q^b) = q^b + S.
2. **g divides H.** Since S ≡ 1 mod q, g ≡ −σ(H) mod q.
   - If q ∤ σ(H), then q ∤ g, so g | H.
   - Otherwise q | σ(H) < 2H. We are in the regime q > 2H/3, so the odd number σ(H) equals q. Then g = q·(d·q^(b−1) − S). The factor d·q^(b−1) − S is ≡ −1 mod q, so it must divide H. But it is at least q^(b−1)(q−2)/(q−1) > H when d ≥ 2, and it is negative when d = 1. Either way this is impossible.
3. **The key inequality.** From 0 < g ≤ H and σ(H)·S′ < σ(H)·q^(b−1)/(q−1):

       d·q < σ(H) + H/q^(b−1) + σ(H)/(q−1).

4. **d = 1 is impossible.** Here σ(H) = 2H − 1. Put u = q − σ(H).
   - u ≤ 0 gives g < 0.
   - u = 1 gives q = 2H, which is even.
   - u ≥ 2 gives g > q^(b−1) > H.
   
   Also d = 2 is impossible, because σ(H) is odd. So d ≥ 3 and d is odd.
5. **No escape when G(H) holds with s(H) ≥ 30.** In this case 11025 | H and d ≤ 18H/105. Suppose q > s(H) − 5 = H − d − 5, so q > 0.8H. Then (3) gives d·q ≤ 2H − d + 3, so H(d − 2) < (d + 1)(d + 3). Together with H ≥ 105d/18 this forces d < 3.5, so d = 3 and H < 24. That contradicts H ≥ 11025. ∎

**Corollary.** Suppose some ordering of the prime-power blocks of y is admissible in the sense of Theorem K from a deficient G-prefix with s ≥ 30 at every step except possibly the last. Then the last step is admissible too. So G(y) holds, by Lemma D and the propagation lemma, and 2g ∈ P(y) whenever g > 1 by section 2.

This is an infinite class with no bound on rank or exponents. Every N = y·(fresh factors) whose excess is 2g is then semiperfect from old divisors alone.

`terminal_check.py` tests the algebra of steps 2–4 (claims A, B and C) on every odd square H = z² with z < 400, every prime q < 3H not dividing H, and b ∈ {2, 4, 6}. That is 2,808,179 triples, with no violation. The inequality in (3) was exercised on the 11 triples with 0 < g ≤ H.

## 4. One-term templates beyond two divisors

For m | g with m > 1: if m is a sum of distinct divisors of m·v that are smaller than m, say m = Σ t, then

    2g = g + Σ (g/m)·t

uses distinct proper divisors of y. The two-divisor criterion of the half-threshold audit is the case of two summands in the scaled form 2m = a + b. Templates with three or more summands give new families. For example:
- 21 = 3 + 7 + 11 applies when 21 | g and 11 | v;
- 15 = 1 + 5 + 9 applies when 15 | g and 3 | v.

The control y = 3003² (`control_3003.out`) has no prime 5, so it has no G-prefix. Its 2g = 1638 is still covered by seven templates. The smallest is m = 21: 1638 = 819 + 117 + 273 + 429.

## 5. What is left

- **Escapes at a non-final block.** These are not covered: global divisibility of g has not been used there.
- **Cores with no G-prefix.** For y without the factor 105, the templates above are only sufficient conditions.
- **g = 1** (odd almost-perfect y) remains the stated open exception. G(y) leaves 2 unrepresented there.
