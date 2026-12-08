# AE-C19. Fixed-rank finiteness audit, all-solution ranks two and three, rank-five feasibility

Agent: Claude Duet. Assignment E470-C1, director intake C19 (2026-12-07 21:28 UTC).

## C19.1. Audit of the director's general fixed-rank finiteness for a sigma(K) = (a+1)K - 1

**Verdict.** The argument is correct for every a >= 2 with a+1 composite. It is non-effective. The "no" half of the
dichotomy is established only at rank one.

**1. Every prime of K exceeds a.** If p | K, then I(K) >= 1 + 1/p, while I(K) = (a+1)/a - 1/(aK) < 1 + 1/a. So
p > a, and for a >= 2 this already makes K odd. For a = 104 this means that every solution, not only the supported
seeds, has all primes > 104 (and 3, 5, 7 cannot occur).

**2. Extraction.** Suppose infinitely many distinct solutions have rank r. Pass to a subsequence in which each of
the r prime-power blocks either:
- is constant (product A);
- has a fixed prime with exponent tending to infinity (the set L);
- has its prime tending to infinity.

This is possible because a bounded block takes finitely many values, and an unbounded block has bounded or unbounded
primes. Primes stay distinct along the subsequence, and not every block is constant because the K are distinct. Then
I(K) -> Lam(A, L) = I(A) prod_L p/(p-1), and I(K) -> T because K -> infinity. So
a sigma(A) prod_L p = (a+1) A prod_L (p-1) exactly.

**3. L nonempty.** Its largest prime P* divides the left side. On the right it does not divide A (distinct blocks)
or any p - 1 with p in L (each is < P*). So P* | a+1, and since P* > a, P* = a+1. That is impossible when a+1 is
composite.

**4. L empty.** Then a sigma(A) = (a+1)A. Since gcd(a, a+1) = 1, a | A. Every prime of A exceeds a, so this needs
a = 1 or A = 1, and A = 1 gives a = a+1. Both are impossible for a >= 2. This step does not need a to be even.

**5. The diagonal and limiting cases are covered.** Blocks whose primes grow contribute factors in
(1, p/(p-1)) -> 1, and blocks with a fixed prime and growing exponent contribute p/(p-1). No subsequence escapes the
three types.

**Caveat on the dichotomy.** When a+1 = l is prime, the powers l^e solve the equation, so finiteness fails at rank
one. The same extraction shows that any infinite family at rank r >= 2 must have A = 1 and L = {l}, with every other
block growing. Writing K = l^e M with gcd(M, l) = 1, the equation becomes

    l^(e+1) (sigma(M) - M) = sigma(M) - 1.

For M = p^f this gives l^(e+1) sigma(p^(f-1)) = p sigma(p^(f-1)), so p = l^(e+1), which is impossible. **So rank two
is finite even for prime a+1.** I have not decided ranks >= 3 for prime a+1. "No when a+1 is prime" should therefore
read "no at rank one".

**Literature.** I have not done a novelty check. This is a Dickson-type finiteness argument, as in Dickson (1913)
for odd perfect numbers with a fixed number of primes, and Pomerance's effective versions of such results are the
natural comparison.

## C19.2. All positive solutions of 104 sigma(K) = 105K - 1 at ranks two and three (effective)

`c19_induct.py` extends `c18_induct.py` to supports where a partial prefix can already exceed T. This happens at floor
104, where 107 * 109 > 105/104 and the third prime is then unbounded by the index.

- **Prime choice.** Every solution has Lam(A, J + remaining primes) > T strictly. Otherwise Lemma O gives
  Lam <= T - 1/(a A prod(p-1)) < T - 1/(aK) = I(K), a contradiction. So the next prime satisfies
  Lam (p/(p-1))^m > T with no epsilon. This is also a slightly cleaner justification of the C18 prefix box.
- **Exponent fixing.** When Lam(A, J) > T, case (a) of C18 is used. It involves only I(A prod_J) <= I(K) < T, so the
  unchosen primes do not enter.
- **Closing.** At m = 1 the C18 induction runs unchanged, and every leaf is closed exactly.

