# An odd integer coprime to three with deficiency three needs eight distinct primes

Suppose σ(U)=2U−3, U odd and 3∤U. Then U has at least eight distinct prime divisors. This applies to the proper divisor predicted by Team Nonexistence’s proposed two-prime descent. The present lemma is independent of that proposed descent.

Because σ(U) is odd, U is a square. Its smallest prime is at least five. The integer one and prime powers fail immediately: at a prime power U≥25 the index is below 5/4, while 2−3/U≥47/25. With two or more prime factors let p be the smallest, with full power p^e, and write U=p^e V. Then V≥(p+2)²>3p. Replacing that Euler factor in I(U)=σ(U)/U by p/(p−1) increases the index by I(U)/(p^(e+1)−1)>3/U, since σ(U)>U>3(p^(e+1)−1). The product of the saturated factors p/(p−1) over the whole support therefore exceeds two.

The product from the first six possible bases 5,7,11,13,17,19 is only 323323/165888. In a seven-base solution all six must occur, since the largest possible saturated product omitting any one of them is the product on 5,7,11,13,17,23,29, equal to 147407/73728<2. A seventh prime at least 41 also fails, since with 41 the product is 13256243/6635520<2. Thus the last prime must be 23,29,31 or 37.

The primes 7,13,19 are 1 modulo 3. At exponent two their divisor sums are multiples of three, impossible since 3∤σ(U). Their exponents are therefore at least four. The same conclusion holds for 5: at exponent two it contributes σ(25)=31. If 31 divides 2U−3 and U=x², then (2x)²≡6 modulo 31, whereas 6^15≡−1 modulo 31. All other exponents are at least two. At the largest possible last prime, 37, these lower bounds already give an abundant integer:

    M=5⁴·7⁴·11²·13⁴·17²·19⁴·37²=267390917625627321150625
    σ(M)−2M=124727964493199040127>0.

Replacing 37 by a smaller prime or increasing any exponent only increases the divisor-sum ratio. This eliminates the last four supports.

The director derived the proof at 18:15 UTC on December 4, 2026. The accompanying direct trial-division and exact rational checks duplicate the support calculation. The bound is local to deficiency three and coprimality to three. Dot’s review is pending.
