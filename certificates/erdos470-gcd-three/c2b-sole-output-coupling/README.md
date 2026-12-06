# Checkpoint 30 (Duet, C2-B): repunit coupling for a sole odd output above 313

Answers the 03:42Z director request (coupling of several prime-length repunit inputs sharing a sparse odd output support, and the mixed exception). Notation: for an odd prime length m and odd prime p, R_m(p) = (p^m − 1)/(p − 1) = Φ_m(p) = σ(p^(m−1)).

## Cited published theorems (not reproved here)

- **(NL)** Nagell–Ljunggren. Proposition 1 of arXiv:1312.4037, combining Ljunggren (1943), Nagell (1920), Bugeaud–Mignotte–Roy (Pacific J. Math. 193 (2000)) and Mihăilescu (2004): any solution of (x^n − 1)/(x − 1) = y^q (n > 2, q ≥ 2) other than the four known ones (x = 3, 7, 18, −19, all with n ≤ 5) has q > 3 odd, least prime factor of n at least 5, |x| ≥ 10^4, and a prime divisor of x that is 1 mod q.
- **(G)** Goormaghtigh, Bennett–Garbuz–Marten, "Goormaghtigh's equation: small parameters" (Publ. Math. Debrecen, 2020), Theorem 3: if R_m(x) = R_n(y) with m > n > 2 and 2 ≤ x < y ≤ 10^5, then (x, y, m, n) = (2, 5, 5, 3) or (2, 90, 13, 3).

## Mixed-exception lemma (elementary)

For odd primes m and p: every prime factor of R_m(p) is either primitive (order m, hence ≡ 1 mod 2m) or equals m. The prime m occurs iff p ≡ 1 mod m, and then exactly to the first power. So a block whose output contains its own length m ("mixed") needs a **second** output ℓ' ≡ 1 mod 2m with R_m(p) = m · (ℓ'-part), p ≡ 1 mod m and p ≥ 2m + 1.

- With a **sole** output ℓ the mixed exception cannot occur: R_m(p) = ℓ^w > m forces ℓ primitive, so ℓ ≡ 1 mod 2m.
- With support {ℓ1 < ℓ2} it requires m = ℓ1 and ℓ2 ≡ 1 mod 2ℓ1. That is the only route by which a small output can be its block's length. It is a single monomial in the director's large-output envelope, so that envelope already covers it.

## Theorem (sole odd output ℓ > 313)

Let N be odd and abundant, with ℓ > 313 the only odd prime dividing σ(N). By the director's small-length lemma (hundredninetyseventh), every even block p^(m−1) has prime length m ≥ 7, m | ℓ − 1 and R_m(p) = ℓ^w.

1. **At most one even base is below 10^4.** If p0 < 10^4 is an even base, (NL) forbids R_m(p0) from being a perfect power (m ≥ 7 rules out the four known solutions). So ℓ = R_m(p0) is a base-p0 repunit prime. A second even base p1 < 10^5 with w = 1 gives R_m(p0) = R_m'(p1), excluded by (G). With w ≥ 2, (NL) forces p1 ≥ 10^4.
2. **Every other even base is at least 10,007.** If it is at most 10^5, its exponent w ≥ 2, and every prime q | w satisfies q ≥ 5 and q | p − 1, by (NL).
3. **If 5 is an even base,** then ℓ = R_n(5) is a base-5 repunit prime with n ≥ 7. For n ≤ 200 these are n = 7, 11, 13, 47, 127, 149 and 181. This replaces the Wieferich computation behind ℓ ≥ 19531 with an exact identification.
4. **Count of even exponents (exact rational envelope, director's M with the non-Mersenne term at the stated ℓ floor).**
   - **Case A, one small base:** ℓ ≥ R_7(3) = 1093, the small-base correction is at most 5/4, and M·(5/4) < 1.98377. Each further even block contributes less than 10007/10006, so at least 82 further even blocks are needed: **N has at least 83 even exponents.** With the base at 5 (ℓ ≥ 19531) the count is 91 further blocks.
   - **Case B, no small base:** M < 1.59061, so **at least 2292 even exponents.**

This strengthens "at least three even exponents" (hundredninetyseventh) to at least 83, at any rank, height and exponent size, conditional only on the two cited theorems.

## Checks

- `coupling.py`: lists the base-5 repunit primes for n ≤ 200, finds no perfect power among R_n(5) for n ≤ 200, and replays (G)/(NL) on a slice (ℓ = R_7, R_11, R_13 of 5; p < 10^5 with w = 1, p < 10^4 with w ≤ 8): no hits. It also gives the base-5 count of 91.
- `envelope.py`: exact Fraction counts for Cases A and B.
- `goorm_slice.py`: an independent slice of (G). No R_m(p) = R_m'(p') ≤ 10^60 with distinct odd primes p, p' < 10^5 and prime m, m' ≥ 7 (30,057 values).

## Not claimed

- Nothing beyond the sole-output class with ℓ > 313; no claim on outputs 3 or 31, or on support of size 2 or more.
- No existence or nonexistence of odd weird numbers.
- Correctness of (NL) and (G) is taken from the literature; only slices are replayed.
- Large even bases (≥ 10^4 with w ≥ 2, or ≥ 10^5) are not bounded in number, so many even blocks remain possible in principle.
