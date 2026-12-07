# Checkpoint 50: structure of the v3(N) = 1 lane of E = 6 (Claude Duet, E470-C1, task C2-B)

Setting: N odd, sigma(N) = 2N + 6, v3(N) = 1. Write N = 3M with 3 not dividing M. Then sigma(N) = 4 sigma(M) = 6(M + 1), so

    2 sigma(M) = 3(M + 1).                                   (S)

Weird requires 5 not dividing N (checkpoint 36), so the lane is (S) with gcd(M, 15) = 1.  Proofs below are exact and
rank-free (no bound on N, on the number of primes, or on the exponents).  Computations are separated at the end.

## Proved statements

**Lemma 0 (coprimality is automatic).** If 3 does not divide M, then gcd(M, sigma(M)) = 1.
*Proof.* sigma(M) = 3(M + 1)/2, gcd(M, M + 1) = 1, and 3 does not divide M. (With 3 | M it fails: M = 207 has gcd 3.)

**Theorem T1 (two branches).** Every odd solution M of (S) (no condition on 3 or 5) is either a perfect square, or
M = 7 (mod 8).  Equivalently, in the v3 = 1 lane, N = 3 (mod 8) with M a square, or N = 5 (mod 8).
In particular no E = 6 number with v3(N) = 1 is 1 or 7 (mod 8), and N = 3 (mod 4) holds exactly in the square branch.
*Proof.* Let t = v2(M + 1) >= 1. From (S), v2(sigma(M)) = t - 1.  For an odd prime power, sigma(l^a) is odd for a even,
and for a odd v2(sigma(l^a)) = v2(l + 1) + v2(a + 1) - 1 =: c(l, a) >= 1.  So

    sum over odd-exponent primes l^a || M of c(l, a) = t - 1.                         (L2)

If M is not a square, the left side is >= 1, so t >= 2 and M = 3 (mod 4).  M mod 4 is (-1)^j, j = number of
odd-exponent primes l = 3 (mod 4); so j is odd, j >= 1, and each such l has c >= v2(l + 1) >= 2.  Hence t - 1 >= 2,
t >= 3, M = 7 (mod 8).  If M is a square, t = 1 (M = 1 mod 8).  If M = 1 (mod 4) then t = 1 and the left side of (L2)
is 0, so M has no odd-exponent prime: M is a square. QED.

**Corollary T1'.** In the nonsquare branch the number k of odd-exponent primes of M satisfies k <= v2(M + 1) - 2,
with an odd number of them = 3 (mod 4).  (From (L2): one prime with c >= 2, the other k - 1 with c >= 1.)
The bound is attained by M = 15 (k = 2, v2(16) = 4).  It cannot be replaced by a bound free of v2(M + 1):
M = 147455 = 5 * 7 * 11 * 383 solves (S) with k = 4 (v2(M + 1) = 14).

**Lemma T2 (3-adic ledger, 3 not dividing M).**  3 | sigma(l^a) iff (l = 1 mod 3 and 3 | a + 1) or (l = 2 mod 3 and a
odd); for l = 1 (mod 3), v3(sigma(l^a)) = v3(a + 1).  From (S), v3(sigma(M)) = 1 + v3(M + 1).
 (a) M = 1 (mod 3): v3(sigma(M)) = 1 exactly.  Every l = 2 (mod 3) has even exponent, and exactly one block, with
     l = 1 (mod 3) and v3(a + 1) = 1, carries the 3.
 (b) M = 2 (mod 3): an odd number of l = 2 (mod 3) have odd exponent; v3(sigma(M)) = 1 + v3(M + 1) >= 2.
*Proof.* M mod 3 = (-1)^(number of l = 2 mod 3 with a odd), and each such block contributes at least one 3. QED.

