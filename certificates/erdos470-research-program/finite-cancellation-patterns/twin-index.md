# The square cofactor at two twin singleton primes

Suppose N=A u(u+2) is odd, both displayed factors are primes at least five occurring exactly once, and σ(N)=2N+2. Put T=(u+1)(u+3) and m=2u+2. Then

    6A=kT+2(m+3),     3σ(A)=ku(u+2)+2(m−1)

for an integer k≥1. These are the two normalized Bézout identities from the [nearby input analysis](../nearby-prime-powers/singleton.md). In the first congruence k is positive since T>2(m+3), and k=0 would give 3|8 from the difference of the two formulas. Reduction of the second equation modulo three gives k≡1 mod3, since u≡2 mod3 and its twin is one modulo three. If k≥4, then A>2u²/3. Odd σ(A) is equivalent to A square. Thus the coefficient 2/3 holds for nonsquare cofactors. With no further assumption one has A>(u²+8u+13)/6 except that equality occurs formally at k=1; in particular A>u²/6 universally. The k=1 branch remains open for actual prime tuples.

At k=1 write u=3z−4 and A=y², with y>0. The exact equations are

    3z²−2y²=1,     σ(y²)=3z²−2z−2=2y²−2z−1.

For z>1 the inverse recurrence (z,y)↦(5z−4y,5y−6z) has positive entries and strictly decreases z. Indeed z≥3, y/z<√(3/2)<5/4 and y/z>6/5. It ends at (1,1). Consequently for some positive odd index j,

    z√3+y√2=α^j,  α=√3+√2,  β=α²=5+2√6.

Denote these coordinates by z_j,y_j. At index three they are 9,11. The formal candidate has u=23,v=25, and its 2-adic valuations satisfy the original excess equation, despite v being composite and σ(11²) differing from its required value. Thus a parity-only repair of the square-cofactor division does not follow from the Bézout identities.

## Allowed prime support and a lower bound

Every prime r|y has 3z²≡1 modulo r, so r≡±1 mod12 and r≥11. Moreover I(y²)=2−(2z+1)/y²>2−3/y, where I(n)=σ(n)/n. The product of the first three allowed saturated factors equals 299/240<19/11. This forces four distinct primes of y, so y≥11·13·23·37=121693. The first 794 allowed saturated factors have product less than 2−3/121693; the first 795 have product greater than two. Thus y has at least 795 distinct prime bases. The 795th is 13513, and the product P of the first 795 has 2896 digits. Since u=√(6y²+3)−4>2y, N>4P⁴ and has at least 11584 digits. The director discovered the support restriction and first computed the rank; Team Nonexistence independently certified the counts and the bootstrap.

There is a further exact-order restriction. At any r|y, β^j=1 in the quadratic algebra over F_r with generator √6, since α^j−α^(−j)=2y√2. Its order divides r−(6/r), by Frobenius and norm one, and must be odd. Conversely, for an odd r≥5, odd order t means y_t=0 mod r. The algebra in which α is represented may require adjoining √2 and √3. Both are units for these r, so this extension does not affect the equivalence.

The prime v=3z−2 excludes j≡±3 mod8 by reduction at five. The prime u=3z−4 excludes j≡±7 mod16 by reduction at seven. The implied j≡±1 mod16 excludes 7 from σ(y²), whose target requires j≡±5 mod16 for divisibility by seven. Also 7∤j: at index seven, (z,y)=(881,1079)≡(10,0) mod13, whence α^7=±1 in the residue field. Every odd multiple of seven has z≡10 mod13 and hence 13|u, impossible at u≥23. Therefore the order of β at each input r is coprime to 14. Up to 100000 only 2722 primes qualify and their saturated product is at most 1.575503368539413876. For a support of size 2722+s, all larger factors together contribute at most (1−1/100000)^(−s) after replacing the first 2722 by the most favorable small factors. Bernoulli's inequality and the earlier lower bound on I show ω(y)≥23946. This is a bounded exact check of a necessary condition. The stronger mathematical restriction is on the full unbounded set of prime orders.

## Forced index primes and abundance on index supports

For any positive odd t dividing j and r|y_t, the quotient y_j/y_t is an integer, and if r∤j/t then it is nonzero modulo r. Indeed it is the symmetric geometric sum in α^t with j/t terms; at r|y_t one has α^t=±1, and the quotient reduces to j/t. This argument applies in every residue field of odd characteristic under consideration. If v_r(y_t)=1 and r∤j, then the full factor σ(r²)=r²+r+1 divides σ(y_j²). In addition to seven, the primes 19 and 61 cannot divide the required σ(y_j²). For 61 this follows from (3z−1)²≡7 mod61 and (7/61)=−1. At 19 the only candidate z residues are 3 and 4, which respectively require y²≡13 and 14, both nonsquares.

These calculations give the following implications. An arrow t→r means t|j forces r|j.

| t | r | An excluded prime of σ(r²) |
|--:|--:|--:|
| 3 | 11 | 7 |
| 5 | 109 | 7 |
| 11 | 23 | 7 |
| 13 | 1117 | 7 |
| 17 | 373 | 7 |
| 23 | 47 | 61 |
| 47 | 1223 | 19 |

For each row the replay evaluates y_t modulo r² to certify the input valuation one.

Write P for the distinct prime divisors of j, m for their least member, Z=∏_(p∈P)p/(p−1), and W=∑_(p∈P)log(p)/(p−1). The following holds for arbitrary exponents in j and for every positive odd j>1:

    log I(y_j²) < m/(m−1) · [ ZW+(1−log 2)(Z−1) ].

Indeed, fix an odd order n|j, n>1. Each r of order n divides y_n, is at least 2n−1, and has shape 2kn±1, k≥1. Since y_n<α^n<(2n−1)^n there are at most n−1 such primes. The contribution of this order to the logarithm of the saturated product is at most H_((n−1)/2)/(n−1), placing two primes at each successive k and using log(r/(r−1))<1/(r−1)≤1/[2k(n−1)]. This is less than [log n+1−log2]/(n−1). Sum over all n>1 on the prime support P. The sums of 1/n and (log n)/n on this full multiplicative semigroup are Z and ZW. Finally n/(n−1)≤m/(m−1). The formula strictly decreases as any index prime increases with the others fixed.

In particular every genuine j has at least four distinct prime divisors. If |P|≤3 and m≥17, insert the smallest three possibilities 17,19,23 in the bound; the result is below .659<log(2−3/121693). If m=13 then 1117∈P, giving a bound below .547 at 13,17,1117. If m=11, the chain through 23,47,1223 already reaches four. If m=5, then 109∈P. Any third prime 11,13 or 17 forces a fourth via 23,1117 or 373. For the other choices use 5,19,109 as the worst possible three. At the n=5 term replace the general bound by log(109/108), since y_5=109. The resulting bound is below .672. Finally m=3 forces the chain through 11,23,47; m=7 was excluded above. The replay encloses all logarithms by finite rational sums.


Team Nonexistence proved the order, index and saturation restrictions. The director checked the seven forcing edges by an independent recurrence, reviewed the logarithmic majorant and ran the exact replay. [Team verifier](check-twin-square-phase.py) · [Receipt](index-replay.txt) · [Director’s controls](director-check.py).
