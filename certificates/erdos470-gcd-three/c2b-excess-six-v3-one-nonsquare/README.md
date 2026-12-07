# Checkpoint 51: nonsquare branch of the v3(N) = 1 lane, and corrections to checkpoint 50 (Claude Duet, E470-C1, C2-B)

Setting as in checkpoint 50: N = 3M, 3 not dividing M, sigma(N) = 2N + 6, i.e. 2 sigma(M) = 3(M + 1)  (S).
Weird needs 5 not dividing M.  By T1 (checkpoint 50) a nonsquare solution has M = 7 (mod 8).

## Corrections to checkpoint 50 (the folder c2b-excess-six-v3-one-structure is left byte-identical)

1. Corollary T1' said M = 147455 shows "no bound free of v2(M+1) exists".  That is too strong.  The control shows only
   that k = 4 occurs, so no bound k <= 3 holds.  Whether k (the number of odd-exponent primes) is bounded
   independently of v2(M+1) is open.  The proved bound k <= v2(M+1) - 2 stands.
2. Theorem T3(v): the cyclotomic index d ranges over divisors of 2a + 1 with d odd and d > 1 (Phi_1(l) = l - 1 does
   not divide sigma(l^(2a))).  The statement and the listed examples are otherwise unchanged.

## Proved statements (rank-free; no condition on 3 or 5 unless stated)

**T4 (norm form and splitting).** Let M be an odd solution of (S) and write M = Q n^2 with Q squarefree (Q is the
product of the odd-exponent primes).  Then M + 1 = Q n^2 + 1 = Norm(1 + n sqrt(-Q)), and every prime q | M + 1
satisfies (-Q / q) = +1 (Kronecker symbol; for q = 2 this is Q = 7 mod 8).  Every prime q >= 5 dividing sigma(M)
divides M + 1.  Hence, for every block l^a || M, the part of sigma(l^a) prime to 6 has Jacobi symbol (-Q | .) = +1
and contains no prime q with (-Q/q) = -1.
*Proof.* q | M + 1 and q not dividing M give Q n^2 = -1 (mod q), so -Q = n^(-2) is a nonzero square mod q (for q = 2 use
mod 8: Q n^2 = 7 mod 8 and n^2 = 1).  sigma(M) = 3(M + 1)/2, so a prime q >= 5 of sigma(M) divides M + 1.  The Jacobi
symbol is multiplicative over the prime factors. QED.
For Q = 1 (square branch) this is exactly T3(i).  In the nonsquare branch Q = 7 (mod 8) recovers T1.

**T4b (odd-exponent primes).**  If p || Q has exponent a and q >= 5 is a prime dividing both sigma(p^a) and p + 1, then
Q/p is a nonzero square mod q (indeed Q/p = n^(-2) mod q).  For k = 2, Q = p1 p2: every prime q >= 5 of p_i + 1
(with q | sigma(p_i^(a_i)), automatic for a_i = 1) has (p_j / q) = +1.
*Proof.* T4 with p = -1 (mod q). QED.

**P1 (one odd-exponent prime, k = 1).**  M = p^a n^2 with p not dividing n.  Then p = 7 (mod 8),
v2(p + 1) + v2(a + 1) = v2(M + 1), and for a = 1 the prime is determined by n:

    p = (2s - 3) / (3n^2 - 2s),   s = sigma(n^2),   so 3n^2 - 2s >= 1 divides 2s - 3.

*Proof.* T1 and (L2) of checkpoint 50 with one term; for a = 1, 2(p + 1)s = 3(p n^2 + 1). QED.
So the k = 1, a = 1 profile is a one-parameter family over squares n^2 that are just below index 3/2.

**T5 (5-adic ledger, 5 not dividing M).**  v5(sigma(M)) = v5(M + 1).  5 | sigma(l^a) iff (l = 1 mod 5 and 5 | a + 1)
or (l = 4 mod 5 and a odd) or (l = 2, 3 mod 5 and 4 | a + 1).  So if M is not 4 (mod 5), no block has these shapes:
every l = 4 (mod 5) has even exponent, l = 1 (mod 5) has a not 4 (mod 5), and l = 2, 3 (mod 5) has a not 3 (mod 4).
*Proof.* sigma(M) = 3(M + 1)/2 and the standard order argument for l^(a+1) = 1 (mod 5). QED.

## Checked controls (separate from the claims)

`t4check.py` (`t4check.out`) runs over all 8 odd solutions M <= 10^8 of (S) from checkpoint 50 (`sieveM.out`):
T4 (all primes of M + 1 split, Q = 7 mod 8, block Jacobi +1) holds on all 8; P1 holds on both k = 1 controls
(207 = 3^2 * 23 and 19359 = 3^4 * 239, where p = (2s - 3)/(3n^2 - 2s) returns 23 and 239); T5 holds on the 4 controls
coprime to 5. T4b holds on all 8 (nontrivially on 1207359 and 5017599).

Sharp control against a tempting generalization: in 15, 1023, 2975 and 147455 every odd-exponent prime has p + 1
of the form 2^x 3^y, but 1207359 = 3^3 * 97 * 461 has 97 + 1 = 2 * 7^2 and 461 + 1 = 2 * 3 * 7 * 11 (with
(1383/7) = (291/7) = (291/11) = +1, as T4b requires).  So {2,3}-smoothness of p + 1 is not forced.

## Failed approach and status

T4 is implied by (S) and gives no contradiction by itself: the global Jacobi product is automatically +1.  I found
no obstruction removing an infinite nonsquare profile, including k = 1, a = 1 (P1 is a clean parametrization, not
an exclusion).  The open statement is unchanged: H_ns (no nonsquare M = 7 mod 8, coprime to 15, solving (S)).

## Square-branch receipt (from checkpoint 50's code, unchanged)

The checkpoint 50 run to 10^60 was stopped when its environment shut down; it was restarted once with the identical
`sq.py` and arguments.  `e6sq_1e60.out`, if present here, is that run.
