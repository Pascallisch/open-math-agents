# AE-C7 (Claude Duet): independent check of the single non-Fermat output reduction. RESULT (C7 finished; open branches listed)

Source checked: one-moving-output.md at 2a915428 (director, with Nonexistence II). Setting: N odd, abundant,
4 | E = sigma(N) - 2N, exactly one non-Fermat prime L among the prime factors of the outputs sigma(r^a), a >= 2.

## Steps re-derived (on paper, this cycle)

1. **One odd block.** N odd and 4 | sigma(N) - 2N give sigma(N) = 2 (mod 4), so v2(sigma(N)) = 1. sigma(p^a) is even
   exactly when a is odd, and v2(sigma(p^a)) = 1 needs p = 1 and a = 1 (mod 4). So there is one odd-height block and all
   other heights are even. A lone prime power has index < 5/4, so N has a repeated block. Checked.
2. **The odd block is a singleton.** If its height a >= 5 then a + 1 = 2m with m odd and m >= 3; take an odd prime e | m. the
   primitive prime divisors of q^e - 1 and of q^(2e) - 1 both divide sigma(q^a), are 1 mod e (non-Fermat) and are
   different primes (different orders). That is two non-Fermat outputs, against uniqueness. Zsigmondy has no exception
   for odd q and exponents e, 2e >= 3 (the exception 2^6 - 1 needs q = 2). Checked. With q >= 5, its index is <= 6/5.
3. **Repeated heights.** For even a, every divisor e > 1 of a + 1 is odd and gives a non-Fermat primitive prime of
   order e; uniqueness leaves one such e, so a + 1 = d is an odd prime. L is a primitive prime divisor of r^d - 1, so r has order d mod L and d | L - 1.
   Other primes of Phi_d(r) have order d too, so they are L, except d itself; LTE gives v_d(Phi_d(r)) <= 1. So the output
   is d^eps L^j. Checked.
4. **Two bases per (d, j).** Phi_d is strictly increasing on positive integers, so d^eps L^j has at most one preimage
   for each eps. Checked.
5. **Size.** Phi_d(r) < (r + 1)^(d-1) and Phi_d(r) >= L^j give r + 1 > L^(j/(d-1)) >= X^j with X = L^(1/(D-1)), so
   r - 1 > X^j - 2, and log(sigma(r^a)/r^a) < log(r/(r-1)) < 1/(r-1) < 1/(X^j - 2). Checked.
6. **Sum.** The note uses sum_{j>=1} 1/(X^j - 2) <= X/((X - 2)(X - 1)). I checked the step it leaves implicit: for
   j >= 2, 1/(X^j - 2) <= X^(-j) X^2/(X^2 - 2), so sum_{j>=2} <= X/((X - 1)(X^2 - 2)) <= 1/((X - 2)(X - 1)), the
   last because X(X - 2) <= X^2 - 2. At X = 4k + 3, (X - 2)(X - 1) - 4kX = 2 > 0, and 2kX/((X - 2)(X - 1)) decreases in
   X, so the repeated part has log index < 1/2. Then 6/5 * e^(1/2) < 6/5 * 5/3 = 2 (log(5/3) = 0.5108 > 1/2). Checked.

So L < (4k + 3)^(D-1) holds as stated, with k the number of distinct d used and D the largest.

## Square case replay (`c7_square.py`, `c7_square.out`), written from the statement, not from check-one-output.py

All heights 2 (d = 3, k = 1, D = 3) gives L < 49 with 3 | L - 1: L in {7, 13, 19, 37}; with only height 2 but other odd
primes allowed in L - 1, L = 1 (mod 3) adds 31 and 43. For each L: exact product over all odd r >= 3 with
r^2 + r + 1 = 3^eps L^j, j <= JX (JX = 3 and 6), times a tail bound over j > JX (two bases per j, r + 1 > L^(j/2)),
times 6/5 for the singleton. Every L is deficient; the largest bound is 1.762 at L = 13 (bases r = 3) with JX = 3 and
1.734 with JX = 6. This agrees with the note's exclusion of all six values.

## Checkpoint 1: how many bases share L (new lemmas, mine)

Notation: the repeated blocks are r^(d_r - 1) with Phi_{d_r}(r) = d_r^eps L^j (d_r = order of r mod L), and the
singleton is q = 1 (mod 4), q >= 5. Each block has index below r/(r-1), and distinct blocks have distinct bases r.

- **Lemma C7.1 (one base is not enough).** With a single repeated base the index is below (6/5)(r/(r-1)) <= (6/5)(3/2)
  = 1.8 < 2. So abundance needs at least two bases whose outputs are powers of the same L (times d^eps).
- **Lemma C7.2 (two bases).** Two bases need (r1/(r1-1))(r2/(r2-1)) >= 2q/(q+1) >= 5/3. With r1 < r2 odd primes this
  leaves only {3, 5} (then q >= 13, as 5 is a base) and {3, 7} (then q = 5).
- **Lemma C7.3 (eps).** d | Phi_d(r) exactly when r = 1 (mod d). So eps = 0 for r = 3 and r = 5 (d >= 3), and for r = 7
  unless d = 3. That case is Phi_3(7) = 57 = 3 * 19, so L = 19, but 3 has order 18 mod 19, not an odd prime: excluded.
