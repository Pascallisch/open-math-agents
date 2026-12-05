# Two prime powers above a deficient rational cofactor

Let \(p<q\) be odd primes and let \(A,X,a,b\) be positive integers with \(A<2X\) and \((2X,pq)=1\). Write \(P=p^a,\ Q=q^b\) and \(I(n)=\sigma(n)/n\). Suppose
\[
 A I(PQ)>2X,\qquad A I(PQ/p)<2X,\qquad A I(PQ/q)<2X.
\]
Then
\[
                       P Q < (64X)^8.
\]
In particular this applies after deleting two whole prime-power components from any odd primitive abundant integer with remaining cofactor of reduced abundancy \(A/X\). No bound on the number of primes in that cofactor is required.

## Proof

Put \(D=2X-A,\ \lambda=Dp-2X\), and
\[
 J=Apq-2X(p-1)(q-1)=2X(p-1)-\lambda q.
\]
Saturating both prime powers gives \(J\ge1\). Also \(2X(p-1)^2<Ap^2\), so \(p<4X/D\). Coprimality rules out \(\lambda=0\).

If \(\lambda>0\), then \(q<2X(p-1)/\lambda\le4X^2\). The last inequality follows from \(p\le2X+\lambda\le 2X\lambda+1\). If \(\lambda<0\), deficiency after removing the whole \(q\)-block gives \((2X-Dp)P<A\), so \(P<2X\). The primitive \(q\)-crossing starting from this deficient prefix gives \(q<2XP<4X^2\). In detail, write \(y=2XP,\ x=A\sigma(P)\), so \(c=y-x\ge1\). The strict crossing at exponent \(b\) is equivalent to \((y-cq)Q>x\), whence \(y-cq\ge1\) and \(q<y\). Deficiency at the preceding exponent yields \((y-cq)Q/q<x\). This also proves, for either sign of \(\lambda\),
\[
                      Q<2XqP,\qquad P<2XpQ.                    \tag{1}
\]
The second inequality interchanges the primes.

Abundance or deficiency at any level is determined by the sign of \(JPQ-A(pP+qQ-1)\), using the corresponding powers \(P,Q\) and allowing power one. Applying this to the two immediate deletions gives
\[
 1\le J<A(p/Q+pq/P),\qquad 1\le J<A(pq/Q+q/P).                \tag{2}
\]
This preliminary reduction and its ninth-power bound are due to the director.

Set \(T=64X\). We have \(p<T,\ q<T^2,\ 2A<T\). If \(Q<2Ap\), then by (1) we get \(PQ<2XpQ^2<T^6\). If \(Q\ge2Ap\) and \(P\ge2Aq\), (2) gives \(P,Q<2Apq\), hence \(PQ<T^8\).

It remains to treat \(P<2Aq<Tq\). Suppose \(PQ\ge T^8\). By (1), \(PQ<TqP^2<T^3q^3\), so \(q>T^{5/3}\). The case \(\lambda<0\) already gave \(P<2X\), which would give \(PQ<T^5\). Thus \(\lambda>0\) and \(q<Tp/\lambda\le Tp\). If \(a\ge4\), then \(p^4\le P<Tq<T^2p\), contradicting \(q>T^{5/3}\). If \(a\le2\), then \(PQ<Tq p^4<T^7\). If \(b\ge4\), then \(q^4\le Q<TqP<T^2q^2\), again impossible. If \(b\le2\), then \(PQ<Tq^3<T^7\). Only \(a=b=3\) remains.

