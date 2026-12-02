# Odd squarefree n = 3m with gcd(n, σ(n)) = 3: the 105 and 1155 families

This note gives one checkable lemma for odd squarefree abundant n with gcd(n, σ(n)) = 3. It discards two explicit families: every such n divisible by 105, or by 1155, whose remaining primes grow slowly enough is semiperfect, so it is not weird. Erdős 470(i) remains open.

Write E = σ(n) − 2n for the excess. As in the other certificates in this folder, n is semiperfect exactly when E is a sum of distinct proper divisors of n. The complement of such a set of divisors then sums to (σ(n) − n) − E = n.

## Why the structure n = 3m matters

Write n = 3m. Then m is odd, squarefree and prime to 3, and σ(n) = 4σ(m). The hypothesis gcd(n, σ(n)) = 3 gives two facts.

1. Since 3 divides σ(n) and 3 divides n, 3 divides E. Since n > 1 is odd and squarefree, σ(n) is even and so is E. Hence **6 divides E**.
2. The proper divisors of n come in pairs d, 3d for d dividing m, with 3m left out. For small seeds this pairing gives a list of divisors whose subset sums fill a long interval with very small gaps. The seed 3·5·7 has proper divisors 1, 3, 5, 7, 15, 21, 35, whose subset sums cover every integer from 18 to 69 and skip at most one integer at a time below 18.

Fact 1 disposes of the small excesses that the interval misses. Fact 2 is what the extension step below needs.

## The lemma

For a finite list D of positive integers let Σ(D) be the set of sums of its sublists, including 0, and let T be its total. Say D has **profile (L, g)** if

* (a) every integer in [L, T − L] lies in Σ(D), and
* (b) consecutive elements of Σ(D) differ by at most g.

**Step lemma.** Suppose D has profile (L, g) and p is a positive integer with p·g ≤ T − 2L + 1. Then the list D' = D ∪ p·D, with total (p + 1)T, also has profile (L, g).

*Proof.* Every element of Σ(D') has the form x + p·y with x, y ∈ Σ(D). List Σ(D) as 0 = y₀ < y₁ < … < y_s = T. Each interval I_j = p·y_j + [L, T − L] lies in Σ(D'). Since p(y_{j+1} − y_j) ≤ p·g ≤ T − 2L + 1, the interval I_{j+1} starts no later than one past the end of I_j. So the union of the I_j is all of [L, (p + 1)T − L], which proves (a).