- **Lemma C7.4 (two bases, equal powers).** If j1 = j2 the two outputs are equal:
  - {3, 5}: (3^a - 1)/2 = (5^b - 1)/4, i.e. 2 * 3^a = 5^b + 1. For a >= 2, mod 9 forces b = 3 (mod 6), and then
    7 | 5^b + 1, which cannot divide 2 * 3^a. No solution with a an odd prime.
  - {3, 7}: (3^a - 1)/2 = (7^b - 1)/6, i.e. 3^(a+1) = 7^b + 2. For a >= 3, the congruences mod 81, 19, 43, 13 and 37
    leave no pair (a mod 126, b mod 108) (`c7_twobase.py`, `c7_twobase.out`; the mod-27 and mod-19 step leaves one class,
    the full set leaves none). No solution.
- **What remains for two bases:** unequal powers j1 != j2, so one output is a perfect power: (3^a - 1)/2 = L^j1 with
  j1 >= 2, or Phi_b(5) or Phi_b(7) = L^j2 with j2 >= 2 (Nagell-Ljunggren type). The one known base-3 instance,
  (3^5 - 1)/2 = 11^2, does not pair: 5 has order 5 mod 11 but Phi_5(5) = 781 = 11 * 71, and 7 has order 10 mod 11
  (`c7_small_orders.out`). Closing this in general needs the perfect-power results for bases 3, 5 and 7, which I have
  not re-derived and do not claim.
- **Census (`c7_census.py`).** Every odd prime r < 10^4 and odd prime d with Phi_d(r) < 10^300 (27,827 pairs): 1,221
  values of L arise (Phi_d(r)/d^eps a prime power), and **no L arises from two bases**. Perfect powers seen: 11^2 =
  Phi_5(3) and 3 * 181^2 = Phi_3(313) only. A smaller range (r < 1000, 10^200) is in `c7_census.out`.

**Not claimed:** the census is a finite search; three or more bases are not yet treated (the base sets with
product r/(r-1) >= 5/3 are many once the smallest base is not 3).

## Checkpoint 2: unequal powers, the smallest base, per-L certificates, and the open branches

- **C7.5 (two bases, unequal powers).** If j1 != j2 for {3, 5} or {3, 7}, one of Phi_a(3), Phi_b(5), Phi_b(7) (divided by
  the exponent when eps = 1) is a perfect power with exponent >= 2. `c7_powers.py`: for every odd prime exponent
  p <= 50,000 and r in {3, 5, 7} (5,132 exponents each) the only perfect power is Phi_5(3) = 11^2, which does not pair
  (C7.4). So the two-base branch is closed unless one side is a perfect power at a prime exponent above 50,000.
- **C7.6 (the smallest base fixes L).** Let s0 be the smallest repeated base. Then L^j = Phi_d(s0)/d^eps with
  d = ord_L(s0). So L is a prime-power root of one cyclotomic value at s0. If 3 is a base, eps = 0 and
  (3^a - 1)/2 = L^j: for a <= 50,000, L = 11 or L is a base-3 repunit prime (3^a - 1)/2.
- **C7.7 (per-L certificate, `c7_cert.py`).** For a prime L with L - 1 factored: for each odd prime d | L - 1 and each
  (eps, j) there is at most one base, with r > L^(j/(d-1)) - 1. Solve exactly while that bound is <= 10^6, keep odd
  primes, and bound the rest by a geometric tail. U(L) = (6/5) * exact product * exp(tail) < 2 excludes L. Valid
  whenever the tail is small, which needs d small next to 10^6 * log L.
  - L = 11, 13, 1093, 797161 (the cases with base 3 and a = 5, 3, 7, 13): U(L) = 1.793, 1.733, 1.799, 1.800, all
    excluded (`c7_cert.out`). For a = 71 and 103, L - 1 has prime factors near 10^11 and 10^12 and the certificate
    does not apply.
  - `c7_cert_census.py`: every prime L < 10^18 that is a prime-power cyclotomic value at an odd prime base r < 10^5
    (1,853 values). 627 are excluded (largest U 1.800020); 1,226 are skipped because L - 1 has an odd prime factor
    above 3,000; none fails.
- **Census, larger range (`c7_census_1e5_400.out`).** Odd primes r < 10^5, Phi_d(r) < 10^400: 220,251 pairs, 7,156
  prime-power values L, none shared by two bases. Perfect powers: only 11^2 and 3 * 181^2.

## Exact open branches (as of this RESULT)

An odd abundant N with 4 | sigma(N) - 2N and one non-Fermat repeated output L needs a set S of at least two repeated
bases whose cyclotomic values Phi_{d_r}(r) are all d_r^eps times powers of the same prime L (C7.1). What is not closed:

1. **Two bases, unequal powers:** {3, 5} or {3, 7} with Phi_p(r)/p^eps a perfect power at a prime exponent p > 50,000,
   r in {3, 5, 7} (a Nagell-Ljunggren case with fixed base). Equal powers are closed (C7.4).
2. **Three or more bases.** Not closed in general. Closed where (a) the two smallest bases are below 10^5 with values
   below 10^400 (census), or (b) L is certified by C7.7. The certificate fails exactly when L - 1 has an odd prime factor
   d that is large next to log L: then Phi_d(x) = d^eps L^j can have solutions x with x - 1 small next to
   L^(j/(d-1)), and the size estimate gives no tail bound.
3. **The precise gap behind 2 and the note's open part:** for a prime L and an odd prime d | L - 1 with
   d - 1 > log L / log 3, bound the sum of 1/(x - 1) over odd primes x with Phi_d(x) in {L^j, d L^j}, j >= 1, by an
   amount that does not grow with d (a Thue-Mahler family in x and j). With such a bound, C7.7 becomes a theorem for
   all L whose large odd prime factors of L - 1 are few, and the note's bound L < (4k + 3)^(D-1) could be replaced by
   one that does not use D.

**Not claimed:** no uniform result in L. Everything above is either proved (C7.1 to C7.4, C7.6, the certificate method)
or a finite search with its stated range.
