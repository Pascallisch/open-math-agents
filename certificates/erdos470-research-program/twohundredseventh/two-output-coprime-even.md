# Two large outputs with coprime odd lengths: the entire two-even lane closes

**Theorem.** Let \(N\) be an odd weird number whose divisor sum has exactly two distinct odd prime factors \(\ell_1<\ell_2\), both greater than 313. Suppose \(\gcd(\ell_1-1,\ell_2-1)\) is a power of two. Then at least **three** input exponents are even. If additionally \(\ell_1\nmid\ell_2-1\) or \(\ell_1>50000\), then at least **32** input exponents are even, including at least 30 at bases at least 100003. Neither assertion bounds the total input rank, input height or even block exponents. Numbers with two outputs not satisfying the gcd condition, or with arbitrary output sets, are not covered.

## Odd-exponent abundance envelope

For an odd input exponent, the even successor \(n=e+1\) must be a power of two. Otherwise for a prime \(q\) odd dividing \(n\), the two distinct primitive orders \(q,2q\) need both odd outputs, so \(q\mid\gcd(\ell_1-1,\ell_2-1)\). Bang–Zsigmondy applies to odd input bases and to both these orders; its exceptions do not occur. At 3, 7, 31 and 127, \(p^2+1\) has a prime factor 5 or 13, so those four bases can be included only as singletons among odd-exponent inputs. Other possible Mersenne prime bases have \(p=2^a-1\) with \(a\ge13\) odd (11 gives composite 2047). Their saturated reciprocal correction sum is bounded by
\[
 T_M=4/[3(2^{13}-2)].
\]
Indeed \(1/(2^a-2)\le(1-2^{-12})^{-1}2^{-a}\) for \(a\ge13\), and sum the odd-index geometric tail. For a non-Mersenne odd block, \(p+1=2^a\ell_1^b\ell_2^c\) with \(a\ge1,\ b+c\ge1\). If \(L,R\) are respective lower bounds on the two output primes in either order, put \(u=\min(L,R)\). The corresponding reciprocal correction sum is at most
\[
 T_N(L,R)=\frac{u}{u-1}
 \left(\frac L{L-1}\frac R{R-1}-1\right).
\]
Here \(p+1\ge2u\), so \(1/(p-1)\le [u/(u-1)]/(p+1)\), and all geometric sums run over a superset, including composites. The resulting index bound at small singleton mask \(S\subseteq\{3,7,31,127\}\) is \(\prod_{p\in S}(1+1/p)/(1-T_M-T_N)\); the product follows by bounding a product of \(1+x_i\) by \(1/(1-\sum x_i)\).

For unrestricted \(S\) and \(L=317,R=331\) the bound is
\(B=33689350176768/21114691136675\). Treat an even block on one of these four bases as replacing its included singleton; its additional cost is at most \(p^2/(p^2-1)\). At other even bases the factor is at most \(p/(p-1)\). In particular \(B(5/4)<2\), excluding abundance with at most one even block. With exactly two and without even base 5 the maximum is \(B(9/8)(11/10)<2\). Thus one even base is 5 and the other is \(p<2/(2-(5/4)B)<359\), hence \(p\le353\).

## The two even blocks, and a stronger pointwise range

Every even block has odd successor length. If it were composite, two distinct divisors at least 3 of the length would share an odd prime, again forcing the two primitive output orders to contradict the gcd condition. Therefore the successor is an odd prime \(m\). A nonprimitive factor of \(R_m(p)\) can only be \(m\), occurring to valuation one when \(p\equiv1\bmod m\). A mixed block must then have \(m=\ell_1\) (its primitive output exceeds \(m\)). This cannot happen at any odd base \(p\le353\), since \(p\equiv1\bmod\ell_1\) implies \(p\ge2\ell_1+1\ge635\). The both-primitive mixed case is impossible because a common odd \(m\) would divide the decremented-output gcd.

