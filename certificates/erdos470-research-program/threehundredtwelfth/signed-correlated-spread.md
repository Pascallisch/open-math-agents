# Correlated prime powers at small signed excess

Let \(H=M p^2q^4r^2\) be odd with distinct primes \(p<q<r\) all coprime to \(M\). Consider any sequence with \(p\to\infty\) and \(M\le p^{1+o(1)}\). Write \(\Delta=\sigma(H)-2H\). If
\[
 -p^{1-\gamma}\le\Delta,\qquad \max(\Delta,0)\le p^{5/4+o(1)}
\]
for some fixed \(\gamma>0\), then
\[
                   r\le p^{13/3+o(1)} .
\]
This includes every fixed signed deviation and a growing range of positive excesses in this same height pattern. There is no rank or height restriction on \(M\), apart from its size. It does not show that a hypothetical odd weird number has this pattern or excess size.

## Signed preliminary bounds without a finite exponent enumeration

For each of the three unitary prefixes \(C=M,A=Mp^2,B=Aq^4\) and complementary tail \(W=H/C\) with least prime \(t\), one has exactly
\[
 2C-\sigma(C)=2C(1-I(W)^{-1})-\frac{\Delta}{WI(W)},\qquad I(W)=\frac{\sigma(W)}W.
\]
The main term has size \(C/t\) up to absolute factors by the bounded number of fresh blocks and \(I(W)\ge1+1/t\). The error is smaller by a factor \(O(|\Delta|t/H)\). All three prefixes are therefore deficient for large \(p\), with respective deficits \(d\asymp M/p\), \(d_1\asymp A/q\), \(d_2\asymp B/r\). In particular \(M\gg p\), \(A=p^{3+o(1)}\) and \(d=p^{o(1)}\).

Suppose \(r\ge p^{13/3+\varepsilon}\) along a subsequence, for fixed \(0<\varepsilon<1/6\). Use \(j=2B-d_2r\), \(k=d_1q-2A\), \(h=dp-2M\). The signed square relations are
\[
   d_2=j(r+1)-\Delta,\qquad j(r^2+r+1)=2B+\Delta r.
\]
Freshness gives \(j\ne0\), and \(r>|\Delta|+1\) with \(d_2>0\) forces \(j>0\). The second relation with \(j\ge1\) and \(|\Delta|=o(r)\) gives \(r^2\ll B\) and \(jr^2\asymp B\). Also \(k\ne0\) by freshness and \(d_2=d_1+kP_3(q)\), where \(P_3(q)=1+q+q^2+q^3\gg d_1\). Hence \(k\ge1\), \(d_2>q^3\), and \(r<2Aq\) since \(j>0\).

Apply the [positive quotient inequality](../threehundredninth/signed-positive-quotient-gate.md). Its \(r^2<4Aq\) alternative fails as \(r/q>1\) and \(r/A\to\infty\). The other term \(2\max(\Delta,0)q/r=o(Ar)\), thus \(q^4\ll Ar\). Together these give \(q^3\ll A^2\), so \(q\le p^{2+o(1)}\).

Put \(T=q-1\) and \(S=\sigma(A)<2A\). Multiplication of the signed square relation by \(jT^2\) and reduction by \(Tjr\equiv S-(j-\Delta)T\bmod q^4\) gives
\[
        q^4\mid F=S^2-(j-\Delta)TS+j^2T^2.
\]
The congruence for \(Tjr\) is from \(Td_2\equiv S\bmod q^4\), with no division modulo \(q^4\). Moreover \(S^2-jTS+j^2T^2\ge3S^2/4\). If \(\Delta<0\), then \(|\Delta|q=o(S)\) from \(S\asymp A\) and the preliminary upper bound on \(q\), so \(F>0\) in this case as well. Upper bound \(F\) by \(O(A^2+j^2q^2+\max(\Delta,0)Aq)\). Since \(j r^2\ll A q^4\), this gives at least one of
\[
 q^2\ll A,\qquad r^2\ll A q^3,\qquad q^3\ll A\max(\Delta,0).
\]
In the second case \(q^4\ll Ar\) gives \(r^5\ll A^7\), so \(r\le p^{21/5+o(1)}\). In the last case \(q\le p^{17/12+o(1)}\), so \(r^2\ll A q^4\) gives \(r\le p^{13/3+o(1)}\). Both contradict the assumed fixed gap. Thus
\[
    p^{3/2-\eta/2-o(1)}\le q\le p^{3/2+o(1)},\qquad
    r\le p^{9/2+o(1)},\qquad \eta=1/6-\varepsilon,
\]
where the upper bound on \(r\) uses \(r<2Aq\) and the lower bound on \(q\) uses \(r^2\ll A q^4\).