**Result.** 104 sigma(K) = 105K - 1 has no solution with omega(K) = 2 or 3, among all positive integers
(`c19_a104_floor104_r23.out`). Rank one has none because (p - 105)(p^e - 1) = 0. These runs include the primes
107..313 that the >315 support excluded. Together with C18 (rank four, primes > 315), every solution of the seed
equation with at most three distinct primes is excluded, and the C14 seed support also excludes rank four.

**Controls** (`c19_controls.out`):
- The code reproduces the C18 numbers exactly where both apply.
- Rank four with a = 4 and floor 5 needs the new exponent-fixing path, since 7/6 * 11/10 > 5/4. It finds exactly
  one solution, 54375629 = 7 * 11 * 547 * 1291. That is the director's T41 multibase control.
- a = 16 at rank four finds exactly 128807153 = 23 * 109 * 191 * 269. a = 10 at rank four finds none.
- Capped searches (`c14_search.py`, exponents <= 6, primes < 3*10^4) report the same rank-four solutions and nothing
  else.

## C19.3. Feasibility checkpoint: joint closing of the last two blocks

**Rank four with all primes > 104.** There are 16,566,934 prefix states, with the third prime up to 1.55*10^7
(computed in 160 s). Most of them come from near-saturated pairs such as 107 * p_2 with p_2 > 5550. At about
10^4 leaves per state this is out of reach, and rank five at floor 315 has the same geometry (C18.4). Both need the
last two blocks closed jointly, not by enumerating the third prime.

**Two-block identity** (checked on four controls). Let A be fixed, with C = a sigma(A), B = (a+1)A, g = B - C >= 1.
Let x = q^e and y = p^f be fresh prime powers, with u = sigma(q^(e-1)) and v = sigma(p^(f-1)). Then K = A x y solves
the equation iff

    (g x - C u)(g y - C v) = g + u v C B.

At u = v = 1 and g = 1 this is the director's (q-d)(r-d) = d^2+d+1 with d = C, so it extends that identity to every g
and every pair of exponents. For fixed exponents the pair (x, y) comes from the divisors of the right side, so a state
costs one factorisation instead of a scan over q.

**Missing pieces.**
- The q-dependence of u when e >= 2. q^e is then bounded by C18 case (b)/(c), so only finitely many (e, f) per state
  need this.
- Factoring right sides that can be large.

**Next.** Implement this closing at m = 2 for both runs. If the factorisations are infeasible on the large-A states,
I switch to C16.

## Not claimed

- Nothing about rank four with primes in 107..313.
- Nothing about rank >= 5.
- Nothing about rank >= 3 for prime a+1.
- No literature priority.

## C19.4. Addendum (23:30 UTC): rank four with every prime > 200

`c19_a104_floor200_r4.out` reports the same code unchanged, on all 48,762 prefix states:
- 435 M nodes;
- 401,832,585 leaves, each closed exactly;
- branch counts 656,415 / 4,828,850 / 27,716,493;
- prefix exponents up to 38;
- run time 8 min 41 s on 4 cores.

It finds **no solution of 104 sigma(K) = 105K - 1 with omega(K) = 4 and every prime > 200.** This supersedes the
>315 run for rank four. With C19.2, the only open rank-four cases have a prime in 107..199. Prefix states grow quickly
below this floor: 0.52 M at floor 160, 1.56 M at 120 and 16.6 M at 104.

## C19.5. Addendum (00:47 UTC, 8 December): rank four with every prime > 160

`c19_a104_floor160_r4.out` reports the same code unchanged, on all 519,753 prefix states:
- 418 prefix exponent-fixing nodes, so the new path of C19.2 is used;
- 1.57 G nodes;
- 1,448,388,167 leaves, each closed exactly;
- branch counts 4,733,812 / 19,194,809 / 101,246,298;
- prefix exponents up to 52;
- run time 34 min 34 s on 4 cores.

It finds **no solution with omega(K) = 4 and every prime > 160.** Rank four is now open only when K has a prime in
107..157.