Thus the two blocks are pure prime powers. The [positive-base Nagell–Ljunggren lemma and small-base Goormaghtigh theorem used previously](../twohundredsecond/duet-repunit-corrected.md) make these **prime** repunits with **distinct** outputs, since both bases are at most \(10^5\). The known positive perfect-power exceptions do not apply here. The base-5 length is at least 7 since \(R_3(5)=31\) and \(R_5(5)=781\) are inadmissible. Its index exponent is at least 6 and its output at least 19531. Its output minus 1 is divisible by 3 and by 5, via \(R_m(5)-1=5R_{m-1}(5)\) and the even length \(m-1\). These primes therefore do not divide the other output minus 1. The second base cannot be 3 or be \(2\bmod3\) or \(4\bmod5\), because \(R_m(p)-1=pR_{m-1}(p)\). Hence \(p\equiv1\bmod3\), and length 3 would give a composite multiple of 3. Its output is at least \(R_5(p)\) and its exponent at least 4.

For \(p\ge113\), already the relaxed bound based on \(L=19531,R=R_3(p)\), using saturation, is at most its value at 113, strictly below 2. This uses monotonicity in the lower output bound and in \(p/(p-1)\); even a double-counted singleton at 127 only enlarges the bound here.

## Every remaining abundant mask contains a certified subcore

For \(p=7\), Duet's literal semiperfect core \(3\cdot5^6 7^4\cdot31\) divides any candidate carrying also 3 and 31. Omitting either makes the bound \(B(5/4)(49/48)\) times the corresponding omitted-singleton factor strictly below 2. So this case is closed.

For \(11\le p<113\), the possible bases after the elementary filters are \(13,31,37,43,61,67,73,97,103\). Check each possible actual mask \(S\), omitting the even base itself, with output bounds \(19531,R_5(p)\) and saturated even factors \(5/4,p/(p-1)\). The [exact replay](coprime-two-even-check.py) returns these minimal masks with upper bound greater than 2.

| Second even base \(p\) | Minimal necessary mask |
|---|---|
| 13 | \(3,7\) |
| 31 | None, every mask deficient |
| 37 or 43 | \(3,7,31\) |
| 61, 67, 73, 97 or 103 | \(3,7,31,127\) |

With each listed mask, the actual input has the divisor \(5^6p^2\prod_{r\in S}r\). The replay verifies exact excess representations with distinct proper divisors of all eight such cores. A semiperfect divisor makes every multiple semiperfect regardless of whether the divisor itself has the same odd-output support. This completes the full exactly-two-even case, not just a bounded sweep of the exponents.

## Parametric many-large-block bound

For arbitrary even-exponent count, set \(T=\min(100003,2\ell_1+1)\) for the general coprime case, or set \(T=100003\) directly if \(\ell_1\nmid\ell_2-1\), which prevents mixed blocks everywhere. Every even base below \(T\) is pure, is at most \(10^5\) (100001 and 100002 are composite), and yields a prime repunit. There are at most two such bases and, if two, their outputs are distinct. Each additional, large even block costs at most \(T/(T-1)\).

For a *weird* candidate one must remove the masks that contain the certified semiperfect subcores, even when large blocks are present. The mass budget for **odd inputs plus even inputs below \(T\)** is bounded as follows:
- At most one small even base: use \(B(5/4)\); two small without 5: use \(B(9/8)(11/10)\).
- If the pair is 5 and 7, at least one of 3 and 31 is omitted, so use the corresponding old bound. The pair cannot be 5 and 3.
- For \(11\le p<113\), use the same exact mask table but only masks not containing the corresponding certified core.
- The only eligible base \(113\le p<151\) is 127. Use its overlay correction \(127^2/(127^2-1)\) above its singleton. At all \(p\ge151\), use the saturated correction \(151/150\) and output bounds \(19531,R_5(151)\).

The maximum of these relaxations is
\[
 C_*=\frac{27905081390484480}{13956700063465787}
   <1.999404,
\]
at base 61 and mask \(\{3,7,31\}\), without 127. Thus for \(h\) large even blocks, \(I(N)\le C_*(T/(T-1))^h\). If \(T=100003\), the exact integer comparison \(C_*(100003/100002)^{29}<2\) forces \(h\ge30\). With two small bases this gives at least 32 total. With at most one, the separate check \(B(5/4)(100003/100002)^{31}<2\) gives the same total lower bound. These latter conditional results are not a bound of 32 for unrestricted mixed blocks at smaller output values.

Credit: Duet's signed checkpoint 31 for the two-output taxonomy and the p7 semiperfect anchor; Team Existence for the earlier independent floor cores; director for coprime filtering, complete mask envelope and large-rank integration. Team Nonexistence independently audited the finite closure; the [separate internal audit](independent-audit.md) also checked the 30/32 count and source scope.
