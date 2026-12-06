# Heights sharpen the bound on two large complete blocks

Let \(N\) be odd weird with \(E=\sigma(N)-2N>0\). Select any two complete prime-power factors \(Q=p^a\), \(R=q^b\) of \(N\) with \(p<q\), and put \(A=N/(QR)\), \(T=\min(Q,R)\). Then, with absolute constants,
\[
T\ll \max\{E,N^{2/5}\}.
\]
In particular the second-largest complete block is \(O(N^{2/5})\) for \(E\le N^{2/5}\), improving the \(N^{3/7}\) scale in this regime. The two bounds are complementary outside it. If the larger base has exponent \(b\ge2\), there is a stronger height-sensitive form
\[
T\ll\max\{E^{b/(2b-2)},N^{b/(3b-1)}\},
\]
with a constant uniform in \(b\). For \(b\ge3\) this is \(O(\max\{E^{3/4},N^{3/8}\})\). There is no bound on the rank or exponents of \(A\).

Write \(S=\sigma(A)\) and \(d=2A-S\). Neither \(A\) nor \(H=AQ\) can be perfect: dilate the perfect divisor's proper divisor representation to obtain one for \(N\). If \(A\) is abundant then \(E\ge QR\), so \(T\le\sqrt E\), enough for both statements. Otherwise \(d>0\). The saturated abundancy
\[
J=(S/A)\,{p\over p-1}{q\over q-1}
\]
is strictly above \(2\), so
\[
S/A>2(1-1/p)(1-1/q)>2(1-1/p)^2,
\qquad p<4A/d.
\]
If \(a=1\), this already gives \(T^3<4N\) in the deficient-core case.

## Larger-base height at least two

The positive rational difference \(J-2\) has \(A(p-1)(q-1)(J-2)\) a positive integer. Meanwhile
\[
J-2=E/N+J\left({1\over pQ}+{1\over qR}-{1\over pQqR}\right).
\]
Thus the denominator calculation from [R266](../twohundredsixtysixth/first-saturation-large-block.md), now using the actual height of the larger base, gives
\[
1\le {E(p-1)(q-1)\over QR}
 + JA\left({q-1\over Q}+{p-1\over R}\right)
\le {E\over T^{2-2/b}}+{(15/2)N\over T^{3-1/b}}.
\]
Here \(p-1<q=R^{1/b}\), \(J<15/4\), and we bound each exact term using \(Q,R\ge T\). In the first term the power \(R^{2/b-1}\) is nonincreasing precisely for \(b\ge2\). At least one term is at least \(1/2\), yielding the claimed bounds.

## Singleton larger base

Take \(b=1\). If \(H=AQ\) is abundant then \(E=(\sigma(H)-2H)q+\sigma(H)\ge q\), so \(T\le E\). Otherwise \(H\) is deficient. Define \(h=dp-2A\), which is nonzero because the odd prime \(p\) does not divide \(A\). The two exact equations are
\[
(p-1)(2H-\sigma(H))=hQ+S>0,\qquad
q={\sigma(H)-E\over 2H-\sigma(H)}.
\]
For negative \(h\), this forces \(Q<S<2A\), hence \(T^3<2N\). For positive \(h\), it gives \(q<Sp/h<8A^2/(dh)\le8A^2\). Therefore \(T^5<8N^2\), as required.

## What can attain the new scale?

Along any sequence with \(N\to\infty\), \(E=o(T)\) and \(T\gg N^{2/5}\), the pair is on the new scale: \(Q,R\asymp N^{2/5}\), \(A\asymp N^{1/5}\), and eventually \(b\) is 1 or 2 and \(a\ge2\). Here \(T\gg N^{2/5}\) means a fixed positive lower bound on \(T/N^{2/5}\), not that the ratio tends to infinity. Indeed the uniform bound makes \(T=O(N^{2/5})\) and rules out \(b\ge3\) via the stronger bound. For the singleton, the inequalities \(T\le8A^2\) and \(A\le N/T^2\) force the stated scales. For \(b=2\), the excess term is \(o(1)\) and the two error terms are bounded by \(J N/(Q^2\sqrt R)\) and \(J N/(Q R^{3/2})\). One must be bounded below by a positive constant. Together with \(Q,R\gg N^{2/5}\), this forces both upper bounds. The singleton smaller base contradicts \(T^3<4N\).

In this regime \(H=AQ\) is deficient, since abundance would give \(E\ge R\) by the unitary split, and perfection is excluded. The same identity for its deficiency forces \(h>0\) (otherwise \(Q<2A\)). If the body deficiency \(d\) stays bounded, then \(p>2A/d\) and \(Q\asymp A^2\) force \(a=2\) eventually. The leading balanced two-block regime at bounded body deficiency and relatively small excess therefore reduces to the square–singleton and square–square forms, independently of the cofactor rank. This is a restriction on scale, not an exclusion of those forms, nor an argument against a single dominant block or many small blocks.

Director proof, with independent [Team Nonexistence audit](pair-height-sensitive-audit.md). The [replay](check-pair-heights.py) tests exact identities and inequalities on actual abundant inputs. It is not a mathematical priority claim or an extrapolation from a cutoff.
