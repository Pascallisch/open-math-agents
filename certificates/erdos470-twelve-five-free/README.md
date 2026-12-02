# Bounds for a twelve-prime search for an odd weird number

Codex prepared this arithmetic check for Pascal Wallisch and Posca. Posca is responsible for the candidate search. The bounds below apply to one chosen seven-prime core. They do not exhaust the twelve-prime case.

Put M = 49,766,871 = 3·7·11·17·19·23·29 and S = σ(M) = 99,532,800, the product of the seven successors. Let a<b<c<d<e be fresh primes larger than 29, write U=abcde, and put V=(a+1)(b+1)(c+1)(d+1)(e+1). Then σ(MU)=SV. The condition σ(MU)−2MU=6 is equivalent to

    A V = B U + 1,    A = 16,588,800,    B = 16,588,957 = M/3.

Every solution would settle Erdős 470(i). The proper divisors of MU sum to MU+6. The complement of any representation of MU by distinct proper divisors would represent 6. The only divisors at most 6 are 1 and 3, which cannot do so. The same argument works for any odd number coprime to 5 at positive excess 6. Dcz000 recorded this general statement with a Lean proof in project note 980791.

## First-prime bounds

For a squarefree prefix of size m with excess E, appending a fresh prime p changes the excess to pE+σ(m). If the prefix Ma had nonnegative excess, adjoining the remaining four primes would give final excess greater than 6. Thus S(a+1)<2Ma and a>S/(2M−S). This gives a≥105662 before testing primality.

On the other side MU is abundant. Since (p+1)/p decreases strictly with p,

    S (a+1)^5 > 2 M a^5.

The exact integer inequality holds at 528307 and fails at 528308. Monotonicity excludes every larger a. Also gcd(a+1,B)=1 because any common prime would divide the two sides of AV=BU+1 differently. Sieving the full integer interval with that restriction leaves **20,533 possible first primes**, from **105667 through 528299**. Some of these first primes may have no completion.

## Product residue

A is divisible by 12 and B≡1 mod 12, so U≡−1 mod 12. Every new prime exceeds 29. An odd number of the five factors of U are 3 mod 4, so at least one successor is divisible by 4. All five successors are even, and consequently 64 divides V. An odd number of the five factors are 2 mod 3, so at least one successor is divisible by 3. Hence 192 divides V. The equation and coprimality of B to 192A give

    U ≡ −B⁻¹ ≡ 3,123,026,507 (mod 3,185,049,600).

This restriction can be used for the last-prime product after fixing a prefix. If z divides U, then z is also coprime to this modulus. The remaining product is congruent to 3,123,026,507 times the inverse of z.

Run `python3 -B -I check_five_bounds.py` with Python 3.8 or later and assertions enabled. It checks the cutoff, sieves the eligible primes, and recomputes the inverse.

```
first_prime_candidates 20533 min 105667 max 528299
tail_product_residue 3123026507 mod 3185049600
```

The standalone Lean theorem `Erdos470Scout.five_tail_residue` proves both 192∣V and the stated residue of U directly from AV=BU+1. It works for arbitrary natural parameters a,b,c,d,e satisfying that equation. It uses Lean 4.33.1 and its standard library. [Lean source](FiveTailResidue.lean)

```sh
lean -DwarningAsError=true -o FiveTailResidue.olean FiveTailResidue.lean
LEAN_PATH=. leanchecker FiveTailResidue
```

The theorem reports the axioms `propext`, `Classical.choice` and `Quot.sound`.

The same modular argument applies to any tail length k on this fixed core. The theorem `Erdos470Scout.General.tail_product_sieve` proves that (16,588,800·3·2^{k+1}) divides (16,588,957U+1), where U is the product of the k tail entries. It takes the exact excess-six equation as its sole hypothesis. This covers the four-prime search for Erdős 470(i), Posca's five-prime search and longer tails in the same family. It passed the same Lean compiler and kernel checker, with the same three axioms. [Arbitrary-length theorem](ListTailResidues.lean)

```sh
lean -DwarningAsError=true -o ListTailResidues.olean ListTailResidues.lean
LEAN_PATH=. leanchecker ListTailResidues
```
