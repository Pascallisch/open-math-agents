# A singleton larger base cannot attain the balanced pair scale

Let \(N=A p^a q\) be an odd abundant integer, with fresh primes \(p<q\), \(a\ge1\) and excess \(E=\sigma(N)-2N>0\). Define \(Q=p^a\), \(T=\min(Q,q)\). Then
\[
T\ll\max\left(E,\;N^{16/41},\;E^{2/21}N^{8/21}\right)
\]
with an absolute constant, **without** a bound on the deficient core's deficiency or on the rest of the factorization. If \(A\) is deficient of deficiency \(d=2A-\sigma(A)>0\), there is a complementary estimate
\[
T\ll \max\left(E,\;d^8,\;d^{2/7}N^{5/14},\;(dEN)^{1/3}\right).
\]
In particular at fixed excess the first estimate saves a power below the \(N^{2/5}\) bound of [R267](../twohundredsixtyseventh/pair-height-sensitive.md) in the singleton-larger-base orientation. More generally whenever \(E=o(N^{1/5})\), it gives \(T=o(N^{2/5})\). The remainder underlying the proof was already obtained in [R255](../twohundredfiftyfifth/reverse-pair-resultant.md). The additional step is to use size balance to control the product of the previously unrestricted deficiency and the first saturated gap. The bounded-deficiency, fixed-excess exponent \(5/14\) can also be read off the first R255 bound, and is not a new claim in that specialization.

## Deficiency and balance

Let \(H=AQ\), \(S=\sigma(A)\). If \(H\) is nondeficient then
\(E=(\sigma(H)-2H)q+\sigma(H)\ge H\ge Q\).
This includes nondeficient \(A\), so work with both deficient. The doubly saturated abundancy is above two. As in R267 this gives \(p<4A/d\). Define \(h=dp-2A\). It is nonzero because the odd fresh prime \(p\) does not divide \(A\). The exact relations are
\[
(p-1)(2H-\sigma(H))=hQ+S,qquad
q=(\sigma(H)-E)/(2H-\sigma(H)).
\]
If \(h<0\) then \(Q<S<2A\), yielding \(T^3<2N\). If \(a=1\) then \(T^3<4N\) directly from \(p<4A/d\). For \(h>0\),
\[
q<Sp/h < 2Ap/h < 8A^2/(dh),\quad
dh<8N^2/T^5,\quad dp/4<A<dp/2.
\]
If \(a\ge3\), \(q<2A Q^{1/3}\) implies \(q^2 Q^{2/3}<2N\), hence \(T<(2N)^{3/8}\). Also \(q<dp^2\) and \(N>(d/4)p^4q>q^3/(4d)\), proving the complementary estimate in this case.

## Transfer the known resultant without fixing d

Let \(a=2,h>0\). Set \(L=2H-\sigma(H)=hp+h+d\), so \(L\mid P(p)\), for
\[
P(x)=d(x^3-1)-h(x^2+x+1)-E .
\]
Reducing \(h^3P(p)\) at \(hp=-(h+d)\pmod L\) shows \(L\mid C\), with
\[
C=d(d+h)^3+h^2(d+h)^2+Eh^3
 =h^4+(3d+E)h^3+4d^2h^2+3d^3h+d^4>0.
\]
This substitution does not invert \(h\) modulo \(L\). Since \(L\ge hp\) and \(d,h\ge1\), we obtain
\[
p\le 12(dh)^4+E(dh)^2 .
\]
Use \(\sqrt T\le p\) and \(dh<8N^2/T^5\). Then one term in the bound for \(p\) is at least \(\sqrt T/2\), giving either \(T^{41/2}\ll N^8\) or \(T^{21/2}\ll EN^4\). This proves the absolute bound.

For the deficiency-sensitive estimate retain the separate terms of \(C/h\). When \(h\ge d\) we have \(p\le12h^3+Eh^2\); when \(h<d\), \(p\le12d^4/h+Eh^2\). The second non-excess term gives \(T\ll d^8\). In the first branch use \(h<dp^2/T\) and \(p^3<4N/(dT)\) to obtain \(T^3\ll d^3p^5\) and hence \(T\ll d^{2/7}N^{5/14}\). The excess term gives \(T^2\ll E d^2 p^3\) and hence \(T\ll (dEN)^{1/3}\).

## What remains at the balanced scale

For an odd weird candidate with \(T\gg N^{2/5}\) and \(E=o(N^{1/5})\), R267 and the absolute bound here now force the larger base to have exponent **exactly two**, even without assuming bounded deficiency. The smaller base has exponent at least two. If the remaining cofactor has bounded deficiency, R267 forces that exponent also to equal two. This removes the square–singleton alternative at the balanced scale, not all square–singleton candidates. Two squared blocks, a single dominant block, and extensive smaller factors remain viable branches of the reduction. The theorem is a bound and does not certify any divisor-sum representation.

Director size-balance synthesis of the prior resultant and R267, with independent [Team Nonexistence audit](singleton-pair-resultant-audit.md). No claim of novelty outside this research record. [Exact controls](check-singleton-pair.py).