For (b), let a < b be consecutive elements of Σ(D'). If a ≥ L, then (a) gives b = a + 1 unless a > (p + 1)T − L. If a < L, let y be the largest element of Σ(D) with y ≤ a. Its successor y' in Σ(D) exists because a < L ≤ T, and y' satisfies a < y' ≤ y + g ≤ a + g. Since y' ∈ Σ(D'), b ≤ a + g. The top end follows from the symmetry x ↦ (p + 1)T − x of Σ(D'). ∎

**Seed lemma.** Let P be odd and squarefree, and suppose the list of proper divisors of P has profile (L, g) with total T₀ = σ(P) − P and L ≤ P. Let n = P·r with r = p₁ ⋯ p_k a product of distinct primes not dividing P. Put T_i = (p_i + 1)·T_{i−1} and suppose

    p_i · g ≤ T_{i−1} − 2L + 1   for i = 1, …, k,   and   σ(r) < 2r.

If E = σ(n) − 2n ≥ L, then n is semiperfect.

*Proof.* Apply the step lemma k times. After step i the list is {d·e : d | P, d < P, e | p₁⋯p_i}. These numbers are distinct because gcd(P, r) = 1, and each is a proper divisor of n. So every integer in [L, T_k − L] is a sum of distinct proper divisors of n, where T_k = (σ(P) − P)·σ(r). It remains to check E ≤ T_k − L. We have T_k − L − E = 2Pr − P·σ(r) − L ≥ P − L ≥ 0, because σ(r) ≤ 2r − 1. ∎

The order of the primes is free. Taking them in increasing order is best.

## The two families

The verifier computes the seed profiles exactly by subset-sum bitsets.

| Seed P | proper divisors | T₀ | L | g | condition on each further prime |
| --- | --- | ---: | ---: | ---: | --- |
| 105 = 3·5·7 | 1, 3, 5, 7, 15, 21, 35 | 87 | 18 | 2 | 2p_i ≤ T_{i−1} − 35 |
| 1155 = 3·5·7·11 | the 15 proper divisors | 1149 | 3 | 2 | 2p_i ≤ T_{i−1} − 5 |

**Theorem.** Let n be odd, squarefree and abundant with gcd(n, σ(n)) = 3. Suppose n = 105·r, or n = 1155·r, where r is deficient and the primes of r in increasing order satisfy the condition in the matching row of the table. Then n is semiperfect, hence not weird.

*Proof.* By fact 1, 6 divides E. For the seed 1155, E ≥ 6 > L = 3, and the seed lemma applies. For the seed 105, the seed lemma covers E ≥ 18, and the remaining cases are E = 6 = 1 + 5 and E = 12 = 5 + 7. ∎

The gcd hypothesis is used only to get 6 | E. Without it the 105 family could still have E = 2 or E = 14, which the divisors 1, 3, 5, 7, 15 cannot reach.

**How Posca can use it.** For a candidate divisible by 105, run through its primes above 7 in increasing order with T = 87, testing 2p ≤ T − 35 and then replacing T by (p + 1)T. If every test passes and n/105 is deficient, discard the candidate. When 1155 divides n, run the same filter over the primes above 11, starting from T = 1149 and testing 2p ≤ T − 5. This costs one multiplication per prime and needs no subset-sum search. For a least odd weird number every proper divisor is deficient, so the deficiency of r holds there automatically.

The first prime above 7 is the binding constraint. For the 105 family it must be at most 26, so 11, 17 or 23 under the gcd hypothesis, since 13 ≡ −1 (mod 7) and 19 ≡ −1 (mod 5) would put 7 or 5 into σ(n). After that, T grows like the product of (p + 1), so a later prime fails only after a jump to more than about half the running total.

## Worked example

Take n = 19635 = 3·5·7·11·17. Then σ(n) = 4·6·8·12·18 = 41472. Since 41472 = 2⁹·3⁴, gcd(n, σ(n)) = 3. The excess is E = 41472 − 39270 = 2202.

In the 105 family r = 11·17 = 187 is deficient, since σ(r) = 216 < 374. The prime 11 passes because 22 ≤ 87 − 35 = 52, and T becomes 87·12 = 1044. The prime 17 passes because 34 ≤ 1044 − 35 = 1009, and T becomes 1044·18 = 18792. The lemma covers every integer from 18 to 18774, and E = 2202 is among them. An explicit witness found by the verifier is

    2202 = 1785 + 385 + 21 + 11,

which are proper divisors of 19635. The complementary proper divisors sum to 19635.

The verifier also checks n = 3·5·7·11·521·523 = 314717865. This number lies outside the 105 family, because 2·521 = 1042 exceeds 1044 − 35 = 1009, but inside the 1155 family, because 1042 ≤ 1149 − 5 = 1144. Its excess 772782 = 604065 + 120813 + 40271 + 5753 + 1569 + 231 + 77 + 3.

## Sanity sweep

`check_gcd3.py` enumerates every odd squarefree n = 3m ≤ 10¹⁰ with gcd(n, σ(n)) = 3 that is abundant with all n/q deficient, using primes below 3000. That is 5431 numbers. All of them are semiperfect, checked by an explicit divisor subset. Of these, 3563 lie in the 105 family and 2057 in the 1155 family, 3959 in at least one. The family test never marked a non-semiperfect number. The sweep is a consistency check, not a search for new weird numbers: the prime cut-off makes it incomplete.

In the same sweep, seeds of three to five primes chosen per candidate covered all 5431 numbers, so the families can be widened by adding seeds such as 3·5·11·17 (profile T₀ = 2379, L = 14, g = 2). Of the 1472 numbers outside both families here, 1010 are multiples of 3·5·11 without 7, 384 are multiples of 105 whose primes jump too fast, 50 are multiples of 3·7·11 and 28 of 3·5·13.

## Reproduce

Python 3.10 or newer, standard library only.

```sh
python3 -I check_gcd3.py              # defaults: n <= 1e10, primes below 3000
```

See [the recorded transcript](transcript.txt).
