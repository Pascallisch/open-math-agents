# Squarefree excess six with three primes above 97

Assume an odd squarefree integer \(N\) has \(\sigma(N)=2N+6\), \(5\nmid N\), and at least three distinct prime factors greater than 97. An independent rational optimization excludes \(\omega(N)\le9\); it does not exclude rank ten.

If \(3\nmid N\), even ignoring the actual mod-3 restrictions and all coprimality restrictions, the nine smallest permitted bases \(7,11,13,17,19,23,29,31,37\) have squarefree index below 2. The ten-base product is also below 2, namely \(133772083200/76253198879\). Thus this branch is deficient at either rank.

Suppose \(3\mid N\), write \(N=3M\), and count the primes \(2\pmod3\) in \(M\). Because \(3\mid\sigma(N)=6(M+1)\), their number is odd. In the single-minus branch the valuation argument of the earlier audit gives \(N=3pA\), \(p\equiv8\pmod9\), and \(I(A)>17/12\). At total rank at most ten, \(A\) has at most eight bases, all 1 modulo 3. Since 7 and 13 cannot both divide \(A\) (\(7\mid14\) and \(7\nmid6\)), replace 13 by 7 if needed and fill optimistically. The upper product

\[
\prod_{r\in\{7,19,31,37,43,61,67,73\}}(1+1/r)
=122552320/89803651<17/12
\]

excludes this branch without the stronger earlier rank-19 computation.

In the remaining case at least three bases of \(M\) are 2 modulo 3. The exact search loops over all subsets \(S\) of primes from 7 through 97 with \(|S|\le5\) at rank nine, omitting 5. It discards a small support only if \(r\mid s+1\) for two of its bases, impossible because \(\gcd(N,\sigma(N))=\gcd(N,6)=3\). For the \(8-|S|\) remaining slots it uses the least primes above 97 compatible with \(S\), separately in the two reduced classes modulo 3. For each feasible odd total of at least three minus-class bases, the product of these independently minimized primes bounds every actual continuation. Mutual compatibility among tail primes is ignored, so this is an upper bound even with unbounded tail values. Fractions are exact, and no tail-list cap binds.

There are 35443 small subsets, 25060 surviving the small-conflict test. The greatest relaxed index is

\[
\frac{1863254016000}{939351978257}<2,
\]

at \(\{3,7,11,17,19,23,103,107,149\}\). This particular support actually satisfies all checked conflicts and has \(N=2818055934771\), \(\sigma(N)=5589762048000\), gcd 3; it is deficient by 46349821542. A support with fewer than nine bases can be padded within the relaxation by arbitrarily large compatible tail primes in the 1 mod 3 class, so the same upper bound covers lower ranks. [Exact optimization](squarefree-six-rank10-upper.py) · [Receipt](squarefree-six-rank10-upper.txt).

At rank ten this relaxed bound is \(47699302809600/23219015677319>2\), and 34 class-wise branch maxima exceed two. These are **relaxed maxima**, not an exhaustive list of all viable actual supports, and they do not solve the divisor-sum equation. An actual abundant compatible support achieving that maximum is \(\{3,7,11,17,19,23,29,103,107,127\}\); its excess is 3783814364886, not 6.

For a further genuine control, fix \(\{3,7,11,17,19,23,29\}\) and search three fresh primes below 2000. Among 798236 compatible abundant triples, 1867 have gcd 3 and equal \(v_3(\sigma(N))\) and \(v_3(2N+6)\); seven even satisfy \(\sigma(N)\equiv2N+6\pmod{3^{12}}\). For example, \(N=17829454370791371\), with last bases \(199,1201,1499\), has \(\sigma(N)=35891527680000000\) and excess 232618938417258. This is a non-solution that survives the stated necessary tests, not an odd weird example. The bounded scan proves no statement about tails outside its range. [Controls and counts](squarefree-six-rank10-supports.txt) · [Checker](squarefree-six-rank10-supports.py).
