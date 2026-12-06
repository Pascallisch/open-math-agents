# Exact endpoints for the two smaller-powered excess-six orders

We address \(N=m^2p^a q r\) and \(N=m^2 p q^a r\), where \(m\) is odd, \(p<q<r\) are fresh odd primes, and \(a\ge3\) is odd. The common target is excess six and 5-freeness. For odd \(N\) that criterion is exactly weirdness at excess six, by the proper-divisor excess subset criterion and the unique pair \(1+5\). Every proper prefix of an odd abundant input of excess six is deficient by [R320](../threehundredtwentieth/fixed-excess-primitive-split.md). We check that each divisor-sum/size gcd of a fixed prefix divides 6.

## 1. A floor and an even endpoint for the marked middle base

Let \(B=m^2p\), \(S=\sigma(B)\), \(d=2B-S>0\), \(X=q^a\), \(A=dq-2B\), \(K=2B(q-1)\), and \(F=(q-1)E\), with signed excess \(E\). Since \(q\) is fresh, \(A\ne0\). Deficiency after adjoining \(q^a\) is \(D=(AX+S)/(q-1)>0\). The complete exact equation for the final singleton is
\[
 (AX+S)(r+1)=KX-F .
\]
The following endpoint is valid at arbitrary rank of \(B\) whenever \(|E|\le S\) and the proper-prefix deficiencies hold. Since \(r+1\ge q+3\), we need
\[
 (K-A(q+3))X\ge S(q+3)+F\ge4S>0 .
\]
Consequently \(d(q-1)(q+2)<2S(q+1)\), and \(q<2S/d+2/(q+1)\le2S/d+1/2\). These are necessary, not sufficient.

* If \(A<0\), deficiency implies \((-A)X<S\). Put \(t=2B/d-q>0\). Since \(S/d=q+t-1\) and \(X\ge q^3\), we have
  \[
  t<\frac{q-1}{q^3-1}<1.
  \]
  Thus \(q=\lfloor 2B/d\rfloor\) is unique, and the finite height ramp uses \(X\le\lfloor(S-1)/(-A)\rfloor\).
* If \(A>0\), let \(R=2\lfloor(K-1)/(2A)\rfloor\), the largest even integer with \(AR<K\). The order inequality gives \(A<K/(q+3)<2B\), and hence \(KS+AF>0\) even for \(E=-S\). The exact fraction lies strictly below \(K/A\), so \(r+1\le R\). With \(k=K-AR>0\) and \(U=SR+F\), test only \(X\le U/k\), and recover \(r\) through
  \[
   r+1=R-\frac{U-kX}{AX+S}.
  \]
  The complement numerator is much smaller than the original product \(KX\). If it is positive and smaller than the denominator, the quotient cannot be integral. The implementation avoids forming an overflowing denominator by this exact comparison and uses GMP if even the complement bound needs it.

At \(E=6\), the outer singleton \(p\) also satisfies the exact order gate \(s(p+2)(p+5)>2m^2p(p+4)\), where \(s=\sigma(m^2)\). This follows by letting \(q\ge p+2\) saturate while \(r\ge p+4\) remains singleton. Team Nonexistence independently audited the formula, strict signed endpoints, unique negative-side base and compiled guards.

The [complete middle-powered scan](powered-middle.cpp) for odd \(m\le10^8\) checked 51,773 negative-side and 187,882,921 positive-side q states after filters. It performed only **70,184** geometric-power tests and found no integral candidate that passed the required shape filters. All six wider q windows were scanned as a safe odd-integer superset. There are no open endpoints. [Exact replay output](middle-1e8.out)

## 2. A complementary odd endpoint when the smallest base is powered

Let \(s=\sigma(m^2)\), \(d=2m^2-s\), \(X=p^a\), \(A=dp-2m^2\ne0\), \(S_1=s(pX-1)/(p-1)\) and \(D_1=(AX+s)/(p-1)\). If \(A<0\), \(D_1>0\) again implies \(p=\lfloor2m^2/d\rfloor\), by the same \(t<(p-1)/(p^3-1)\) argument. Only \(X\le\lfloor(s-1)/(-A)\rfloor\) remain. At each such power apply the two-singleton quotient to \(m^2p^a\), with \(q<2S_1/D_1\) and \(q>S_1/D_1\).

For \(A>0\), the ratio \(S_1/D_1\) increases with \(X\) and is strictly below \(sp/A\). Thus \(q\) lies to the right of the pole at the minimum \(X=p^3\), and below \(2sp/A\) by ordered saturation of the two final singletons. Put \(C=s(q+1)\), \(F=6(p-1)\) and \(H=sp-Aq\). The exact equation is
\[
 (C-HX)r=pCX-C-F .
\]
The case \(H=0\) forces \(q\mid s\) and so \(q\mid6\), impossible for a fresh \(q>p\). When \(H>0\) the denominator must be positive, bounding \(X\le\lfloor(C-1)/H\rfloor\). When \(H<0\), put \(J=-H\), let \(R\) be the greatest odd integer with \(JR<pC\), and set \(k=pC-JR>0\), \(U=C(R+1)+F\). The exact target lies below \(pC/J\), hence
\[
 X\le U/k,\qquad r=R-\frac{U-kX}{JX+C}.
\]
A nonzero complementary quotient must be even, since both \(r\) and \(R\) are odd. The code discards a positive numerator smaller than twice the denominator before multiplying. It uses the stronger first-base gate \(s\,p(p+3)(p+5)>2m^2(p-1)(p+2)(p+4)\), obtained by saturation and order. Above-table q intervals are either scanned over all odd integers or explicitly reported open, and any remaining arithmetic candidate is logged without relying on probable primality.

The independent [Team Existence GMP prototype](existence/README.md) checks a completed small control and an explicitly **unfinished** 1e7-addressed pilot. Its finite-branch and separate direct-box logic is useful evidence, not a surrogate for a large run. The director implemented the stricter native complement and unique negative-base route in [powered-smallest.cpp](powered-smallest.cpp).

The [completed director scan](smallest-1e8.out) for odd \(m\le10^8\) checks 459,926,596 q positions after its freshness/5-free filters and **144,734,227** positive-side geometric powers, along with 7,465 negative-side heights. Its 21 wide windows account for 339,205,517 of those q positions. There are 52 exact GMP fallbacks, no open endpoint and no remaining candidate. Team Existence audited the native code's lower pole, parity, overflow guards and table coverage without rerunning the full traversal.

## Controls and scope

An independent literal odd-integer sieve through 500,000 finds only the three-singleton semiperfect controls 8925 and 32445 with three odd-exponent primes. A separate construction of actual signed cases checks **307** examples of the middle identity across both signs of \(A\) and \(E\). In particular these are not all-negative or degenerate controls. All 27 wide interval endpoints from both compiled runs were reconstructed independently in Python. [Control source](check-endpoint-controls.py) · [Control output](endpoint-controls.out) · [Wide endpoint check](check-wide-endpoints.py)

Together with [R323](../threehundredtwentythird/ordered-excess-six.md), this proves that if an odd weird integer of excess six has exactly three distinct primes of odd exponent and remaining square factor \(m^2\) with \(m\le10^8\), **at least two of those three primes have exponent at least three**. Two- and three-powered cases, larger square cores, other numbers of odd-exponent primes and other excesses are separate. The full Erdős 470(i) remains open.
