# A prescribed prime support at fixed signed shift

Suppose \(X,K>0\) and \(XB-K\sigma(B)=1\). On a prescribed nonempty support \(S\), assume \(p\nmid X\) for each \(p\in S\). The equation itself forces \((B,K)=1\). For a divisor \(C\) made of already fixed whole components, write \(T\) for the bases of the remaining nonempty tail, \(R=\prod_{p\in T}p\), \(F=\prod_{p\in T}(p-1)\) and \(u_p=p^{-e_p-1}\). The director's proof follows from the exact equations
\[
 J=K\sigma(C)R-XCF=K\sigma(C)R\left[1-\prod_{p\in T}(1-u_p)\right]-CF/B.
\]
Since \(CF<B\), \(J>-1\). It cannot be zero, since the largest \(p\in T\) divides \(R\) but is prime to \(XCF\). Thus \(J\ge1\) and \(J<K\sigma(C)R\sum_{p\in T}u_p\). With \(k=|S|\) and \(m=\min_{p\in T}p^{e_p+1}\), this gives \(m<kXC\prod_{p\in S}p\), since \(KI(C)<X\). The next enlarged \(C\) is less than \(kX(\prod_{p\in S}p)C^2\). Iteration proves \(B<(kX\prod_{p\in S}p)^{2^k-1}\). The increasing order of \(p^{e_p+1}\) is unique, because powers of distinct prime bases cannot agree. At the last prime the inversion is \(Jp^e=K\sigma(C)-(p-1)\). These statements verify the recursive support enumeration. [Director's exact code](fixed_palette.py) · [Output](palette.txt).

In the \(3003^2\) family with exactly two distinct exterior primes above \(Y=18034354\), the support of the stationary \(B\) lies in \((V,Y]\), \(V=9018009\). Here \(X=22022,\ K=22021,\ B\) is a square. Since \(1+k/Y<I(B)<1+1/K\), one has \(k\le818\). At \(k\ge3\) we have \(B>V^6\), and the earlier independent bound is \(k\ge410\). The elementary Bonferroni inequalities for \(1-\prod(1-u_p)\), with
\[
 1-\frac{XF}{KR}=1-\prod_{p\in S}(1-u_p)-\frac{F}{KRB},
\]
give a lower error greater than \(-\binom{818}{2}/V^6-1/(KV^6)>-6.3\cdot10^{-37}\), and upper error below \(818/V^5<1.4\cdot10^{-32}\), after subtracting \(\sum_{e_p=2}p^{-3}\). The bounds use the upper support cutoff \(Y\). A stationary cofactor of the general scalar equation can have larger primes. [Stationary lower rank and character restrictions](stationary-exponents.md) · [Scope of the two-prime family](two-patterns.md).

## Recovering one unspecified prime or two exponent indicators

Write \(D=1-XF/(KR)\) on the full support. The positivity already proved and the product union bound give \(0<D<d_*=818/V^3<1/Y\). Delete any one prime \(t\) from the support, leaving only the identities of the other primes, with their exponents unspecified. Let
\[
              G=\frac{X}{K}\prod_{r\in S\setminus\{t\}}(1-1/r).
\]
Then \(G(1-1/t)=1-D>1-1/t\), so \(G>1\). We obtain
\[
 0<\frac{G}{G-1}-t=\frac{tD}{G-1}<
 \frac{Y^2 d_*}{1-Yd_*}<0.000363.
\]
Thus \(t=\lfloor G/(G-1)\rfloor\), independently of every exponent. If the quotient is an integer, the prescribed support extension is impossible. A change of a single prime between two stationary supports of the same size is likewise impossible.

On a fixed support let \(A\subseteq S\) be the primes with exponent exactly two. Its sum \(\sum_{p\in A}p^{-3}\) lies in a fixed interval of length less than
\[
 \frac{818}{V^5}+\frac{\binom{818}{2}}{V^6}+\frac1{KV^6}
 <1.372\cdot10^{-32}<\frac3{Y^4}.
\]
A single membership change alters the sum by at least \(Y^{-3}\). Swapping two distinct primes alters it by more than \(3/Y^4\), by integrating \(3x^{-4}\) between them. Two additions or two removals have still larger effect. Distinct possible masks therefore have binary Hamming distance at least three. Consequently any \(k-2\) known indicators determine the last two, and the disjoint radius-one Hamming balls give at most \(\lfloor2^k/(k+1)\rfloor\) possible masks. Coordinatewise comparable sorted masks of the same size also cannot both occur: each strict coordinate contributes at least the same single-exchange gap, with all changes of the same sign.

## Arbitrary nonzero signed shift

The same argument applies to \(XB-K\sigma(B)=c\ne0\). The exact expression for \(J\) now ends in \(-cCF/B\).

For \(c>0\) retain \(p\nmid X\) on the support. If \(J<0\), then \(J\le-1\) forces \(B/C<cF\), already bounding the remaining product. The case \(J=0\) is excluded by the largest remaining prime. For \(J>0\), the earlier smallest-atom estimate remains valid. With \(L=\max(c,kX)\prod_{p\in S}p\), this gives \(B<L^{2^k-1}\): an early bound \(B<cFC\) is also smaller than \(L C^2\), and the other updates follow the same recurrence.

For \(c<0\), \(J>0\) automatically, so no coprimality with \(X\) is needed. Put \(L=(kX+(k+1)|c|)\prod_{p\in S}p\). If at least two bases remain then \(m<B/C\), by considering the smallest remaining base and one other prime power. Since \(K\sigma(C)<(X+|c|)C\), this gives
\[
             mJ<kK\sigma(C)R+|c|F<LC.
\]
At the last prime \(Jp^e=K\sigma(C)+|c|(p-1)<LC\). Thus \(B<L^{2^k-1}\) also for negative shift. Positive-shift fixed-palette finiteness without the coprimality condition fails at \(X=2,K=1,c=1\), attained by every power of two. This is an elementary fixed-support extension of the director's unit-shift recursion.
