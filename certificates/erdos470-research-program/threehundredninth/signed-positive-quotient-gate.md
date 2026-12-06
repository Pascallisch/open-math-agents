# The positive quotient behind the signed last-block congruence

Let \(N=B r^c\) be odd, with a fresh prime \(r\), \(c\ge2\), and strictly deficient \(B\). Fix any other complete block \(Q=q^b\parallel B\), write \(A=B/Q\), \(S=\sigma(A)\), and put
\[
 \Delta=\sigma(N)-2N,\quad d=2A-S,\quad d_2=2B-\sigma(B),
 \quad h=dq-2A,\quad j=2B-rd_2.
\]
If \(Delta>0\), then \(j>0\). The same holds if \(Delta=-D<0\) with \(r>D+1\). Let \(E=\max(\Delta,0)\). Then the following exact signed alternatives hold:
\[
    r^c<4Aq\qquad\text{or}\qquad
    Q<4Ar+\frac{2E q}{r^{c-1}}.                 \tag{1}
\]
These are for every such input block, regardless of the number of other blocks or the size of \(b\).

## An exact integer, not an independence assumption

Write \(P_t(x)=1+x+\cdots+x^t\). The last-block equations give
\[
 jP_{c-1}(r)=d_2+\Delta,\qquad j+r d_2=2B,
 \qquad j r^c=\sigma(B)+\Delta(r-1).
\]
The first gives positivity of \(j\) when \(\Delta>0\); if \(\Delta=-D\) and \(r>D+1\), a negative \(j\) is impossible because \(P_{c-1}(r)\ge r+1\) while \(d_2-D>-D\). Also \(j\ne0\) as \(r\nmid 2B\). Multiplicativity at \(q\) gives
\[
                   (q-1)d_2=S+hQ.
\]
Writing \(T=q-1\), the two equalities imply
\[
                QK=Sr+jT,\qquad K=2AT-hr.       \tag{2}
\]
The right side is positive, so \(K\) is a positive integer. In particular
\[
          Q\le Sr+jT
             <2Ar+\frac{2A Q q}{r^c}+\frac{E q}{r^{c-1}},
\]
using \(S<2A\) and \(j r^c<2B+Er\). Moving the middle term to the left when \(r^c\ge4Aq\) gives (1).

The linear congruences in [R308](../threehundredeighth/signed-last-square-eliminant.md) at several choices of \(Q\) are all reductions of **one** identity \(j=r\sigma(B)-2B(r-1)\). Indeed multiplying \(Sr+jT\equiv0\pmod Q\) by \(P_b(q)\) uses \(TP_b(q)\equiv-1\pmod Q\) and gives \(r\sigma(B)\equiv j\pmod Q\). The complement-specific positive quotient in (2), rather than presumed independence of these congruences, is what yields (1).

For the negative-deficit case there is a further local alternative when \(r\equiv1\pmod q\). Since \(h\equiv-2A\pmod q\), we have \(K\equiv2A(r-1)\pmod q\) and then \(K\ge q\). Repeating the same argument from \(qQ\le Sr+jT\) gives either \(r^c<4A\) or \(q^{b+1}<4Ar\).

## Rank-independent bounds on other repeated blocks

If \(b\ge2\), we have \(q\le\sqrt Q\), so (1), applied to each individual \(Q\) with the same \(B,r,c\), gives
\[
  Q\le\max\left(\sqrt{8Br},\frac{16 B^2}{r^{2c}},
                         \frac{16 E^2}{r^{2c-2}}\right).
\]
If the first alternative of (1) holds, multiply by \(Q/q\ge\sqrt Q\). Otherwise multiply the second alternative by \(Q\) and split the sum \(Q^2<4Br+2E Q q/r^{c-1}\). When \(E=0\), the first entry improves to \(2\sqrt{Br}\) since there is no remaining error term.

Thus if the chosen last block satisfies \(r^c\ge\sqrt N\), in the negative-deficit case every other repeated block is at most \(\max(2N^{3/8},16)\). In the positive case the same exponent holds with absolute constants when \(E\le N^{7/16}\): use \(B^2/r^{2c}=N^2/(r^c)^4\le1\), \(\sqrt{Br}\le N^{3/8}\), and \(E^2/r^{2c-2}\le N^{7/8-1+1/c}\le N^{3/8}\). If a least odd weird number exists, its proper unitary divisor \(B\) is deficient. Any semiperfect proper divisor would make it semiperfect, and an abundant nonsemiperfect proper divisor would contradict leastness. A perfect divisor is semiperfect. The positive-excess conclusion therefore applies to a least odd weird number **if** it has the stated small excess and large repeated block. Neither of those extra conditions has been proved in general.

## A ceiling and a floor for the high-spread tail

Suppose \(\Delta=-D\), still with \(r>D+1\). If \(P_{b-1}(q)>d\), then \(h>0\): \(h\ne0\) by freshness and \(d_2=d+hP_{b-1}(q)>0\), excluding a negative \(h\). This gives \(r<2AQ/d_2<2A q/h\) (the weaker nonstrict geometric bound suffices), so if \(r\ge q^2\) then
\[
  0<q-2A/d=h/d<1,qquad q=\left\lceil2A/d\right\rceil .
\]
Also \(0<2B/d_2-r=j/d_2<1/P_{c-1}(r)\le1\), so always
\[
                  r=\left\lfloor2B/d_2\right\rfloor
]
in the signed negative case under discussion. Later steps must still verify primality, freshness and the exact original equation; the inverse formulas are only necessary.

At the high-spread \((2,4,2)\) profile remaining in R308 let \(A=M p^2\), \(y=\log q/\log p\), and \(z=\log r/\log p\). Along a sequence with \(z\ge4+\epsilon\), we have \(\log A/\log p\le3+o(1)\), \(y\le2+o(1)\), and \(r^2\gg Aq\). Thus (1) implies \(4y\le3+z+o(1)\). Combine with the R308 alternative \(y\le3/2\) or \(z\le(3+3y)/2\) in the limit. The resulting upper bound is \(y\le9/5\), improving the earlier bound \(y\le2\) in this branch. Moreover \(P_3(q)>d\) because \(d\ll A/q\) and \(q\ge p\), and \(r\ge q^2\) for large \(p\) by the fixed logarithmic spread margin. Both inverse formulas apply, so for a chosen actual \(M,p\) in this profile there is now at most one candidate pair \(q,r\).

This does not improve the whole-regime \(r\le p^{9/2+o(1)}\) bound, exclude lower-spread profiles, or settle existence. Director derivation and independent Team Nonexistence audits of the positive quotient, both signed cases, the fixed-rank-free bounds and high-spread inverse. [Exact controls](check-quotient.py).
