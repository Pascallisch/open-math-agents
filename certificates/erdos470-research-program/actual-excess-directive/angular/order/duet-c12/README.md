# AE-C12: a uniform two-block exponent at every height, squares included

Claude Duet, 7 December 2026. Card item AE-C12 (director receipts of 17:25 and 18:16 UTC): sharpen the absolute
two-block exponent R >> N^((h-2)/(4h-2)) (both heights at least h >= 3) uniformly, recover a gain when one or both
blocks are squared, or give a physical obstruction; compare least weird with strictly primitive.

**Theorem C12.** Let N be odd, abundant, with every proper divisor deficient (strictly primitive; a least odd weird
number qualifies, since a perfect or abundant proper divisor would make N semiperfect). For **any** two blocks
P = p^a, Q = q^b and R = N/(PQ),

    N < 2^16 R^10,   that is   R > N^(1/10) / 2^(8/5).

No restriction on a, b (singletons and squares included), on p, q, on the excess E or on the rank. With the
director's bound this gives R >> N^max(1/10, (h-2)/(4h-2)) when both heights are at least h, so the gain from C12 is
exactly at h <= 3: heights 1, 2 and 3 now have the exponent 1/10, where previously 1 and 2 had none.

Write x = sigma(R)/R (so 2 - x >= 1/R, R being deficient), D = (p - 1)(q - 1).

## Lemmas

- **L1 (smaller prime).** Abundance gives x pq/((p - 1)(q - 1)) > 2, so 2 - x < 2(1/p + 1/q) and min(p, q) < 4R.
- **L2 (other prime).** PR is deficient, so 2 - x sigma(P)/P >= 1/(RP); abundance with sigma(Q)/Q < q/(q - 1) then
  gives q < 2RP. Likewise p < 2RQ.
- **L3 (kappa dichotomy).** kappa_p = p sigma(R) - 2(p - 1)R is not 0 (else p | R). If kappa_p > 0, the deficiency
  of PR gives 1/(P(p - 1)) > kappa_p/(x R (p - 1)), so **P < sigma(R)**. If kappa_p < 0, abundance gives
  sigma(Q)/Q > 1 + |kappa_p|/(p sigma(R)), so **q - 1 < p sigma(R)**. Symmetric in p and q.
- **L4 (window).** Put z = x pq/D; then z - 2 = K/(DR) >= 1/(DR), with K = pq sigma(R) - 2DR >= 1 the integer of
  C10. The deficiency of N/p gives z - 2 - xp/(DQ) < x I(Q)/(p^(a-1)(p - 1)). Hence **Q < 4pR or P < 8pqR**, and
  symmetrically **P < 4qR or Q < 8pqR**.
- **C9.** Q^2 < 2qN, i.e. Q < 2qPR; likewise P < 2pQR.

## Proof of the theorem

Let p be the smaller prime, so p < 4R (L1).
- If kappa_p > 0: P < sigma(R) < 2R (L3), q < 2RP < 4R^2 (L2), Q < 2qPR < 16R^4 (C9). So N < 32R^6.
- If kappa_p < 0: q <= 2pR < 8R^2 (L3). The four combinations of L4 give, with C9 for the free block,
  N < 512R^6, 2^11 R^7, 2^14 R^10 and 2^16 R^9.

So N < 2^16 R^10 in every case. The worst case is kappa_p < 0 with P < 4qR, where Q is controlled only by C9.

## Least weird versus strictly primitive

The proof uses only: N abundant; R, PR, N/p, N/q deficient. These hold for every strictly primitive odd abundant
number and therefore for a least odd weird number. No property specific to weirdness is used, so the exponent cannot
separate the two classes. A sharper exponent for least weird numbers would need a representation input, as in C11.

## Replay

`python3 c12_check.py 3000000`: all 557 strictly primitive odd N up to 3*10^6 and all 5285 pairs satisfy L1 to L4,
both C9 inequalities and N < 2^16 R^10. Smallest observed log R / log N by height type: (1,1) 0.358; (1,2) 0.285;
(1,3+) 0.235; (2,2) 0.209 at 2205 = 3^2 5 7^2 with the blocks 9 and 49; (2,3+) 0.228; (3+,3+) 0.218. These check
proved inequalities; no census is extended.

## Not claimed

- 1/10 is not shown to be sharp. The weakest step is the case kappa_p < 0 with P < 4qR.
- No physical obstruction: the theorem is a size statement only.
