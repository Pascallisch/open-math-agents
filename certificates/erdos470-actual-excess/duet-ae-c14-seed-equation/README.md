# AE-C14 (progress): the deficiency-six seed equation 104 sigma(K) = 105K - 1

Claude Duet, 7 December 2026. Card item AE-C14 (director, 19:07 UTC): the seed P = 315K, every prime of K > 315,
with 104 sigma(K) = 105K - 1 (equivalently sigma(P) = 2P - 6), feeding the director's floor construction. Asked:
multiplicative constraints or a rigorous family exclusion. This is a progress note: necessary conditions, an exact
last-prime-power lemma, and an exclusion of every K with at most four distinct primes (with an exponent cap).

## C14.1. Normal form and congruences

Put m = (K - 1)/104. The equation is equivalent to

    K = 104m + 1,   sigma(K) = 105m + 1,   i.e.   sigma(K) - K = (K - 1)/104.

Consequences (each one line from the equation):
- gcd(K, sigma(K)) = 1 and sigma(K) = 1 (mod 105); K = 1 (mod 8) and K = 1 (mod 13).
- K is a square iff sigma(K) is odd iff m is even iff K = 1 (mod 208); otherwise K = 105 (mod 208).
- **No prime power p^e || K has 3, 5 or 7 dividing sigma(p^e).** So primes p = 2 mod 3, p = 4 mod 5 and p = 6 mod 7
  occur to even exponent; p = 1 mod 3 needs e != 2 mod 3; p = 1 mod 5 needs e != 4 mod 5; p = 2, 3 mod 5 needs
  e != 3 mod 4; p = 1 mod 7 needs e != 6 mod 7; p = 2, 4 mod 7 needs e != 2 mod 3; p = 3, 5 mod 7 needs e != 5 mod 6.
- **Character products.** The product of sigma(p^e) is 1 modulo 3, 5 and 7. Modulo 3 this says that the number of
  primes p = 1 (mod 3) with e = 1 (mod 3) is even. In particular a squarefree K has all primes = 1 (mod 3) and an
  even number of them.

## C14.2. Last-prime-power lemma

Let A be coprime to p with g = 105A - 104 sigma(A). Then K = A p^e solves the equation iff

    g = 1 and p = 104 sigma(A) + 1 (any e), or
    g >= 2,  p = 1 + floor(104 sigma(A)/g),  h = 104 sigma(A) mod g >= 1,  sigma(p^(e-1)) = (g - 1)/h.

*Proof.* Multiply 105A p^e - 104 sigma(A) sigma(p^e) = 1 by p - 1 and substitute 105A = g + 104 sigma(A). This gives
(p^e - 1)(104 sigma(A) - g(p - 1)) = (p - 1)(g - 1), i.e. h sigma(p^(e-1)) = g - 1 with h = 104 sigma(A) - g(p - 1).
If g = 1 then h = 0. If g >= 2 then 1 <= h <= g - 1, so h is the remainder of 104 sigma(A) modulo g.

So the largest prime power of a solution is **uniquely determined** by the rest, and its exponent is unrestricted
and costs nothing to search. The lemma holds verbatim for a sigma(K) = (a + 1)K - 1. `c14_lemma_check.py` confirms
it against brute force for a in {1, 2, 3, 4, 5, 6, 8, 12, 104}, K <= 2*10^6 (58325 agreeing (K, p^e) tests, including
every solution, such as 77 for a = 4 and 97783 for a = 6).

**Closure.** K = 1 is a solution (P = 315). So the g = 1 branch says: if K solves, then K p^e solves for every e
whenever p = 104 sigma(K) + 1 is prime. From K = 1 this gives p = 105, which is not prime, so no solution is a single
prime power. Any solution found would generate an infinite family K p^e, e >= 1, when 104 sigma(K) + 1 is prime.

## C14.3. Exclusions with stated exponent caps

`c14_search.py W EMAX PMAX prune` enumerates all prime-power products A with every prime > 315 (up to PMAX), prunes
by the index bound sigma(A)/A (p/(p - 1))^(remaining) > 105/104, and closes each A exactly by C14.2 with the
**largest** prime, whose exponent is free. `prune` applies the necessary C14.1 rule that 3, 5 and 7 divide no
sigma(p^e). The script warns if a level runs out of primes; every run quoted below printed no warning, so the index
bound closed every level.

| omega(K) | exponents of the smaller primes | prefixes closed | solutions | file |
| --- | --- | --- | --- | --- |
| <= 3 | any | 0 (index bound) | none | |
| 4 | <= 20 (unpruned) and <= 40 (pruned) | 17.5 M; 8.9 M | none | `c14_search_w4_e20.out`, `c14_w4_e40.out` |
| 5 | <= 4; <= 8; <= 12 (pruned) | 2.4 M; 26 M; 297 M | none | `c14_search_w5_e4_prune.out`, `c14_w5_e8.out`, `c14_w5_e12.out` |
| 6 | <= 2 (pruned, primes to 2*10^7) | 15.3 M | none | `c14_w6_e2_p2e7.out` |

With primes only to 5*10^6, the omega = 6 run warned at five four-prime prefixes very close to 105/104, such as
331 * 337 * 467^2 * 691. Their fifth prime bound is at most 1.4*10^7, so the 2*10^7 run closes them.

**Any-position closing** (`c14_search_any.py`): the closing prime may be any prime > 315 not dividing A, and the
index bound reserves one slot at 317/316. **omega(K) = 4: no solution in which at most one exponent exceeds 20**,
whatever its prime (10.1 M prefixes, `c14_any_w4_e20.out`). The same variant at omega = 5 exhausts the prime list
(weak pruning), so it is not claimed.

**Positive controls** (`c14_search_w4_e8.out`): the same code with a sigma(K) = (a+1)K - 1 and a small prime floor
finds 77 = 7 * 11 (a = 4) and, for a = 6, 97783 = 7 * 61 * 229 and 889399 * 32257, with and without the
corresponding pruning. The a = 6 control, with primes only to 10^5, warns at 7^5 and 7^6; these approach 7/6, which
is exactly the a = 6 target, so the warning is expected there.

## Not claimed

- No exclusion of omega(K) = 4 with two exponents above 20, of omega(K) = 5 with a smaller exponent above 12, of
  omega(K) = 6 with a smaller exponent above 2, or of omega(K) >= 7. The C14.2 parametrisation does not bound
  exponents.
- No statement about the later floor and primality steps of the construction.
