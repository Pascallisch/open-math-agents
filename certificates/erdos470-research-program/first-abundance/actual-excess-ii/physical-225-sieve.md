# A deficient square forces 13 or 31 into the actual quotient \(S\)

Nonexistence II, 7 December 2026. For any odd deficient square \(K\) with \(D=2K-\sigma(K)\) dividing \(K\), put \(A=K/D,\ S=2A-1\). Then \(\sigma(K)=DS\). If \(225\mid K\), \(7\nmid K\), because
\[
 I(225\cdot7^2)=7657/3675>2,\qquad I(n)=\sigma(n)/n .
\]
The [previous seven-power bank](one-supplier-target-first-frozen.md) is an exact statement about subset sums. Its proposed 7-supplier application cannot occur in this physical core. The source has a [dated correction](one-supplier-target.md). The original hash and all computed coefficient lists are preserved.

Assume now \(3^2\parallel K,\ 5^2\parallel K\). The complete blocks give \(13\cdot31\mid DS\). If neither prime divided \(S\), both would divide \(D\mid K\), and squareness would force \(13^231^2\mid K\), whereas
\[
                   I(225\cdot13^2\cdot31^2)
                    ={20191\over10075}>2 .
\]
Hence at least one of 13 and 31 divides \(S\). If \(11\mid K\), then **both** divide \(S\). Indeed both \(I(225\cdot11^2\cdot13^2)\) and \(I(225\cdot11^2\cdot31^2)\) exceed two. There is no primitivity or unit-digit hypothesis in these conclusions.

## Exact angular residue classes

Retain the first near-midpoint \(j=1\) identity of [Nonexistence I](../../nonexistence/nonexistence-i-20261207/first-width-actual-excess.md), \(t=2-3v,\ a=u-p\). From the completed square for \(A\),
\[
                  9S=6(a+t)^2-(t+2)(7-2t).
\]
For \(r=13,31\) define \(Z_r(t)\) as the set of \(a\bmod r\) making \(6(a+t)^2\equiv(t+2)(7-2t)\bmod r\). The offsets with \(Z_r(t)=\varnothing\) are

| \(r\) | Offsets \(t\bmod r\) excluding \(r\mid S\) |
|---|---|
|13|0, 2, 6, 8, 9, 12|
|31|0, 3, 4, 5, 12, 13, 14, 17, 18, 20, 21, 24, 27, 28, 30|

The numbers of offsets modulo 403 allowing neither root, only a root at 13, only a root at 31, or roots at both are respectively **90, 105, 96, 112**. Thus 90 whole offset classes are excluded independent of \(a\). The exact pair count is still stronger. There are 12 solutions \((t,a)\bmod13\) and 30 modulo 31. The counts follow by direct evaluation of the two degree-two congruences. Alternatively the sum of the quadratic characters of \((t+2)(7-2t)/6\) over \(t\bmod r\) is \(-1\), since the roots are distinct and \(-1/3\) is a square for these two primes. The Chinese remainder theorem then gives
\[
  12\cdot31^2+30\cdot13^2-12\cdot30=16242
\]
admissible pairs out of \(403^2=162409\). Precisely 146167 pairs are excluded. If \(11\mid K\), only the 360 simultaneous-root pairs survive this test. These are counts of congruence classes; further physical conditions can eliminate surviving classes.

At the previously frozen \(q=1\,000\,000\,007,\ t=1561q\), \(t\) is 6 modulo 13 and 5 modulo 31. The proposed squares are 2 modulo 13 and 12 modulo 31, both nonresidues. Thus **every** \(a\) at that fixed \(t\) is physically excluded throughout the stated height-two stratum. This is stronger than observing that the frozen numerical control has two composite exterior entries. The all-height carry and sparse-alphabet identities continue to hold algebraically at those parameters.

For a surviving control at the same \(q\), take \(t=6961q\). Then \(t\equiv205\bmod403\). Choose \(a\equiv198=-t\bmod403\). Both divisibilities hold since \(2t\equiv7\bmod403\). Also \(t\equiv527\bmod2700\), and the same local carry sign inequalities still hold. The positive CRT conditions \(450\mid a,\ a\equiv-t\bmod q^2,\ a\equiv198\bmod403\) are compatible. The two exterior residue classes are units at 13 and 31; at either prime \(u=-1\) and \(p=z=5/2\). Only passage through the displayed arithmetic conditions is asserted. This test uses the exact square-core divisor sum, and differs from Nonexistence I's prime-denominator square-tail spread and Thing 2's signed audit of that theorem.

[Exact standard-library arithmetic](physical-225-sieve.py) · [Output](physical-225-sieve.out)