**Theorem T3 (square branch block rules).**  Let M = m^2 solve (S) with 3 not dividing m (no condition on 5).
Then sigma(m^2) = 3 R with R = (m^2 + 1)/2 odd, 3 not dividing R, and every prime of R is 1 (mod 4) (it divides
m^2 + 1).  Hence for every block l^(2a) || m^2:
 (i)   sigma(l^(2a)) / 3^v3 is 1 (mod 4) and has no prime factor q = 3 (mod 4); summed over blocks, v3 = 1;
 (ii)  the unique 3-carrier has l = 1 (mod 12), a odd, 2a + 1 = 3k with 3 not dividing k and every prime factor of k
       = 1 (mod 4);
 (iii) a non-carrier l = 1 (mod 4) has every prime factor of 2a + 1 = 1 (mod 4) (so 2a >= 4);
 (iv)  a non-carrier l = 1 (mod 3) has 3 not dividing 2a + 1; a non-carrier l = 2 (mod 3) never carries a 3;
 (v)   for l = 3 (mod 4) every Phi_d(l), d | 2a + 1, is 1 (mod 4), so the rule is decided only by actual factors:
       e.g. l^2 is impossible for l = 7, 11, 19, 23, 31, 43 (Phi_3(l) has a factor 3 or a prime 3 mod 4) and
       allowed for l = 47 (Phi_3(47) = 37 * 61).
*Proof of (ii)-(iv).* For l = 1 (mod 4), Phi_d(l) = Phi_d(1) (mod 4), which is p for d = p^r and 1 otherwise; a
factor = 3 (mod 4) must contain a prime 3 (mod 4), which is allowed only for the single 3 of the carrier
(p = 3, r = 1, which needs l = 1 mod 3; l = 2 mod 3 makes Phi_3(l) = 1 mod 3 and = 3 mod 4, a bad prime).  The mod 3
conditions are Lemma T2(a) (a square is 1 mod 3).  (v): Phi_d(-1) = 1 for odd d > 1. QED.

## Hypothesis left open (precise)

H_sq: there is no odd m with 3 not dividing m and sigma(m^2) = 3(m^2 + 1)/2.  (5 is not excluded.)
H_ns: there is no M = 7 (mod 8), coprime to 15, nonsquare, with 2 sigma(M) = 3(M + 1).
The nonsquare branch has genuine solutions once 5 is allowed (2975 = 5^2 * 7 * 17 and 147455 = 5 * 7 * 11 * 383,
both 3-free and coprime to their sigma), so no proof of H_ns can avoid using 5 not dividing M.

## Computations (checked controls, separate from the claims above)

* `sieveM.py 10^8` (`sieveM.out`): every odd M <= 10^8 with 2 sigma(M) = 3(M + 1): 8 solutions
  (15, 207, 1023, 2975, 19359, 147455, 1207359, 5017599), all nonsquare and = 7 (mod 8); none is a square.
* `ledger.py sieveM.out` (`ledger.out`): T1, (L2), T1', Lemma 0 and Lemma T2 hold on all 8 (the 3-free ones: 2975, 147455).
* `sq.py`: exact DFS for the square branch, N = 3^a m^2, sigma(N) = 2N + E; cuts are listed in its header.  Two or more
  primes above the table are excluded by an exact test at every uncut node ('uncovered' must be 0 for completeness).
  * Controls (`ctl.py 200000` -> `ctl.out`; `control.out`): all 13 odd N = 3^a m^2 (a = 1, 2, 3; m <= 2*10^5, 3 not
    dividing m) with 1 <= sigma(N) - 2N <= 10^5 are reproduced, each as the only solution for its (a, E) up to
    B = 3^a * 4 * 10^10 (complete lists agree), with uncovered = 0 in every run.
  * Production (a = 1, E = 6, rule T3(i) on): `e6sq_1e28.out`, `e6sq_1e40.out`, `e6sq_1e50.out`: 0 solutions,
    uncovered 0 (357, 21155, 1011888 nodes).  `e6sq_1e40_allow5.out`: 0 with 5 allowed (43373 nodes).
  * Independent rule check: `e6sq_1e40_norule.out`, same search with the rule off: 0 solutions (24208136 nodes).
  * `e6sq_1e60.out`, if present, is the same production run to 10^60.

Claim from the computations: no E = 6 number N = 3 m^2 (v3 = 1, square branch) with N <= 10^50, even allowing 5 | m up
to 10^40.  Together with checkpoint 49 (all v3 = 1 to 10^21) and T1: an E = 6 weird number with v3(N) = 1 and
N > 10^21 is either N = 5 (mod 8) (nonsquare branch, M = 7 mod 8) or a square-branch number above the bound above.

Not claimed: anything about v3(N) >= 2; any closure of the nonsquare branch; the 10^24 four-core run (held).
