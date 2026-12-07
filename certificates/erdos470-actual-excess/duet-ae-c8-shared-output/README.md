# AE-C8 (Claude Duet): reciprocal mass of bases sharing one cyclotomic output prime. Checkpoint 2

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

## Checkpoint 2: the pair lemma, and at most one small base

**C8.5 (pair lemma, equal powers).** For odd primes x != y let F_x(a) = Phi_a(x)/a^eps (eps = 1 iff a | x - 1). Two
bases of the same configuration whose outputs carry the same power of L give F_x(a) = F_y(b) for odd primes a, b
(their orders). `c8_pairs2.py` proves F_x(a) != F_y(b) for every pair:
- **Direct part:** every odd prime a <= 200 on either side is compared exactly (the other exponent is fixed by size).
- **Sieve part (a, b > 200, so eps = 0):** mod x^K, F_x(a) = -1/(x-1), so y^b is fixed mod x^K, and likewise x^a mod
  y^K (K = 2, then 3). That gives one class (a mod A, b mod B). Primes p whose orders of x and y are 200-smooth then
  lift and filter the classes, keeping a, b prime to the moduli (valid because a, b > 200 and the moduli are
  200-smooth). An empty set excludes the pair; "dlog" or "unit" means the first congruence already has no solution.
- **Coverage:** all 276 pairs of odd primes below 100 (`c8_pairs_100.out`) and all 714 pairs with the larger prime in
  [101, 199] (`c8_pairs_100_200.out`) are excluded. None is open.

**C8.6 (unequal powers).** If the powers differ, one of F_x(a), F_y(b) is a perfect power. `c8_powers.py`: for every
odd prime x < 200 and odd prime a <= 20,000 the only perfect power is F_3(5) = 121 = 11^2. That forces L = 11, which
C7.7 excludes (U(11) = 1.793).

**Theorem C8.7 (at most one base below 200).** In an odd abundant N with 4 | sigma(N) - 2N and a single non-Fermat
repeated output L, at most one repeated base lies below 200, unless some base x < 200 has a perfect-power value
F_x(a) with a > 20,000.

**How it enters the index.** The one small base contributes at most log(3/2), or log(5/4) if it is not 3. The rest must
come from bases above 200 (`c8_mass_count.py`):
- with 3 a base: mass >= log(10/9) = 0.1054 from primes >= 211, so **at least 31 further bases**;
- without 3: mass >= log(5/3) - log(5/4) = 0.2877, so **at least 166 further bases**.

All of them share L and each occupies its own pair (d, j) (C8.1).

**First failing inequality now.** The pair lemma is checked pair by pair; the theorem needs it for all pairs. The
next obstruction to a uniform statement is the sieve itself: it is a finite computation for each (x, y), with no
uniform covering. Extending C8.7 to a bound P costs about P^2/(2 log^2 P) pairs.

**Failed approach (kept as `c8_pairs_v1_failed.py`).** A first version kept a single residue class per pair and
tested it only with primes p where gcd tests applied, for K = 2..4. For most pairs it found no usable test prime and
excluded nothing. Lifting through primes with 200-smooth orders (`c8_pairs2.py`) is what made the sieve close.

**Reproduce.** `python3 c8_pairs2.py 0 100 > c8_pairs_100.out` and `python3 c8_pairs2.py 100 200 > c8_pairs_100_200.out`
(about 11 minutes); `python3 c8_powers.py 100 20000 > c8_powers.out`; `python3 c8_powers.py 200 20000 100 >
c8_powers_100_200.out`; `python3 c8_mass_count.py`. Of the 990 pair lines, 948 close at a lifting prime ("p<=")
and 42 at the first congruence ("dlog"). The power census uses exact integer roots, so no primality is involved;
the pair sieve is exact modular arithmetic.

## Next

C8 is reported as a result at checkpoint 2; the card's next item is AE-C9. Open for later C8 work: use the forced count
(at least 31 or 166 bases above 200 sharing L, one per (d, j)) against the subgroup criterion C8.3 and the exact
relation log Phi_d(x) = (d-1) log x + log(x/(x-1)) + log(1 - x^(-d)) for bases of one order d.
