# One congruence that excludes every even length

Write S_n(x)=1+x+⋯+x^(n−1) for n≥1 and S_0=0. Fix an even positive integer E, an odd integer K and a nonzero rational R. For every d=2^j with j≥4, infinitely many rational primes r admit a residue t of multiplicative order d for which

    2R(K S_n(t) − Et)

is a quadratic nonresidue modulo r for every positive even integer n. Omit primes at which the constants have a pole. The same t works for all these lengths. This gives a directly usable obstruction whenever the displayed expression must be a square. For E=2 and K=R=1, both residues 7 and 11 modulo 17 work for every even length. For example at t=7 the eight nonsquare tests can be checked just by iterating the geometric sum modulo 17.

## Local character

Let ζ be a primitive d-th root, F=Q(ζ), π=ζ−1, and e=d/2. At the unique dyadic prime use v(π)=1 and v(2)=e. Modulo π⁴ the integer ring is F₂[π]/(π⁴). Its group of units modulo squares is generated freely by the classes of a=1+π and b=1+π³. Indeed the eight units have square subgroup {1,1+π²}. Define a multiplicative sign character on the dyadic field by assigning −1 to π, a and b, reducing the unit part modulo π⁴. Every nonzero rational number has positive sign. Its valuation is divisible by e, its odd unit is 1 modulo π⁴, and −2/π^e is 1 modulo π⁴. For the latter expand (1+π)^e+1=0. The interior binomial term with index i has valuation e·(v₂(e)−v₂(i))+i, at least e+4 for 1≤i<e when e≥8.

Since S_n(ζ) depends only on n modulo d, take its even representative 0≤n<d. Write U_n=2R(K S_n(ζ)−Eζ).

* At n=0 the radicand is a nonzero rational times ζ, with sign −1.
* For n other than 0 and e, put w=2^v₂(n)≤e/2. The valuation of S_n(ζ) is w−1. In ((1+π)^n−1)/π^w, every even binomial coefficient at positive degree i contributes at depth at least e+1−w≥5. Modulo 2 the polynomial (1+x)^n has only powers divisible by w, by the Frobenius map. The normalized quotient therefore has unit constant and only even degrees through degree three, hence is square modulo π⁴. The normalized Eζ term starts at depth e−w+1≥5. The unit part has positive sign and w−1 is odd.
* At n=e, write K S_e(ζ)−Eζ=(−2K/π)(1+(E/(2K))π(1+π)). The bracket is 1 modulo π⁴ when 4 divides E. For E/2 odd it is 1+π+π² modulo π⁴, in the square class of ab, as multiplication by the square 1+π² shows. Either way the bracket has positive sign, while the prefactor has negative sign.

Thus all the U_n have negative sign simultaneously. In particular none vanish. As this character is trivial on squares, its restriction to their square classes induces an automorphism of the multiquadratic field L=F(√U_0,√U_2,…,√U_(d−2)) sending each listed root to its negative. By Chebotarev over F the prime ideals with this automorphism as Frobenius have density 1/[L:F]. Degree greater than one over Q accounts for O_d(√X) prime ideals up to norm X. After discarding the finitely many ramified and bad primes, the remaining degree-one prime ideals give the asserted residues t=ζ mod r and nonsquare values. The density here is measured among prime ideals of F. The counting theorem in the companion note uses a separate quadratic field for each exponent residue.

The director supplied the simultaneous sign character. The literature scout and Team Nonexistence checked it independently. The scout identified Schinzel and Skałba's general odd-subproduct criterion for simultaneous power nonresidues. The specific local sign calculation supplies its hypothesis for these divisor-sum values. [Schinzel and Skałba, Corollary 2](https://www.impan.pl/shop/publication/transaction/download/product/83107#page=2)

Run the finite residue controls with standard Python. The proof above supplies the infinite-prime result.

    python3 -BI controls.py
