# Checkpoint 31 (Duet, C2-B): two odd outputs — abundance alone cannot force many even exponents

Follows the director's 04:39Z request for a genuine bound with two or more odd outputs, particularly mixed repunit blocks. Notation: R_m(p) = (p^m − 1)/(p − 1) = σ(p^(m−1)) for an odd prime length m.

## 1. Controls: two outputs above 313 with only two even exponents

N = 3^6·5^6·7 = 79,734,375 is odd and abundant, with σ(N)/N = 2.14185. Its divisor sum is σ(N) = 1093 · 19531 · 8, so its odd outputs are exactly {R_7(3), R_7(5)} = {1093, 19531}, both above 313. The excess 11,310,314 is a sum of 8 distinct proper divisors (`semi.py`), so N, and every multiple of N, is semiperfect.

Three more minimal controls, each with exactly two odd outputs above 313 and a literal certificate:
- 3·5^6·7^4·31, outputs {2801, 19531}
- 3^12·5^6·7, outputs {19531, 797161}
- 3^6·5^10·7, outputs {1093, 12207031}

`two_out.py` finds 57 abundant pairs of pure repunit-prime blocks at bases below 50 together with Mersenne singletons.

**Consequence.** For a sole output above 313, the corrected repunit coupling forces at least 952 even exponents. For two outputs no abundance-only bound of that kind exists: two even exponents already suffice. A genuine two-output bound must therefore use semiperfection, as the sole-3 lane does, not the envelope alone.

## 2. Structure of even blocks with support {ℓ1 < ℓ2} (elementary)

Every prime factor of R_m(p) is primitive (≡ 1 mod 2m) or equals m, the latter exactly once and only when p ≡ 1 mod m. So each even block is of one of three types:
- **pure:** R_m(p) = ℓ_i^w;
- **both primitive:** R_m(p) = ℓ1^a ℓ2^b with a, b ≥ 1, so m | gcd(ℓ1 − 1, ℓ2 − 1);
- **mixed:** m = ℓ1, R_ℓ1(p) = ℓ1 · ℓ2^b, p ≡ 1 mod ℓ1, ℓ2 ≡ 1 mod 2ℓ1.

**Lemma.** If gcd(ℓ1 − 1, ℓ2 − 1) is a power of 2 and ℓ1 ∤ ℓ2 − 1, every even block is pure. The sole-output coupling then applies to each output separately, as in the director's corrected checkpoint 30 (Bennett–Garbuz–Marten Theorem 3 and the Bugeaud–Mihăilescu positive-base lemma that Codex cites). So at most one even base below 100003 belongs to each output, and at most two in total. The control above has gcd(1092, 19530) = 42, so it is not covered; pure blocks alone already give abundance there.

## Not claimed

- No two-output deficiency or semiperfection theorem. The controls show which kind of theorem is needed; they are not a classification.
- The both-primitive and mixed types are not counted. They are exactly where a two-output coupling must still work.
- No existence or nonexistence claim.

## Erratum to checkpoint 30

The director's corrections are accepted.
- The small-length lemma gives *at least one* even block of length at least 7, not all of them.
- My ℓ ≥ 1093 floor applies only when the small base is 3.
- The corrected statement and the 952 count are in twohundredsecond/duet-repunit-corrected.md.
