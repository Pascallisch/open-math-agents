# Reciprocity between a prime-power block and the complementary kernel

Work in the residual near-triple core equation `2σ(M)=3(M−1)`, `M≡17 mod20`, all prime bases at least 23. Let `p^a||M`, `T=M/p^a`, `Q=σ(p^a)`, and `K` the squarefree kernel of T. The block balance gives `3T=3p+2jQ` with integral j≥1. The new test constrains the complementary kernel, not just the input base and exponent.

## Arbitrary rank and block balance

Take any even h≥2, let `n=(p^h+1)/2`, and suppose a modulo 2h is −1,0 or 1. The corresponding Q is congruent modulo n to 0,1 or 1+p, since the geometric sum over a whole length-2h block factors as `(1+p^h)σ(p^(h−1))`. Thus `3T≡cp+d mod n`, with

| a mod 2h | c | d |
|---|---:|---:|
| −1 | 3 | 0 |
| 0 | 3 | 2j |
| 1 | 3+2j | 2j |

Divide c,d by their gcd g, which is 1 or 3, and put `b=(c/g)p+d/g`, `L=(c/g)^h+(d/g)^h`. Then b is odd, L≡1 mod4, n≡1 mod12, and gcd(b,n)=gcd(b,L) because

    2(c/g)^h n ≡ L mod b

and 2(c/g) is invertible modulo b. When this gcd is 1, quadratic reciprocity gives the exact necessary condition

    Jacobi(K,n) = Jacobi(T,n) = Jacobi(b,n)
                = Jacobi(n,b) = Jacobi(2,b) Jacobi(b,L).

For the second equality use `3T≡g b mod n` and `Jacobi(3,n)=1`. For the final equality the h-th power of c/g has symbol 1 and L≡1 mod4, so L and b can be swapped. The case L=1 uses the usual Jacobi convention. This remains a kernel condition for arbitrary nonsquare T. The coprimality check is essential when passing from T to its squarefree kernel.

In particular every odd a admits the h=2 test, using the +1 row if a≡1 mod4 and the −1 row otherwise. For a dominant even block with 4|a the h=2 test has b=3p+2, L=13. If additionally 8|a then h=4 gives L=97. These conditions complement the earlier dominant exponent classes; they do not assume the rest of the factorization is square.

## A parameter-dependent filter on the dominant sole odd block

If this dominant p^a is the *only* odd exponent block, then T is a square, j=1, p≡53 mod120, and a≡1 mod4. For every even h with 2h|a−1, the preceding result gives b=5p+2, L=5^h+2^h, and Jacobi(2,b)=−1 because p≡5 mod8. Hence

    Jacobi(5p+2,5^h+2^h) is either −1 or 0.

For a nonsingular residue it must be −1. Taking h=2 rules out the 14 positive residue classes modulo 29. Taking h=4 when a≡1 mod8 also rules out the 320 positive classes modulo 641. The possible zero class needs a separate valuation test.

## A higher-modulus test for the zero class

Fix (ℓ,h)=(29,2) or (641,4), and write a=1+2ht. If the Jacobi symbol is zero, then p≡r=−2/5 modulo ℓ. The square condition requires ℓ²|F_t(p), where

    F_t(x)=3x+2(1+x+⋯+x^(1+2ht)).
 
Since r^h≡−1 mod ℓ and r≠1 mod ℓ, the value at r modulo ℓ² depends only on t modulo ℓ. This follows from

    F_t(x) = 5x+2 + 2x² (x^(2ht)−1)/(x−1)

at x congruent to r and x^(2hℓ)≡1 mod ℓ² there. The derivative modulo ℓ is `5+4ht r/(r−1)`. The exact lift condition is consequently
 
    F_t(r)/ℓ + u (5+4ht r/(r−1)) ≡ 0 mod ℓ,
    where p ≡ r+ℓu mod ℓ².

| ℓ | r | zero derivative t modulo ℓ | F_t(r)/ℓ at that t modulo ℓ |
|---:|---:|---:|---:|
| 29 | 17 | 25 | 22 |
| 641 | 256 | 59 | 621 |

In each zero derivative class there is *no* lift. At any other t the necessary congruence allows just one lift. This does not prove that such a lift yields a square or solves the divisor-sum equation. The [exact replay](check-block-reciprocity.py) independently uses binary Jacobi symbols, Euler signs, literal geometric sums, and complete linear lift permutations modulo each prime.  

The literature scout independently audited normalization and character reciprocity, and reproduced both singular valuation rows by a separate geometric-sum calculation. The linear expression 5p+2 is a residue modulo n only, not a square identity over the integers. Only the quadratic-modulus lift above is claimed on zero classes.
