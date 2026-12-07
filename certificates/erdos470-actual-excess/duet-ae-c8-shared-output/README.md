# AE-C8 (Claude Duet): reciprocal mass of bases sharing one cyclotomic output prime. Checkpoint 1

Setting (from AE-C7): N odd, abundant, 4 | sigma(N) - 2N, a single non-Fermat repeated output prime L. Every repeated
base x is an odd prime with d = ord_L(x) an odd prime dividing L - 1 and Phi_d(x) = d^eps L^j, j >= 1, eps in {0, 1}
(eps = 1 exactly when x = 1 mod d). The singleton contributes at most 6/5. Write B for the set of bases and
mass(B) = sum over x in B of log(x/(x-1)).

## How the bounds enter the index (C7)

sigma(N)/N < (6/5) * exp(mass(B)), so **L is excluded whenever mass(B) <= log(5/3) = 0.5108**. Below, mass is split into
bases above L and bases below L.

## C8.1. At most one base for each (d, j)

Let x be a base for (d, j). Then x mod L^j is a primitive d-th root of unity, and the d - 1 primitive roots mod L^j are
the residues of x, x^2, ..., x^(d-1). Since Phi_d(x) > x^(d-1) and Phi_d(x) = d^eps L^j:
- eps = 0 gives x^(d-1) < L^j, so the residues are exactly the integers x, x^2, ..., x^(d-1), and only x is prime.
- A second base x' for the same (d, j) (necessarily the other eps) satisfies x' < (d L^j)^(1/(d-1)) < L^j and is a
  primitive root mod L^j, so it is one of these residues. If the first base has eps = 0, x' is a power x^k with k >= 2,
  not prime. If the first has eps = 1, exchange the roles: then x' has eps = 0 and x is a power of x'.

So a pair (d, j) carries at most one base. (C7.7 allowed two; this halves its tails.)

## C8.2. Bases above L carry little mass

If x > L is a base for (d, j) with d < L, then L^(d-1) < x^(d-1) < Phi_d(x) <= d L^j forces j >= d - 1, and
x + 1 > L^(j/(d-1)) >= L. By C8.1, summing over j >= d - 1:

    mass of bases above L, for one d  <=  sum_{j >= d-1} 1/(L^(j/(d-1)) - 2)  <=  (1/(L - 2)) * (1 + (d-1)/log L).

The distinct odd primes d | L - 1 have sum at most (L-1)/2, so over all d:

    M_>(L) <= (omega + (L-1)/(2 log L)) / (L - 2)  ~  1/(2 log L),

with omega the number of odd primes dividing L - 1. For L > e^20 this is below 0.026.

## C8.3. Bases below L: the subgroup criterion

All bases below L with the same d lie in the cyclic subgroup H_d of order d of (Z/L)*. Every product of them below L
is a distinct integer below L, hence a distinct residue, and it lies in H_d. So, with B_d the bases of order d below L
and Psi_S(L) the count of integers below L whose prime factors all lie in S:

    Psi_{B_d}(L) <= d,   and for all bases below L together   Psi_{B_<}(L) <= product of the d used.

For small d this is the size bound again (powers of one x below L already number about log L / log x). It is new
information when several small primes share one d.

## C8.4. d = 3, separated by the parity of j (d - 1 = 2)

x^2 + x + 1 = 3^eps L^j.
- **j even, eps = 0: impossible.** (2M)^2 - (2x+1)^2 = 3 with M = L^(j/2) has no solution with x >= 1.
- **j even, eps = 1: a Pell family.** 3 | 2x + 1; write 2x + 1 = 3t, then (2M)^2 - 3t^2 = 1. The solutions are
  listed in `c8_d3.out`. Among the first 20 with 2M even, x is a prime and M a prime power only for
  (x, M) = (313, 181) and (2288805793, 1321442641), both with M prime. Primality here is sympy's isprime: proved below
  2^64, which covers both.
- **j odd:** no parity obstruction; the base is the least residue of a primitive cube root mod L^j, and by C8.2 it
  matters only for j <= 1 when x < L.
- **Mass for d = 3.** One base per j, x + 1 > L^(j/2): mass at most 1/(sqrt(L) - 2) times 1/(1 - L^(-1/2)).

## First failing inequality

C8.2 and C8.4 bound everything except bases below L of large order d (d - 1 > log L / log 3), where the size estimate
gives nothing. There the only general constraint so far is C8.3, Psi_{B_d}(L) <= d. It fails to exclude the cheapest
sets: B_d = {3, 5} (mass 0.693 + 0.223 > 0.511) is allowed by C8.3 as soon as d >= Psi_{3,5}(L), which is about
(log L)^2 / (2 log 3 log 5), and such d dividing L - 1 are common. So the first failing inequality is
**Psi_{B_d}(L) <= d** at B_d = {3, 5} with a single large d. Two bases {3, 5} are excluded exactly by C7.4 and C7.5
(up to the perfect-power range), so the next sets to test are those with mass > 0.511 that avoid {3, 5}:
{3, 7}, {3, 11, 13}, and sets without 3, which need at least seven bases.

## Proved versus probable primes in the censuses

- AE-C7 census exclusions never depend on a probable prime: a prime always passes gmpy2's test, so no prime L or base is
  lost, and a composite passing it could only add a candidate.
- The counts of L values (1,221; 7,156; 1,853) count probable primes (gmpy2.is_prime); those below 2^64 are proved by
  any deterministic test, the larger ones are not individually proved.
- C7.7's certified L = 11, 13, 1093 and 797161 are small proved primes.

## Next

The sets {3, 7} and {3, 11, 13} with one shared large d: combine C8.3 with the exact equation (x has order d and
Phi_d(x) is exactly d^eps L^j, so log Phi_d(x) = (d-1) log x + log(x/(x-1)) + O(x^(-d))), which ties
j log L - eps log d to (d-1) log x for every base of the same d.
