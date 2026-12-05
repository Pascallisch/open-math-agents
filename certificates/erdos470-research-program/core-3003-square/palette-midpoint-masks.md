# Recovering the midpoint and separating the squared-prime sets

Let \(V=9\,018\,009\), \(Y=18\,034\,354<2V\), \(X=22\,022\), \(K=X-1\). Suppose \(XB-K\sigma(B)=1\), every exponent of \(B\) is positive and even on its support \(S\), and \(S\subset(V,Y]\) consists of \(410\) to \(818\) primes. Fix a common bare support \(R\) to which precisely two primes \(m-h,m+h\) are added, with \(1\le h\le1000\). The integer midpoint \(m\) and half-gap \(h\) have opposite parity. There is no consecutivity assumption on \(R\).

**Midpoint and square-changing bound.** The primes in \(R\) determine \(m\). If two solutions with this \(R\) have distinct half-gaps \(h<j\), at least \((j^2-h^2)/4\) members of \(R\) have exponent exactly two in the larger-gap solution and exponent at least four in the smaller-gap solution. Thus specifying the exponent-two indicators on \(R\) uniquely determines a possible pair of fresh primes. At successive permissible half-gaps \(h,h+2\), at least \(h+1\) such changes are required.

Put \(F=\prod_{p\in S}(p-1)\), \(A=\prod_{p\in S}p\), \(u_p=p^{-e_p-1}\), and \(D=1-XF/(KA)\). The stationary equation gives
\[
 D=1-\prod_{p\in S}(1-u_p)-F/(KAB).
\]
The integer \(KA-XF>-1\), because \(F<B\). The largest prime of \(S\) divides \(A\) and is coprime to \(XF\), so this integer is positive. The strict upper bound uses the actual reciprocal sum over **all** bases:
\[
 0<D<\sum_{p\in S}p^{-3}
 < V^{-2}\sum_{p\in S}p^{-1}<\delta,\qquad \delta=\frac1{K V^2}.
\]
Indeed \(\sigma(B)/B=\sum_{d\mid B}1/d\ge1+\sum_{p\in S}1/p\), whereas \(XB-K\sigma(B)=1\) gives \(\sigma(B)/B<1+1/K\).

Set \(G=(X/K)\prod_{r\in R}(1-1/r)\) and \(z_h=(m^2-h^2)/(2m-1)\). The exact identity \(1-D=G(1-1/z_h)\) and \(D<1/z_h\) imply \(G>1\). Here \(z_h\le Z=Y^2/(2Y-1)\), since \(pq/(p+q-1)\) increases in each input. For \(z=G/(G-1)\) we have
\[
 0<z-z_h=\frac{D z_h^2}{G-D z_h}
 <\epsilon=\frac{\delta Z^2}{1-\delta Z}<0.000045403.
\]
Since
\[
 m-(2z-\tfrac12)=\frac{h^2-1/4}{m-1/2}-2(z-z_h),
\]
the difference is strictly between \(-0.000091\) and \(0.111\). In particular \(m=\lfloor2z\rfloor\), equivalently the nearest integer to \(2z-1/2\).

Once \(m\) is known, \(h^2\) lies strictly between \(m^2-(2m-1)z\) and that value plus \((2m-1)\epsilon\), a width below \(1637.622\). The spacing between \(h^2\) and \((h+2)^2\) is \(4h+4\). Two distinct feasible half-gaps hence cannot both be at least 409. A feasible half-gap at least 411 is isolated even from all smaller possibilities. There can be small-gap ambiguities at the level of this inequality. For example, \(m=18\,032\,394\) has prime pairs at \(h=13,25\), and \(m=18\,032\,441\) has prime pairs at \(h=12,30\). For each midpoint separately the checker supplies a common rational \(G\) with both pair defects between 0 and \(\delta\). These controls test the inequality. Their \(G\)'s are planted rationals.

For the stronger statement let \(\Delta=j^2-h^2>0\), and let \(s\) count the directed changes to squared status on \(R\). Write \(U=\sum_{e_p=2}p^{-3}\). Elementary Bonferroni inequalities and \(B>V^6\) give simultaneously
\[
 -L<D-U<H,\quad
 L=\binom{818}{2}V^{-6}+(K V^6)^{-1},\qquad H=818 V^{-5}.
\]
The positive side permits every nonsquared coordinate to contribute \(p^{-5}\). The negative side accounts for pair products and the stationary correction. Therefore the comparison of **two** defects incurs one \(H\) and one \(L\), with \(\eta=H+L<1.372\times10^{-32}\). Subtraction at the same midpoint gives
\[
 \frac{(2m-1)\Delta}{m^4}
 <
 D_j-D_h=\frac{G(2m-1)\Delta}{(m^2-h^2)(m^2-j^2)}
 < \frac{s}{V^3}+\frac{2}{(m-1000)^3}+\eta .
\]
For the last inequality, the other directed changes and the smaller-gap fresh squares only decrease the difference. Multiply by \(m^3\). We have \(\Delta/m<1/9\), \(2(m/(m-1000))^3<2.001\), and \(\eta m^3<10^{-9}\). Also \(m/V<2\). It follows that \(8s>2\Delta-4\). Since \(j,h\) have the same parity, \(\Delta\) is divisible by 4. Integrality gives \(s\ge\Delta/4\), as claimed.

The absolute constants, prime controls at both midpoint parities and signed errors have an exact rational replay. Run \(\texttt{python palette-midpoint-check.py}\). [Source](palette-midpoint-check.py) · [Receipt](palette-midpoint-check.txt) · [Stationary cubic-error proof](fixed-palette-audit.md)
