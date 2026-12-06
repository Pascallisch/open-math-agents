# The cubic–square discriminant closes the fixed-deficiency extremal pair

Let \(N=A p^a q^b\) be odd abundant with complete blocks at distinct primes \(p<q\). Assume \(d=2A-\sigma(A)>0\), and put \(E=\sigma(N)-2N>0\) and \(T=\min(p^a,q^b)\). At fixed \(d,E\) the estimates, with constants independent of both heights and of the rank of the cofactor, are
\[
T=O_{d,E}(N^{1/3})\quad (b\ge2),\qquad
T=O_{d,E}(N^{5/14})\quad\text{in general}.
\]
If \(d\equiv E\equiv2\pmod4\), the general estimate is also \(O_{d,E}(N^{1/3})\). These are bounds on the two selected blocks, not assumptions that such a cofactor must exist.

## A finite gap for the cubic–square first-error branch

Use the notation and exact estimates of [R269](../twohundredsixtyninth/square-pair-symmetric.md). When \(b\ge2\), \(T>2E\), \(H=Ap^a\) is deficient, and if \(h=dp-2A<0\) then \(T^3<2N\). The possible remaining cases have \(h>0\), \(dp/4<A<dp/2\), and one of \(Aq/p^a,Ap/q^b\) exceeds \(1/15\). Exact saturation gives
\[
0<\sigma(A)pq-2A(p-1)(q-1)=2A(p-1)-hq .
\]
Thus in the first-error branch
\[
p^a\le15Aq<30 A^2(p-1)/h<(15/2)d^2 p^3/h .
\]
For \(a\ge4\), the entire \(p^a\) is consequently bounded in terms of \(d\) alone. For \(a=3\), \(1\le h<8d^2\).

For this cubic branch with \(b=2\), put
\[
W=\sigma(Ap^3)=d(p^4-1)-h(p^3+p^2+p+1),\qquad
L=2Ap^3-W=d+h(p^2+p+1).
\]
The exact excess equation is \(Lq^2-Wq-W+E=0\), so
\[
D=(W+2L)^2-4L(L+E)
\]
is a nonnegative square. Write \(k=W+2L-\sqrt D\), a positive integer. Suppose \(E\le p^2\) since otherwise \(p<\sqrt E\). Uniformly for large \(p\) in terms of \(d\), \(W\gg_d p^4\), \(L\ll_d p^2\), giving \(1\le k\le4L(L+E)/W=O_d(1)\). The square identity is
\[
4LE=F_k(p),\qquad F_k(x)=2k(W(x)+2L(x))-k^2-4L(x)^2 .
\]
The fourth-degree coefficient of \(F_k\) is \(2kd-4h^2\). If negative, \(F_k(p)<0\) for sufficiently large \(p\). If zero, the cubic coefficient is \(-2kh-8h^2<0\), with the same consequence. If positive, \(F_k(p)\gg_d p^4\), and then \(E\gg_d p^2\). There are only finitely many \(h,k\) in terms of \(d\), so all cutoffs are effective. This proves
\[
p=O_d(1+\sqrt E)
\]
in the exact first-error cubic–square branch, even if \(E\) itself varies. It does not exclude all cases of \(Ap^3q^2\) when the second error is dominant.

## Put the branches together

For \(b\ge2\), one singleton at the smaller base gives \(T^3<4N\) from R267, and two squares give \(T=O_{d,E}(N^{1/3})\) by R269. With \(a\ge3\) the second-error estimate of R269 already gives \(T=O_d(N^{1/3})\). If \(b\ge3\) and the first error dominates, \(q^b\ge q^3\) gives \(N\gg_d(p^a)^3\) for all \(a\ge2\); with the second error and \(b\ge3\), \(p\ll d\) when \(a=2\). Everything else with \(b\ge2\) is covered by the finite first-error branches above. For \(b=1\), [R268](../twohundredsixtyeighth/singleton-pair-concentration.md) gives the uniform \(N^{5/14}\) bound at fixed \(d,E\); only \(a=2\), \(h>0\), can be worse than \(N^{1/3}\). In that orientation the stronger [R255 bound](../twohundredfiftyfifth/reverse-pair-resultant.md) when \(d\equiv E\equiv2\pmod4\) gives \(q=O_{d,E}(p^{7/5})\). Since \(A\asymp_d p\) here and \(N\asymp_d p^3q\), this yields \(T\le q=O_{d,E}(N^{7/22})\), which is stronger than needed. Finite smaller cases are absorbed into the fixed-parameter constant.

## Concentration at the earlier scale forces growing deficiency

There is also a consequence without fixing \(d\). Along an unbounded sequence of odd weird candidates with \(E=o(N^{1/5})\) and \(T\gg N^{2/5}\), R267–R268 force \(b=2\), \(a\ge2\), \(A\asymp N^{1/5}\), \(p^a,q^2\asymp N^{2/5}\), and \(h>0\). For \(a\ge3\), \(p\ll N^{2/15}\) implies \(d>2A/p\gg N^{1/15}\). For \(a=2\), the two-square bound of R269 gives either \(d\gg N^{1/10}\) or \(d\gg N^{1/10}/\sqrt E\). Thus in this regime
\[
d\gg\min(N^{1/15},N^{1/10}/\sqrt E).
\]
At fixed excess this gives a power lower bound on the cofactor deficiency, not a guarantee of a deficient cofactor with small deficiency in the first place. Widely distributed prime blocks and a single dominant block remain unaddressed by this step.

Director discriminant and synthesis. [Independent Team Nonexistence audit](cube-square-discriminant-audit.md) and [exact symbolic and divisor-sum controls](check-cube-square.py). Earlier component results are credited at their links. No external priority claim.