## Coupled errors and the integer contradiction

With these scales \(d=o(d_1)\), \(d_1=o(d_2)\), so \(h\asymp dp^2/q\), \(k\asymp dp^3q/r\) by the exact geometric recurrences, and \(2M=dp-h\sim dp\). Define \(w,\ell,H_0,L_0,u,v,a,b\) exactly as in [R310](../threehundredtenth/first-prime-short-offset.md) and [R311](../threehundredeleventh/two-integer-corner.md):
\[
 w=dp^2-hq-(d+h)(p-1),\quad \ell=hw-2d(M-d),\quad
 H_0=dp^2/q,\ L_0=H_0^2/p,\ (u,v,a,b)=(p/q,q/p^2,q^3/p^5,k/H_0).
\]
In particular \(\ell\) is an integer without a sign hypothesis. The relation \((p+1)w=dq+d+h-k\) gives \(w\sim dq/p\). The same expansion of the first two geometric recurrences as in R311 now gives
\[
 \ell/L_0=1-2u+3v-a-b+O(p^{-1+3\eta/2+o(1)}),
 \qquad d k^2/(j L_0)=1-u+O(p^{-1+\eta+o(1)}).
\]
For the first formula the two exact rational normalizations of \(h,w\) in R311 are unchanged. All cross products fit the stated error using \(u\le p^{-1/2+\eta/2+o(1)}\), \(v,a\le p^{-1/2+o(1)}\), and \(b\le p^{-1/2+\eta+o(1)}\). For the second, \(kq^3/(jr)\) has signed numerator \(1+1/r+(-\Delta-d_1)/(jr)\) and denominator \(1+1/q+1/q^2+1/q^3\). Its error is \(O(1/q+r/q^5+|\Delta|/r)\). Also \(jr^2=(2B+\Delta r)/(1+1/r+1/r^2)\) differs relatively from \(2B\) by \(O((1+|\Delta|)/r)\), since \(jr^2\asymp B\). These errors fit \(O(p^{-1+\eta+o(1)})\). Thus \(\ell\sim L_0>0\).

Unlike R311, keep the powers of \(q,r\) correlated. With \(z=\log r/\log p\), \(j L_0\asymp d^3p^6q^2/r^2\). Therefore
\[
 jL_0(u+v+a)\ll p^{17/2-2z+o(1)},\qquad
 jL_0 b\ll p^{13-3z+o(1)}.
\]
Indeed the three former numerators, ignoring \(d=p^{o(1)}\), are \(p^7 q,p^4 q^3,pq^5\); the latter is \(p^7 q^4\). These all use \(q\le p^{3/2+o(1)}\). The displayed expansion errors are \(o(u)\), because \(u^{-1}\le p^{1/2+o(1)}\) and \(\eta<1/6\). Consequently \(d k^2-j\ell=o(1)\), and that integer is zero.

Divide the difference of the two expansions by \(u\). For \(X=q^2/p^3=d^2/L_0\) this yields
\[
                1+(k/d-3)X+X^2=O(p^{-1/2+3\eta/2+o(1)}).
\]
Since \(k>0\), the left is at least \(1-3X+X^2\). Hence \(X\) is bounded above and bounded away from zero, after which \(k/d=O(1)\) follows. Replacing \(X=d^2/L_0\) by \(d^2/\ell\) costs at most \(O(p^{-1/2+\eta+o(1)})\). Now \(\ell\asymp d^2=p^{o(1)}\), so multiplying by \(\ell^2\) forces exactly \(\ell^2+(dk-3d^2)\ell+d^4=0\). The third divisibility of R311 is purely in \(p,d,h,k,\ell\), requiring no value of \(\Delta\). Its modulus \(d^3+\ell h\ge h\gg p^{1/2-o(1)}\) exceeds the absolute size of \(d^3\ell k-2d^6\), which is at most \(p^{o(1)}\). It gives \(\ell k=2d^3\), leaving \(\ell^2-3d^2\ell+3d^4=0\), impossible.

This narrows the largest-prime spread at nonzero positive excess for the specified complete height pattern. The restricted height pattern and the unproved general subset-sum gap remain outside the result.

Director derivation. Team Nonexistence independently checked the signed quadratic, the one-sided positive endpoint, the coupled error bounds and the exact integer closure. The replay separates symbolic and formal arithmetic checks from the asymptotic argument.
