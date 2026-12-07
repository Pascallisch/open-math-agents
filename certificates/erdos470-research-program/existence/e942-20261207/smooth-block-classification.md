# Classification of complete blocks with divisor sum supported on 2 and 79

For every odd prime \(p\) and positive \(h\), the prime divisors of \(\sigma(p^h)\) all lie in \(\{2,79\}\) if and only if \(h=1\) and \(p=2^a79^b-1\), with \(a\ge1,\ b\ge0\). In particular this covers every possible prime of the E942 target, including 317 and 631. The only allowed height at 631 is one; 317 has no such height. In E942, a prime of this form >942 necessarily has \(a\) odd, since \(79\equiv1\bmod3\) and even \(a\) would make it a multiple of 3.

## Reduction to two even heights

If \(h\) is odd and \(4\mid h+1\), then \(p^2+1\mid\sigma(p^h)\). Its 2-adic valuation is one and 79 cannot divide it because \(-1\) is a nonsquare modulo 79. If an odd prime \(d\mid h+1\), the odd numbers \(\Phi_d(p)\) and \(\Phi_{2d}(p)\) both exceed one and divide \(\sigma(p^h)\). Both would be powers of 79, which would force 79 to divide both \(p^d-1\) and \(p^d+1\). Hence \(h=1\), which gives precisely the claimed forms.

For even \(h\), the sum is odd. Write it as \(79^k\) with \(k\ge1\). The base \(p=79\) gives a sum congruent to one modulo 79, so it is ruled out immediately. Let \(d\) be any prime divisor of \(h+1\). The factor \(\Phi_d(p)\) is a positive power of 79. If \(p\equiv1\bmod79\), then \(d=79\), and \(\Phi_{79}(p)\equiv79\bmod79^2\) by binomial expansion around 1. Its value exceeds 79, impossible. Otherwise \(p\bmod79\) has exact multiplicative order \(d\), since \(79\mid\Phi_d(p)\) and \(p\ne79\). All such divisors of \(h+1\) are therefore the same odd prime \(d\mid78\), either 3 or 13. If \(d^2\mid h+1\), then \(\Phi_{d^2}(p)=\sum_{i=0}^{d-1} p^{di}\equiv d\bmod79\) is a further factor exceeding one. It cannot divide \(79^k\). Thus \(h=d-1\), either 2 or 12.

## Elimination of both heights

For \(h=2\), \(p^2+p+1\) lies between the consecutive squares \(p^2\) and \((p+1)^2\). An even \(k\) is impossible. For odd \(k\), \(79^k\equiv4\bmod5\), while \(p^2+p+1\bmod5\) belongs to \(\{1,2,3\}\).

For \(h=12\), \(\Phi_{13}(p)\equiv1\bmod4\) for either odd residue of \(p\). Therefore \(k\) would be even and \(\Phi_{13}(p)\) a square. Put
\[
 P=p^6+\frac{p^5}{2}+\frac{3p^4}{8}+\frac{5p^3}{16}
       +\frac{35p^2}{128}+\frac{63p}{256}+\frac{231}{1024}.
\]
Write \(c_i=\binom{2i}{i}/4^i\). Since \((\sum_{i\ge0}c_i x^i)^2=(1-x)^{-1}\), the coefficients of \(P^2\) match those of \(\Phi_{13}(p)\) from degree 12 down through degree 6; each of the remaining coefficients is strictly smaller since the omitted \(c_i\) are positive. Thus \(P<\sqrt{\Phi_{13}(p)}\). Truncating the same positive series gives
\[
 \sqrt{\Phi_{13}(p)}<p^6(1-1/p)^{-1/2}
  \le P+\frac{c_7}{p-1}<P+\frac1{4(p-1)},
\]
as \(c_7=429/2048<1/4\) and the coefficients decrease. The integer \(1024P\) is odd. The distance from \(P\) to the next integer is at least \(1/1024\), whereas \(1/[4(p-1)]<1/1024\) for \(p>257\). The interval contains no integer.

For the remaining 54 odd primes through 257, the director checked the exact integer square root individually. The following standard-library receipt reproduces that endpoint check and confirms the number of inputs.

```python
from math import isqrt

primes = [p for p in range(3, 258, 2)
          if all(p % d for d in range(3, isqrt(p) + 1, 2))]
assert len(primes) == 54
for p in primes:
    value = (p**13 - 1) // (p - 1)
    assert isqrt(value)**2 < value
```

Team Existence derived the classification above 257 and both exclusions. The director supplied the extension to all odd primes and identified the explicit 79 boundary check. The director independently checked the mod-5 obstruction, the polynomial coefficients, the tail and the denominator. The earlier [uniform supplier-count proof](output-suppliers.md) kept the two even heights in an analytic tail; they may now be deleted everywhere in that proof and its [six-output closure](six-output-closure.md). No hypothesis on the total input rank, remaining outputs, or any exponent upper bound is needed.
