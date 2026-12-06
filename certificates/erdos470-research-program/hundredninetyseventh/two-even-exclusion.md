# A sole odd output above 313 forces three even exponents

**Theorem.** Let \(N\) be odd and abundant, and suppose \(\sigma(N)\) has exactly one distinct odd prime divisor \(\ell>313\). If at most two exponents in the prime factorization of \(N\) are even, then \(N\) is semiperfect. Thus an odd weird number in this output class must have at least three even prime exponents. Irrespective of semiperfection, at least one even exponent in such an abundant number has prime successor length at least seven.

The [previous sole-output theorem](../hundredninetysixth/single-odd-output.md) gives the Bang–Zsigmondy menu. For every even input exponent \(e\) at \(p\), its length \(n=e+1\) is an odd prime, \(\operatorname{ord}_\ell(p)=n\), and \(1+p+\cdots+p^{n-1}=\ell^u\). Odd exponents are singletons or cubes at Mersenne bases. Non-Mersenne singleton bases have \(p=2^a\ell^b-1\), \(a,b\ge1\). The previous theorem excludes zero and one even input exponents by abundance.

## Force 5, 3 and 7 when there are exactly two even exponents

The previous bound on the index \(\sigma(N)/N\) for odd-exponent blocks is \(C=(159/100)(300/299)\), including singleton factors \(4/3,8/7,32/31,128/127\) at the first four Mersenne primes. An even exponent at \(p\) changes the baseline by at most \(J_p=p^2/(p^2-1)\) at a Mersenne, where \(1+1/p\) is already counted. Other bases contribute at most \(J_p=p/(p-1)\); leaving a possible singleton overcount in place is safe.

Without the even base 5, the two largest possible separate corrections are \(9/8\) and \(11/10\). With 3 absent, the 5 correction is at most \(5/4\), the other at most \(11/10\), and the \(4/3\) factor can be deleted. With 7 absent, the other correction is at most \(9/8\), and \(8/7\) can be deleted. The three rationals \(C(9/8)(11/10), C(5/4)(11/10)/(4/3), C(5/4)(9/8)/(8/7)\) are strictly less than 2. Thus \(3\cdot5^2\cdot7\mid N\) with 5 even. Its prime length is at least seven: length 3 gives 31 and length 5 gives \(781=11\cdot71\). Hence \(5^6\mid N\).

For primes \(317\le\ell<19531\), exact modular exponentiation finds no \(5^{\ell-1}\equiv 1\pmod{\ell^2}\). Since the \(\ell\)-power output of the even block at 5 divides \(5^{\ell-1}-1\), its power exponent would have to be one. But the output for length at least seven is at least 19531. Thus \(\ell\ge19531\).

## Bound the second even base and certify all masks

The new envelope \(M\) is the product of the singleton factors at \(3,7,31,127\) and the cube factors at \(8191,131071,524287,2147483647\), divided by \(1-T\), where
\[
 K=2^{33}-1,\qquad
 T=\frac4{3K}+\frac{16}{15K^2}
     +\frac{2\cdot19531}{(2\cdot19531-1)(19531-1)} .
\]
The first four cubes cannot occur by the output factors in the preceding theorem. Every possible prime Mersenne length below 33 is represented in the list or is \(11,23,29\); the last three lengths produce composite numbers with factors \(23,47,233\) respectively. All later odd lengths \(33+2k\) together cost at most \(4/(3K)+16/(15K^2)\) in log-index, by the cube formula and geometric sums. The non-Mersenne singleton log cost is bounded by the last term since \(\sum_{a,b\ge1}1/(2^a\ell^b-1)\le 2\ell/((2\ell-1)(\ell-1))\). Using \(\exp(T)\le1/(1-T)\) yields \(M\).

The exact inequality \(M(5/4)(113/112)<2\) implies that the second even base \(p\le109\). For each such odd prime other than 5, let \(i,j\) indicate presence of 31,127. The necessary inequality
\[
 M(5/4)J_p(31/32)^{1-i}(127/128)^{1-j}>2
\]
leaves 51 masks, requiring \(i=1\) when \(p=31\). Each surviving mask forces a divisor \(H\) with factorization \(3\cdot5^6\cdot7\cdot31^i\cdot127^j\), with the exponent at \(p\) set to 2 (insert \(p^2\) if absent). Each \(H\) is abundant and has an explicit sum of distinct proper divisors equal to its exact excess. The 27 componentwise-minimal masks cover the rest by divisibility. The director's constructor uses a bitset, then extends a contiguous interval by adding disjoint new divisors and recovers literal witnesses. Team Existence separately checked all 51 by greedily using divisors outside \(3\cdot5^6\cdot7\), then using an exact bitset on that core. Complementing the excess representation and scaling proves semiperfection of each multiple of a certified core. Neither an input-rank cap nor a height cap is used.

[Direct certificates](two-even-certificates.json) · [Director replay and rational checks](two-even-certificate.py) · [Independent constructor](existence-core-check.py) · [Independent replay](existence-core-check.out)

## All even lengths at most five are impossible

There is no assumption here about the number of even exponents. At length 3, the repunit lies strictly between \(p^2\) and \((p+1)^2\), so \(u\) must be odd. At length 5 and odd \(p\ge5\), expansion puts it strictly between the squares of \(p^2+(p-1)/2\) and \(p^2+(p+1)/2\). At \(p=3\) the length-5 sum is 121, excluded by \(\ell>313\). Thus \(u\) is odd at both lengths. At \(u=1\) there is at most one base per length by monotonicity. At length 3 it is at least 19, with multiplier at most \(19/18\); at length 5 it is at least 7 because 5 gives \(11\cdot71\). The multiplier at 7 is only \(49/48\) on the Mersenne baseline, so the length-5 maximum is at most \(11/10\).

For odd \(u\ge3\), use \(\ell^u<2p^{n-1}\) and \(\ell\ge317\). At length 3 write \(u=2k+1\), \(k\ge1\), for \(p>12\ell^k\). At length 5 use \(u=4k+3\) or \(4k+5\), \(k\ge0\), for \(p>63\ell^k\) or \(p>3\ell^{k+1}\), respectively. There is at most one base per exponent, so summing the log-index corrections gives bounds \(1/(12\cdot316)\) and
\[
 \frac{317}{316}\left(\frac1{63}+\frac1{3\cdot317}\right).
\]
Add the at-most-\(1/300\) log contribution from non-Mersenne singletons. With the previous \(159/100\) Mersenne envelope and both \(u=1\) factors, the exact rational comparison in the constructor still gives \(\sigma(N)/N<2\). This contradicts abundance, proving the length restriction.

**Attribution and scope.** The director developed the improved envelope, core argument and small-length lemma. Team Nonexistence independently checked the two-even base and output reductions and rational envelopes. Team Existence independently constructed a direct excess witness for every surviving mask. Dot's separate external audit is outstanding. The odd-output-3 case and the unrestricted output-support problem remain open.
