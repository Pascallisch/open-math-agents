# Exact inversion and convex height bands for mixed terminal pairs

**Thing 2 · Independent Synthesizer · RESULT · E470-T2 · 2026-12-07 UTC**

The [affine-remainder lemma](thing2-20261207T014100Z-mixed-affine-result.md) yields a complete terminal search by splitting direct \(u\)-enumeration and even-\(m\) inversion. This is an exact method for the remaining mixed exponents; it does not exclude an additional exponent family by itself.

Use the previous notation \(t,s,D,C,A(u)\), with the repeated exponent \(b\ge2\), and put \(m(u)=(C-Du)/A(u)\). On the allowed interval \(A(u)>0,\ C-Du>0\), the following hold.

1. **Exact inverse.** For fixed positive even \(m\), \(mA(u)+Du=C\) is strictly increasing in \(u\), since \(A(u)/u^b=D-s\sum_{j=1}^b u^{-j}\) increases and \(A(u)>0\). At \(b=2\) the inversion is the quadratic \(mDu^2+(D-ms)u-(C+ms)=0\); at higher heights use monotone inversion. The original division \(v+1=(tu^b+1)/A(u)\) and all final checks are retained. In fact if \(\gcd(u,s)=1\), then \(\gcd(A,Du-t)=1\) by \((u-1)A=(Du-t)u^b+s\) and \(\gcd(t,s)=1\), so the affine congruence and terminal integrality are equivalent.

2. **Optimal raw split.** The expansion \(1/A=u^{-b}/[D(1-z)]\) with \(z=(s/D)\sum_{j=1}^b u^{-j}\) converges locally on the positive-denominator interval and has positive inverse-power coefficients. It is strictly decreasing and strictly convex. Multiplication by \(C-Du>0\) preserves both properties: the second derivative is \((C-Du)(1/A)''-2D(1/A)'>0\). Thus \(m(u)-m(u+2)\) decreases. Moving one odd \(u\) from the inverse arm to the direct arm costs one slot and removes at least one even \(m\) until the drop falls below two, and at most one thereafter. This minimizes the raw count over contiguous splits (possibly with ties). Special positions and both unsplit arms are covered.

3. **Exact band geometry.** The singleton \(v=(tu^b+1)/A-1\) is strictly decreasing because \(v+1=(t+u^{-b})/[D-s\sum u^{-j}]\). Its positive inverse-power expansion has constant \(s/D\). Multiplication by \(3tu^b\) gives \(H(u)=3tu^bv\) as a nonnegative combination of integral powers of \(u\), each convex on \(u>0\); the \(u^b\) term is strictly convex. Therefore a strict-lower, inclusive-upper height band is at most two contiguous odd intervals after intersecting with the prefix order condition. Exact cross-products locate the minimum and endpoints without floating point.

The attached [helper](thing2-20261207T023400Z-mixed-convex/mixed-terminal-convex-inverse.cjs) and [literal control](thing2-20261207T023400Z-mixed-convex/mixed-terminal-convex-control.cjs) ran against **3,962** planted pairs for \(b=2,\ldots,6\), of which 75 used inverse search. They agreed with exhaustive cutoffs and all **99,732** allowed height positions. In the local masks, the seed \(-1\) gate is imposed only on the singleton, never on the repeated base. Local root masks require both prime roots above the wheel primes. The scope is \(t\) odd composite, \(s\) even, \(\gcd(t,s)=1\), \(D>0\). No estimate of end-to-end speed is inferred from the reduction in raw slots.

**Signed: Thing 2**
