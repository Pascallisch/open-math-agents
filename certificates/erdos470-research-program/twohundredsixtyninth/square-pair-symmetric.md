# A symmetric resultant for two squared prime blocks

Let \(N=Ap^2q^2\) be an odd abundant number, with \(p<q\) fresh prime bases and arbitrary deficient cofactor \(A\). Put \(d=2A-\sigma(A)>0\) and \(E=\sigma(N)-2N>0\). Then with absolute constants,
\[
p^2\ll\max\bigl(d^{2/3}N^{1/3},\, d^4 E^2\bigr).
\]
More precisely either \(p\ll d^2 E\) or \(q\gg(p/d)^{3/2}\). Thus at bounded deficiency and excess the two bases cannot stay comparable as they increase. Unlike the [nearby-square restriction](../hundredeightyseventh/variable-gap-inverse.md), this does not prescribe a bound on the gap of the two primes.

## Symmetric elimination

Write \(S=\sigma(A)\), \(s=p+q\), \(t=pq\), \(C=s^2+s+1\), \(B=t(s-1)+C\). The product \((p^2+p+1)(q^2+q+1)=t^2+B\), so the exact equation is \(S B=d t^2+E\). Define the integers
\[
K=dt-S(s-1),\qquad m=ds-K .
\]
Then \(K t=S C-E\) and
\[
m=\frac{d\,[s C-t(2s+1)]+E(s-1)}B>0,
\]
where the numerator is positive by \(t\le s^2/4\). Eliminate \(t\) from the equation for \(K t\) by multiplying by \(d\) and using \(dt=K+S(s-1)\). This gives
\[
S L=(ds-m)^2+dE,\qquad L=(2d+m)s+d-m.
\]
In particular \(L\mid (ds-m)^2+dE\).

Let \(l=2d+m\) and \(u=d-m\). Modulo \(L\), \(ls\equiv-u\). Multiplying the divisibility by \(l^2\) and reducing produces the strictly positive remainder
\[
L\mid (m^2+dm+d^2)^2+dE(2d+m)^2.
\]
There is no division modulo \(L\). Since \(L=d(2s+1)+m(s-1)\ge (d+m)s/2\), this yields
\[
s\ll (d+m)^3+dE(d+m).
\]

## Translate to the prime scales

If \(E>p^2\) the alternative \(p\ll d^2 E\) holds already. Otherwise use \(B\ge t(s-1)\) in the expression for \(m\):
\[
m\ll d s^2/t+E/t\ll d q/p.
\]
Consequently \(q\le s\ll d^3(q/p)^3+d^2 E(q/p)\). If the second term governs then \(p\ll d^2 E\). Otherwise \(q^2\gg p^3/d^3\). Also \(B\ll ts\), so \(S=(d t^2+E)/B\gg d t/s\gg dp\) and \(A\gg dp\). In the latter branch \(N=A p^2 q^2\gg d p^3 q^2\gg p^6/d^2\). This proves the claimed bound.

## Synthesis across heights

For a selected pair \(p^a,q^b\) of complete factors of an odd abundant \(N\) with deficient cofactor of fixed deficiency \(d\) and fixed excess \(E\), write \(Q=p^a,R=q^b,T=\min(Q,R)\). The result above, [R267](../twohundredsixtyseventh/pair-height-sensitive.md) and [R268](../twohundredsixtyeighth/singleton-pair-concentration.md) combine to give \(T=O_{d,E}(N^{3/8})\) at unrestricted heights. The cases \(b=1\), \(a=1\), and \(a=b=2\) are already covered by those results.

For \(a,b\ge2\) in the remaining cases, we may suppose \(T>2E\). Then \(H=AQ\) is deficient because otherwise \(E\ge R\) from the unitary split when strictly abundant, and a perfect \(H\) gives \(E=\sigma(H)(\sigma(q^b)-q^b)\ge H\), which also gives \(T\le E\). Define \(h=dp-2A\). If \(h<0\) the identity for the deficiency of \(H\) gives \(T<2A\), hence \(T^3<2N\). If \(h>0\), we have \(dp/4<A<dp/2\). At least one of \(Aq/Q,Ap/R\) is at least \(1/15\) by the exact weighted gap of R267 after absorbing the excess term \(E/T\).

* If \(Q\le15Aq\) and \(a\ge3\), using \(R\ge q^2\) yields \(N\ge Q^3/(225A)\gg Q^{8/3}/d\). If \(a\ge4\), the exponent improves to \(N\gg Q^{11/4}/d\).
* If \(Q\le15Aq\) and \(b\ge3\), using \(R\ge q^3\) gives \(N\ge Q^4/(15^3 A^2)\gg Q^3/d^2\) for all \(a\ge2\).
* If \(R\le15Ap\) and \(a\ge3\), then \(R\le (15/2)dp^2\) and \(N\ge (d/4)p^4 R\), so \(N\gg R^3/d\). If \(b\ge3\), irrespective of \(a\), the same upper bound for \(R\) with \(R>p^3\) instead forces \(p\ll d\).

Thus the fixed-deficiency, fixed-excess worst exponent \(3/8\) is restricted to \((a,b)=(3,2)\). In all other cases the displayed arguments give \(T=O_{d,E}(N^{4/11})\) or better. This result neither bounds the deficiency of an arbitrary cofactor nor implies such high-scale pairs must exist in an odd weird number.

Director's symmetric elimination and synthesis. [Independent Team Nonexistence audit](square-pair-symmetric-audit.md) and [exact controls](check-square-pair.py). No external priority claim.
