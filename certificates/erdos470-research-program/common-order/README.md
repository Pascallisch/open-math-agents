# A common prime in the exponents of an excess-22 candidate

Suppose an odd number of divisor sum (2N+22) has the form

    N = H T,    H = 3¹³ 5ᵇ,    b = 6 or 12,
    T = ∏ q^(ℓ^j(q)−1).

The bases q are distinct primes greater than 22, ℓ is an odd prime common to all the exponents, and each j(q) is a positive integer. There is no bound on the number or size of the q or on their exponents. **The common prime ℓ cannot itself divide T.** When it is absent, the following lists contain every possible ℓ.

| b | Possible ℓ when ℓ does not divide T |
|---|---|
| 6 | 3, 7, 103, 139991, 254196907 |
| 12 | 3, 7, 11, 839, 2731, 11247367, 33138005591 |

These lists give necessary conditions. A solution of the specified form would be odd weird by the excess-22 divisor criterion. The original existence question remains open. [Excess-22 criterion](../excess22.md)

## Reduction to four possible primes

For q different from ℓ, Fermat's theorem gives q^(ℓʲ−1) ≡ 1 modulo ℓ. Its geometric divisor sum is 0 if q ≡ 1 modulo ℓ, and is 1 otherwise. For q = ℓ its prime power is 0 and its divisor sum is 1 modulo ℓ. Hence σ(T) is either 0 or 1 modulo ℓ. Multiplicativity and the exact excess equation give the following divisibilities.

* When ℓ does not divide T, ℓ divides (2H+22)(2H+22−σ(H)).
* When ℓ divides T, ℓ divides 22(22−σ(H)). In this case ℓ is greater than 22.

Factoring the former product gives the table. In the latter case the two lists are {503, 1719611} for b = 6 and {4462921, 9085019} for b = 12. The supplied programs factor each term separately. The standard-library checker verifies every prime by trial division.

## A quadratic character eliminates each possible base

Here N = 3m², m is odd and 11 does not divide N. Every odd prime r dividing σ(N) is coprime to 33. From σ(N) = 2(3m²+11) we have (3m)² ≡ −33 modulo r. Thus the quadratic character χ(d) = (−33/d) is +1 for every odd positive divisor d of σ(N). On numbers coprime to 132 its value is (−1/d)(d/3)(d/11), by quadratic reciprocity.

If ℓ divides vℓ(N)+1, the value Φℓ(ℓ) = 1+ℓ+⋯+ℓ^(ℓ−1) divides σ(N), provided ℓ divides N itself. For ℓ = 503 and 9085019 the respective residues of this odd value modulo 132 are 73 and 61. Both have character −1.

For ℓ = 1719611, the prime r = 288894649 = 168ℓ+1 divides Φℓ(ℓ). Indeed r is prime by trial division through 16996, ℓ is different from 1 modulo r and ℓ^ℓ ≡ 1 modulo r. Euler's criterion gives (−33)^((r−1)/2) ≡ −1 modulo r. This is an explicit prime forbidden from σ(N).

For ℓ = 4462921, a factor with negative character can be proved without factoring Φℓ(ℓ). The following argument supplies the remaining exclusion and a test applicable to other primes.

### Two integral factors and a negative Pell equation

Let L be a prime congruent to 1 modulo 132. Take a primitive Lth root of unity ζ and the quadratic character ε modulo L. Consider

    F(Z) = ∏ (Z−ε(a)ζᵃ),              1 ≤ a < L.

The automorphism ζ ↦ ζᵗ sends F(Z) to F(ε(t)Z), since its degree is even. The even coefficients are rational algebraic integers. The odd coefficients are trace-zero algebraic integers in the quadratic subfield ℚ(√L) and are therefore integer multiples of √L. Here we used the standard quadratic subfield of the prime cyclotomic field for L ≡ 1 modulo 4. Thus F(Z) = C(Z²)+Z√L D(Z²) with C,D in ℤ[X]. Taking the product with F(−Z) gives ΦL(Z²). This proves the classical Aurifeuillean identity

    ΦL(X) = C(X)² − L X D(X)².

At every real Z the roots of F occur in nonreal conjugate pairs, since ε(−1) = 1. Consequently F(Z) is positive there, and C(1)>0. At X = 1, the equation shows that L divides C(1). Rearranging gives

    |D(1)|² − L (C(1)/L)² = −1.

Thus |D(1)|+(C(1)/L)√L is a positive unit of norm −1 in ℤ[√L]. Reduction modulo 132 with √L mapped to 1 defines a ring homomorphism. It takes units to units, so χ is multiplicative on the images.

The units in ℤ[√L] positive in the chosen real embedding form a cyclic group when a unit greater than 1 exists. To see this directly, there are only finitely many such units in any closed interval [1,B], since their conjugates have absolute value at most 1 there. Dividing by powers of the least unit greater than 1 proves the assertion. If one unit has norm −1, the norm-minus-one units are exactly the odd powers of the generator. Therefore if one positive norm-minus-one unit has image of character −1, all of them do.

For L = 4462921 one integer solution of U²−LV² = −1 has positive coordinates with U ≡ 60 and V ≡ 13 modulo 132. The continued-fraction verifier constructs the full 7588-bit U and 7577-bit V, checks their exact norm, and produces these residues. The independent quadratic-order calculation gives the same residues. The image U+V has residue 73 and χ(73) = −1. At X = L the two positive factors of ΦL(L) are C(L) ± L D(L). One of them is congruent to C(1)+|D(1)| modulo 132. As L ≡ 1 there, this is the image of the norm-minus-one unit just constructed from C,D. Its character is −1, a contradiction.

In fact all four obstructions apply whenever N = 3m² has excess 22, 11 does not divide N, and one of the four primes ℓ divides N with ℓ dividing vℓ(N)+1. The other exponents can be arbitrary in this stronger local statement.

## Reproduction and credit

    python -BI common_order.py
    python -BI pell.py
    gp -qf pell.gp
    gp -qf curves.gp

The first two commands require only Python's standard library. The director replayed the other two with PARI/GP 2.17.2. Team Nonexistence supplied the exponent reduction. The director combined it with Team Existence's two seeds and character test, and independently checked the factorizations. Team Existence found the divisor 288894649. Both teams proposed the Aurifeuillean factorization. Team Existence found the Pell-unit evaluation and Team Nonexistence reproduced it. The director independently derived the polynomial splitting and checked the full integer certificate in Python and PARI. Dot's independent referee review is open.
