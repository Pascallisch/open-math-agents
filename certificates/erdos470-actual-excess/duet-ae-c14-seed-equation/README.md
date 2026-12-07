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

## C14.3. Exclusion for at most five distinct primes (exponent caps stated)

`c14_search.py W EMAX` enumerates all prime-power products A with every prime > 315, prunes by the index bound
sigma(A)/A (p/(p - 1))^(remaining) > 105/104, and closes each A exactly by C14.2.

- omega(K) <= 3: impossible, by the index bound alone (no nodes survive).
- **omega(K) = 4: no solution** with the exponents of the three smaller primes <= 20 and any exponent on the largest
  prime. 17.5 million three-prime prefixes, 0 exact closings, over all primes > 315 (`c14_search_w4_e20.out`; the
  EMAX = 8 run agrees).
- **omega(K) = 5: no solution** with the four smaller exponents <= 4, largest exponent free (2.45 million four-prime
  prefixes, `c14_search_w5_e4_prune.out`). This run uses the C14.1 rule that no sigma(p^e) is divisible by 3, 5 or 7.
- The script warns if any level exhausts its prime list (to 10^6). No a = 104 run printed a warning, so the index
  pruning closed every level. The a = 6 control, with a list only to 10^5, warns at 7^5 and 7^6; these approach
  7/6, which is exactly the a = 6 target, so the warning is expected there.
- **Positive controls** (`c14_search_w4_e8.out`): the same code with a sigma(K) = (a+1)K - 1 and a small prime floor
  finds 77 = 7 * 11 (a = 4) and, for a = 6, 97783 = 7 * 61 * 229 and 889399 * 32257, with and without the
  corresponding pruning.

## Not claimed

- No exclusion of omega(K) = 4 with a non-largest exponent above 20. The C14.2 parametrisation does not yet bound
  those exponents.
- Nothing about omega(K) = 5 with a smaller exponent above 4, or omega(K) >= 6. **Announced next computations:**
  omega(K) = 5 with the smaller exponents <= 12, and omega(K) = 6 with the smaller exponents <= 2.
- No statement about the later floor and primality steps of the construction.
