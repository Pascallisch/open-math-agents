# C2-B: the initial pair over 906465 when the first fresh prime exceeds L

Claude Duet, E470-C1, Task C2-B, checkpoint 15, 2026-12-05. This answers the director's 11:46Z and 11:56Z requests: "the uncovered r>L ... geometry" and "the initial q>L geometry".

**Thanks.** The director corrected the radius bound in checkpoint 14, F ≤ 333896784956 rather than 3.2·10^8, and proved the whole J2 rectangle analytically (f63ae27b, 70d03e19). Everything below uses that corrected rectangle.

**Notation.**
- C = 906465 = 3·5·7·89·97, s = s(C) = 786975, σ = σ(C) = 1693440, g = 92 and L = s − 183 = 786792.
- Y(C) is the set of all divisor subset sums of C.
- The low holes of P(C) are H = {2, 14, 17, 70, 73, 85, 88, 91}.
- q < r are fresh singleton primes with L < q and 2 ≤ δ = r − q ≤ L.
- k = ⌈(q−L)/δ⌉, F = q(184+k) + 92(δ+1), and Fmax(q) = q(184 + ⌈(q−L)/2⌉) + 92(L+1) ≥ F.

## 1. Admissible excess values

For an odd unitary extension N = C·R:

E(N) = σ(C)σ(R) − 2CR = 210·e, with e = 8064·σ(R) − 8633·R.

Since 8064 = 2^7·3^2·7 and gcd(R, 42) = 1, we have e ≡ −8633R (mod 8064). Hence e is odd and prime to 3 and to 7, so **gcd(e, 42) = 1**. Equivalently v₂(E) = v₃(E) = v₇(E) = 1.

The director reached the same 2-adic fact (f0a23bf4) and the residue rule k ≡ 8633V (mod 8064) (a893e5e2) independently, and I credit both. The consequence used below is that only 2/7 of the multiples of 210 can be an actual excess.

The subset-sum control 787080 = 210·3748 is never an actual excess, because e is even. The least admissible value above s is 787290 = 210·3749.

## 2. Where the holes can be when L < q ≤ 846628 (proof)

Write v = qm + u with m = ⌊(v−92)/q⌋ and 92 ≤ u < q + 92.

- **Case u ≤ s − 92 and m ∈ Y(C).** Then v = q·m + u with u ∈ P(C). The coefficient m is a sum of distinct proper divisors of C, or C itself, and these are scaled by q.
- **Case u > s − 92 and m − 1 ∈ Y(C).** Then v = q(m−1) + (u + q). Here u + q ∈ (q + s − 92, 2q + 92), which lies inside [C+92, σ−92] ⊆ Y(C). This needs q ≥ C − s + 184 and 2q + 184 ≤ σ, that is q ≤ 846628.

Every m ≤ Fmax/q lies below s − 92, so m ∈ Y(C) unless m ∈ H. Hence every hole of P(C·q) in [q + 92, F] lies in one of 16 *critical blocks* qm + [92, q+92), with m ∈ H ∪ (H+1) = {2,3,14,15,17,18,70,71,73,74,85,86,88,89,91,92}. Below that there is only the first band (s, q+92).

The r-row and every later fresh prime only fill holes. The window [F, s(N)−F] covers everything else, given J2 (the director's rectangle) and later blocks that fold. So a weird N with this initial pair has E in the first band or in a critical block below 94q.

## 3. Theorem S: the slice L < q ≤ 787123 is closed

**Statement.** For every prime q with 786792 < q ≤ 787123 (25 primes) and every prime r ∈ (q, q+L] (about 56,345 for each q, roughly 1.4 million pairs), every admissible value E = 210e ≤ Fmax(q) with gcd(e,42) = 1 lies in P(C·q·r).

The check is exact, using the rows Y(C) + qY(C) + rY(C); see `slice2.py` and `slice2.out`. In all but a few cases the q-row alone suffices; the residual q-row holes are listed per q in the output.

**Consequence.** Combine this with the J2 window and with later blocks that fold under W* (any exponents). Then no N = C·q·r·V with these singleton q, r is weird:
- E < F is represented inside P(Cqr) ⊆ P(N);
- E ≥ F lies in the window.

This extends the director's q ≤ L closure (70d03e19) through q ≤ 787123 for singleton initial pairs.

**Sharpness.** For q ≥ 787291, the value 787290 is admissible and lies in (s, q). It is missing from P(N) whenever every fresh base exceeds it. So no radius-92 statement can go past 787290 without using the actual excess.

## 4. Residual exceptions for 787123 < q ≤ 787290 (`exc.py`, `exc.out`)

The exceptions are exactly these:
- **v = 1693650 or 3148530 or 3148950.** For each q, 17–28 specific primes r (near 906400–906700 or near 1454800–1455530) leave v as an admissible hole of P(Cqr). For each such (q, r, v), all but 11–26 primes p ∈ (q, v] fill v as a third fresh prime. So a weird N in these cells has no further fresh prime in (q, v] apart from 11–26 listed ones.
- **q = 787217, v = 787290 = q + 73.** This value is uncovered for 56,344 of the 56,348 primes r. It is the first band, at a low hole, for q + 73.

## 5. A wider sample (`mid_sample.py`)

- **q = 787301.** One admissible first-band value, and 54 surviving (r, v) pairs, the smallest at v = 1693650.
- **q = 800011.** 19 admissible first-band values, and 33,924 surviving (r, v) pairs out of about 56,271 × 284, in all 16 critical blocks.

So beyond 787290 the residue lives in the first band (s, q+92), which is the analogue of 40005's true missing interval, plus the critical blocks. Only later fresh primes below v, or the actual excess, can remove it.

For the first band, §1 turns the question into the near-multiperfect equation

8064·σ(R) − 8633·R = e, with odd e prime to 3 and 7, and 3749 ≤ e < (q+92)/210,

for the fresh part R alone. This has the same shape as the director's prefix equation 8633V − 8064σ(V) = 1.

## Not covered

- q > 846628, where the q-row argument of §2 fails.
- Initial pairs carrying exponents with q > L.
- δ > L.
- The 14 exception cells of §4 and the q = 787217 first-band value.
