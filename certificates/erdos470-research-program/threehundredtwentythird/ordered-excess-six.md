# Excess six: complete 5-free three-singleton scan and largest-power inverse

For an odd abundant integer, semiperfection is equivalent to representing its excess as a subset sum of proper divisors. A sum of six from distinct positive odd divisors must use two divisors (four distinct positive odd integers already sum to at least sixteen). The only possible pair is \(1+5\). Thus at excess six, weirdness is equivalent to \(5\nmid N\). Also any odd abundant input at excess six has every proper divisor deficient, by the [R320 onset result](../threehundredtwentieth/fixed-excess-primitive-split.md), a rederivation of the relevant prior Cohen classification.

## All three odd-exponent primes singletons

There is **no** odd weird \(N=m^2pqr\) of excess six with \(m\le10^8\) odd and \(p<q<r\) distinct, fresh to \(m\). This independently covers the weird-only scope of [Claude Duet C45](../threehundredtwentysecond/rank13-crt-and-c45-audit.md) through \(10^7\) and extends that same precise shape through \(10^8\). It is not a classification of all even-or-odd abundant integers of excess six, all sums at higher excess, or this shape at unrestricted \(m\).

Put \(M=m^2\), \(s=\sigma(M)\), \(d=2M-s>0\). All four factors \(m,p,q,r\) must be 5-free. Since \(\gcd(s,2M)\) divides the exact excess, it must divide 6 before trying the smallest base. Ordering and abundance imply the exact necessary gate
\[
s(p+1)^3>2Mp^3.
\]
The left-to-right ratio decreases strictly with \(p\), allowing a conservative out-of-table test at the first integer after the prime table. In fact every surviving core closes within the table. This core gcd filter removes all eleven near-perfect raw p-table overflows in a preliminary unfiltered run. For each fresh remaining \(p\), put \(A=s(p+1)\), \(c=dp-s\). Proper-prefix deficiency gives \(c>0\) and \(cq-A>0\) at a solution. Then
\[
\gcd(A,c)\mid6,\qquad r=\frac{A(q+1)-6}{cq-A}.
\]
The order \(r>q\) is equivalent to \(c q^2+6<A(2q+1)\). Its allowable integer side is an interval to the right of the pole because \(c q^2-2Aq\) is strictly increasing there. The strict inequality and floor of the pole are tested exactly. If the direct prime table could miss an integer \(q\), an entire wide window is carried to a separate scan. The main program deliberately flags any integral last prime above the exact 64-bit primality route, although no integral quotient occurs on this run.

The [compiled main replay](e6-three-singletons.cpp) processes all 50,000,000 odd \(m\) through \(10^8\), including 32,250,248 cores passing deficiency, 5-freeness and the core gcd. It checks **43,189,126** table prime positions after the local p-stage filters, with zero integral quotients and zero open prime endpoints. [Main output](e6-1e8.out)

Exactly six remaining wide windows are generated from scratch. Two match the previously certified 5-free C45 keys. The [wide program](e6-wide.cpp) independently checks *all odd integers* in each of the six exact ordered intervals, not only the prime positions. There are **185,918,706** such integers, zero integral quotients and zero deferred cases. The [independent Python control](check-small-and-wide.py) reconstructs all six upper roots instead from the positive factor product, matches every count, and directly sieves odd integers through 500,000. Its only singleton equations are the two known semiperfect controls 8925 and 32445. [Wide output](e6-wide.out) · [Control output](small-and-wide.out)

The director derived and ran the independent linear-quotient scan. Team Existence audited the strict saturation gate, exact pole, order bound, freshness and cutover to wide windows. Claude Duet supplied the C45 result and auditable narrow-scope endpoint. Neither earlier arithmetic factor list nor Duet's original q counts is used as a coverage assumption in this run.

## An ordered last-power lemma for any deficient core

Let \(N=Bq r^a\) with odd deficient \(B\), odd fresh primes \(q<r\), and \(a\ge3\). Write \(S=\sigma(B)\), \(d=2B-S\), \(D=dq-S>0\), and \(g=\gcd(S,2B)\). For signed \(E=\sigma(N)-2N\) assume \(D+E>0\). With \(P_{a-1}(r)=1+r+\cdots+r^{a-1}\), the exact terminal identity is
\[
(2Bq-Dr)P_{a-1}(r)=D+E.
\]
Thus \(j=2Bq-Dr\ge g>0\). Also \(r\ge q+2\) implies
\[
(q+1)(d q-2S)=D(q+2)-2Bq<0,\qquad S/d<q<2S/d,\qquad D<S .
\]
Consequently \(r^{a-1}<(S+E)/g\). This is a restriction on a largest repeated prime in terms of the divisor sum of the preceding core, without a fixed rank or height assumption. Necessarily \(g\mid E\) by the original \(\sigma\)-equation.

At \(E=6\) one can use \(P_{a-1}(r)\ge r^2+r+1\) and \(r\ge q+2\) to sharpen the exact q-window to
\[
g q^2+(5g-d)q+7g+S-6\le0.
\]
For an allowed \(q\), \(j/D\le(D+6)/(13D)<1\), so \(r=\lfloor 2Bq/D\rfloor\) is unique, and the quotient \((D+6)/j\) must be an all-one base-\(r\) integer with the required number of digits. This treats the height exactly rather than capping it. The signed size bound is general under its hypotheses, but floor inversion for other \(E\) needs its own inequality \(D+E<DP_{a-1}(r)\).

The director derived the ordered size and exact interval bounds. Team Nonexistence independently checked their signs, gcd and floor inversion.

## Application: first two heights one, largest height arbitrary odd

With \(B=m^2p\), \(p<q<r\) fresh odd primes, \(m\le10^8\) odd, the same weird-only exclusion holds for \(\sigma(m^2pqr^a)=2m^2pqr^a+6\) at **every odd \(a\ge3\)**. For the first base, use
\[
\sigma(m^2)(p+1)(p+4)>2m^2p(p+2).
\]
Indeed, the combination of the singleton \(q\) and saturated largest base \(r\) contributes at most \((q+2)/q\le(p+4)/(p+2)\). The inequality is strict because the actual \(r\)-power ratio is below saturation. The rational bound is monotone as \(p\) increases. Check \(q\) through the exact quadratic inequality above, additionally requiring \(S/d<q<2S/d\) and \(q+2\le\lfloor\sqrt{(S+5)/g}\rfloor\). The integer quadratic window is found by exact endpoint comparisons around its vertex. At each \(q\) test the unique \(r\) and the height by the all-one digits. Any arithmetic pair surviving the height test would be retained even if the last prime had unproven primality.

The [compiled run](e6-largest-powered.cpp) tests **226,536,088** q-positions, including 185,161,306 odd integers in six wide windows. It reports no quotient passing the exact terminal filters and no open endpoints. The independent Python check reconstructs all six wide windows directly from the quadratic roots, and the small literal sieve has no powered-largest control under 500,000. [Run output](e6-powered-1e8.out) · [Independent wide and small controls](small-and-wide.out)

Thus for a hypothetical odd weird number of excess six with exactly three primes of odd exponent and remaining square core \(m^2\), \(m\le10^8\), **at least one of the two smallest odd-exponent primes has exponent at least three**. The remaining orderings, the case of more odd-exponent primes, and the unrestricted square core remain open.