Now \(pq\ge T^{8/3}\), \(q<Tp\) and \(p<T\), giving \(p>T^{5/6}\) and \(0<\lambda<T^{1/3}\). As \(2X=T/32\) and \(T\ge64\), \(D=(2X+\lambda)/p<T^{1/6}\). Equation (2) implies
\[
 0<J<A(p/q^2+q/p^3)<2T^{1/2}.
\]
Set \(U=Jp^3-Aq\). Abundance implies \(Uq^3>A(p^4-1)>0\), while (2) gives \(U<A p^4/q^2\). Define \(H=D^2p^3-A\lambda q\). Eliminating \(\lambda q\) from the formula for \(J\), and writing \(A=Dp-(D+\lambda)\), gives the exact identity
\[
 H=D(D+\lambda)p^2+A\big((D+\lambda)p-\lambda+J\big).
\]
The last bracket is positive. Since \(q^2>p^3\) and \(A<Dp\),
\[
 0<\lambda U<\lambda Dp^2<H.
\]
Also \(H<2D(D+\lambda)p^2+DpJ\), so
\[
 H/p^3<2T^{-1/2}+2T^{-1/3}+2T^{-1}<1
\]
for \(T\ge64\). This places the integral multiple
\[
                H-\lambda U=(D^2-\lambda J)p^3
\]
strictly between zero and \(p^3\). This contradiction finishes the proof.

## A rational family at eighth-power scale

Consider integers \(p\equiv5\pmod {12}\), with
\[
 X=(5p-3)/2,\quad A=5p-8,\quad q=((5p-3)(p-1)-1)/3.
\]
Here \(D=5,\lambda=3,J=1\), \(A/X\) is reduced, and \(X\) is odd. The two polynomial factors have the required signs at \((a,b)=(4,2)\) for all sufficiently large \(p\). Indeed define
\[
 G(P,Q)=1-A\left(p/Q+q/P-1/(PQ)\right).
\]
At \(P=p^4,\ Q=q^2\), the limits of \(G(P,Q),G(P/p,Q),G(P,Q/q)\) as \(p\to\infty\) are \(1,\ 1-25/3,\ 1-3\), respectively. Moreover \(p^4 q^2/X^8\to(25/9)(2/5)^8>0\). Integer parameters can therefore attain this order without an extra hypothesis. Whenever \(p,q\) are prime, these are genuine minimal rational crossings. Infinitude of such simultaneous prime values and realization of \(A/X\) by the abundancy of an odd integer remain unproved. The accompanying check gives actual prime cases of increasing sizes.

## Related primary results

G. L. Cohen's *On primitive abundant numbers*, Theorem 3, bounds the largest component \(R\) of a primitive rational \(y/x\)-abundant integer \(m\) by \(R<(ym/(2R))^2\). The proof also bounds \(R/\operatorname{base}(R)<ym/R\). Apply this with \(m=PQ\) and \(y/x=2X/A\) in lowest terms. This controls the larger component in terms of the other. Shapiro's fixed-rank theorem gives qualitative finiteness under the coprimality condition on the numerator of the level. [Cohen, pp. 128–129](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C3E55991ACF52C8895A6AAD10D934CE0/S1446788700019819a.pdf#page=6) · [Shapiro 1949](https://doi.org/10.1090/S0002-9904-1949-09238-8) · [Shapiro 1968](https://doi.org/10.1002/cpa.3160210202).

Pace P. Nielsen's *An upper bound for odd perfect numbers*, Theorem 1, gives \(m<(v+1)^{4^r}\) for odd \(m\) of rank \(r\) satisfying the fixed equality \(I(m)=u/v\). Yong-Gao Chen and Cui-E Tang's Theorem 2.1 gives \(m<(v+1)^{4^r-2^r}\) under the same equality. Nielsen's subsequent *Odd perfect numbers, Diophantine equations, and upper bounds*, Lemma 1.5, includes general odd integer bases in the equality problem. These explicit equality bounds concern a different denominator from the reduced threshold \(2X/A\) crossed here. No direct published two-block bound at a strict rational crossing was identified in this source check. [Nielsen 2003, Theorem 1](https://www2.math.ethz.ch/EMIS/journals/INTEGERS/papers/d14/d14.pdf#page=4) · [Chen and Tang 2014, Theorem 2.1](https://doi.org/10.1017/S0004972713000488) · [Nielsen, Lemma 1.5](https://mathdept.byu.edu/~pace/BestBound_web.pdf#page=5).
