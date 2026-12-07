# Two prime powers above a deficient rational cofactor

Let \(p<q\) be odd primes and let \(A,X,a,b\) be positive integers with \(A<2X\) and \((2X,pq)=1\). Write \(P=p^a,\ Q=q^b\) and \(I(n)=\sigma(n)/n\). Suppose
\[
 A I(PQ)>2X,\qquad A I(PQ/p)<2X,\qquad A I(PQ/q)<2X.
\]
Then
\[
                       P Q < 4096X^8.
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

First consider \(X\ge16\) and set \(T=4X\). We have \(p<T,\ q<T^2,\ 2A<T\). If \(Q<2Ap\), then by (1) we get \(PQ<2XpQ^2<T^6\). If \(Q\ge2Ap\) and \(P\ge2Aq\), (2) gives \(P,Q<2Apq\), hence \(PQ<T^8\).

It remains to treat \(P<2Aq<Tq\). Suppose \(PQ\ge T^8\). By (1), \(PQ<TqP^2<T^3q^3\), so \(q>T^{5/3}\). The case \(\lambda<0\) already gave \(P<2X\), which would give \(PQ<T^5\). Thus \(\lambda>0\) and \(q<Tp/\lambda\le Tp\). If \(a\ge4\), then \(p^4\le P<Tq<T^2p\), contradicting \(q>T^{5/3}\). If \(a\le2\), then \(PQ<Tq p^4<T^7\). If \(b\ge4\), then \(q^4\le Q<TqP<T^2q^2\), again impossible. If \(b\le2\), then \(PQ<Tq^3<T^7\). Only \(a=b=3\) remains.

Now \(pq\ge T^{8/3}\), \(q<Tp\) and \(p<T\), giving \(p>T^{5/6}\) and \(0<\lambda<T^{1/3}\). As \(2X=T/2\) and \(T\ge64\), \(D=(2X+\lambda)/p<T^{1/6}\). Equation (2) implies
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
strictly between zero and \(p^3\). This proves \(PQ<(4X)^8\) for \(X\ge16\). At \(X=1\) even the saturation of the two smallest odd primes is \(15/8<2\). For \(2\le X<16\), the same three elementary cases before the cubic argument give \(PQ<2048X^9<(4X)^8\). In detail the respective upper bounds are \(2048X^6,\ 4096X^8,\ 2048X^9\).

## The explicit constant 4096

The two first cases already give \(2048X^6\) and \(4096X^8\). In the remaining case \(P<4Xq\), suppose \(PQ\ge4096X^8\). From (1) one gets \(PQ<32X^3q^3\), so \(q>2^{7/3}X^{5/3}\). The case \(\lambda<0\) would imply \(P<2X\) and \(PQ<32X^5\). Thus \(q<2Xp/\lambda\). If \(a\ge4\), then \(p^4<8X^2p\) and \(q<4X^{5/3}\), a contradiction. At \(a\le2\) the product is less than \(2Xqp^4<2048X^7\). At \(b\ge4\), \(q^4<8X^2q^2\) contradicts the lower bound on \(q\). At \(b\le2\), \(PQ<4Xq^3<256X^7\). Consequently \(a=b=3\).

Since \(pq\ge16X^{8/3}\) and \(q<2Xp\),
\[
 p>\sqrt8\,X^{5/6},\quad
 0<\lambda<2^{2/3}X^{1/3},\quad
 D<2^{-1/2}X^{1/6}+2^{-5/6}X^{-1/2}.
\]
At \(X=2\) the required \(q\) would exceed 16 while \(q<4X^2=16\). For \(X\ge3\), \(X^{2/3}>2\) and \(2^{-1/2}+2^{-11/6}<1\), hence \(D<X^{1/6}\). Also \(p<3X\), since \(\lambda<(4X)^{1/3}<X\). Thus \(q^2>p^3\), as \(2^{14/3}X^{1/3}>27\). Formula (2) gives the sharper bound
\[
 J<2^{-5/3}X^{-4/3}+2^{-3/2}X^{1/2}<X^{1/2}.
\]
The same integer \(H\) and error \(U\) therefore satisfy \(0<\lambda U<H\) and
\[
 H/p^3<\frac{1}{\sqrt{2X}}+\frac{2^{1/6}}{X^{1/3}}+\frac1{8X}<1\qquad(X\ge8).
\]
This is the same impossible multiple of \(p^3\).

For \(3\le X\le7\), \(D<X^{1/6}<2\), so \(p=2X+\lambda\) and \(0<\lambda^3<4X\). The only prime choices are shown below. The rightmost entry is a strict upper bound from \(\lambda q<2X(p-1)\); its cube is smaller than \(4096X^8\) in each row.

| \(X\) | \(p\) | \(\lambda\) | Strict upper bound on \(pq\) |
|---:|---:|---:|---:|
| 3 | 7 | 1 | 252 |
| 5 | 11 | 1 | 1100 |
| 6 | 13 | 1 | 1872 |
| 7 | 17 | 3 | \(3808/3\) |

This proves the stated constant at every denominator.

## Which exponents can reach eighth-power scale?

Except at \((a,b)=(4,2)\), the stronger uniform bound
\[
                       PQ < (8X)^7
\]
holds, with the primes always ordered \(p<q\). Replace \(A,X\) by their reduced ratio; a bound for its denominator implies the same bound for the initial denominator. Put \(T=8X\) and suppose \(PQ\ge T^7\). If \(X<512\), the result follows immediately from \(4096X^8<T^7\). We may assume \(T\ge4096\). We have \(p<T,\ q<T^2,\ P<TpQ,\ Q<TqP\). The case \(Q<2Ap\) gives \(PQ<T^6\), and \(\lambda<0\) gives \(P<2X\) and \(PQ<T^5\). Hence \(\lambda>0\) and \(q<Tp\).

If \(Q\ge2Ap,\ P\ge2Aq\), then \(P,Q<Tpq\) by (2). At \(a\le3\), \(PQ<Tp^4q<T^7\). At \(a\ge5\), \(p^{a-2}<T^2\), so \(p<T^{2/3}\), \(q<T^{5/3}\) and \(PQ<T^{20/3}\). At \(b=1\), \(PQ<Tpq^2<T^6\), and at \(b\ge3\), \(q^{b-1}<Tp\), so \(q<T\) and \(PQ<T^6\). This leaves \((4,2)\).

It remains to consider \(P<2Aq<Tq\). If \(b\ge4\) then \(q^4\le Q<TqP<T^2q^2\), giving \(q<T\) and \(PQ<T^6\). At \(b\le2\), \(PQ<Tq^3<T^7\). At \(a\le2\), \(PQ<Tq p^4<T^7\). At \(a\ge5\), \(p^{a-1}<T^2\), so \(p<T^{1/2}\) and \(q<T^{3/2}\). Since \(b=3\), this gives \(PQ<Tq^4<T^7\). Only \((3,3)\) and \((4,3)\) remain here.

At \((3,3)\), \(pq\ge T^{7/3}\) and \(p>T^{2/3}\). Also \(D<4X/p=T/(2p)\), \(\lambda<2Xp/q=Tp/(4q)\), and (2) gives \(J<T^2/p^2\). With \(0<U<Ap^4/q^2\) and \(H\) as above, we have
\[
 0<H/p^3<\tfrac12+\tfrac34 T^{-1/3}<1,\qquad
 0<\lambda U/p^3<\frac{T^2p^2}{16q^3}<\frac1{16}.
\]
For the last inequality, \(q^3\ge T^7/p^3\) and \(p<T\). The integer \((H-\lambda U)/p^3=D^2-\lambda J\) must vanish. Since \((A,X)=1\), \(\gcd(D,\lambda)=\gcd(D,2X)\le2\). From \(\lambda\mid D^2\) it follows that \(\lambda\mid\gcd(D,\lambda)^2\), so \(\lambda\le4\). In addition \(J\le D^2<16X^2/p^2<p/4\). The identity for \(J\) now yields \(q>Xp/4>p^{3/2}\), using \(X\ge512,\ p<4X\). Thus \(0<\lambda U<\lambda Dp^2<H\), contradicting the equality.

At \((4,3)\), \(p^4<Tq<T^2p\), so \(p<T^{2/3}\). As \(p^4q^3\ge T^7\) and \(q<Tp\), also \(p>T^{4/7}\), \(pq>T^{19/9}\) and \(q>p^2\). Thus \(\lambda<2Xp/q<D\), since \(Dp>2X\). Define \(U=Jp^4-Aq\). Abundance and (2) yield \(0<U<A p^5/q^2< Dp^2\). With the same \(H=D^2p^3-A\lambda q\) as before, the integer
\[
                  K=(H-\lambda U)/p^3=D^2-\lambda Jp
\]
is positive, since \(H>D(D+\lambda)p^2\). Write \(B=D+\lambda\) for this calculation. Expanding \(H=2DBp^2+[D(J-\lambda)-B^2]p+B(\lambda-J)\), and substituting \(D^2=K+\lambda Jp\), gives
\[
 (K-2\lambda J)p^3=(2K+2D\lambda)p^2+
 [D(J-\lambda)-B^2]p+B(\lambda-J)-\lambda U.                 \tag{3}
\]
For explicit estimates use \(D<T/(2p),\ \lambda<Tp/(4q),\ J<T^2/(8p^3)\). The last inequality follows from \(A<T/4,\ p^2<q<Tp/4\) and (2). From \(K<H/p^3\) one gets \(K<4D^2/p+DJ/p^2\). Taking absolute values in (3) gives the upper bound \(12D^2/p^2+2DJ/p^3+6D\lambda/p+3DJ/p^2\), and hence
\[
 |K-2\lambda J|<
 \frac{3T^2}{p^4}+\frac{T^3}{8p^7}+
 \frac{3T^2}{4pq}+\frac{3T^3}{16p^6}
 <
 3T^{-2/7}+\tfrac18 T^{-1}+\tfrac34 T^{-1/9}+\tfrac3{16}T^{-3/7}<1
\]
for \(T\ge4096\). Thus \(K=2\lambda J\) and \(D^2=\lambda J(p+2)\). Substituting into the right side of (3) expresses it as
\[
 \lambda J(3p^2-2p)+A J+(D+\lambda)\lambda+
 \lambda(2Dp^2-3Dp-\lambda p-U)>0,
\]
because \(\lambda<D,\ U<Dp^2,\ p>4\). This contradicts (3). The only possible exception is therefore \((4,2)\), the shape of the rational examples below.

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

The seventh-power exponent outside \((4,2)\) also has a formal family of matching size. Take \(p\equiv1\bmod12\), the same \(A,X\), and \(q=((5p-3)(p-1)-9)/3\). Now \(D=5,\lambda=3,J=9\). In the definition of \(G\) use constant 9 in place of 1. At \(P=p^3,\ Q=q^2\), the full expression tends to \(9-25/3>0\), the \(p\)-deletion tends to \(-\infty\), and the \(q\)-deletion tends to \(9-25/3-3<0\). The limit of \(PQ/X^7\) is positive. Actual simultaneous prime examples include \((61,6037),(1069,1901749),(1000249,1667494102669)\), with the same limitations on inferring infinitude or an actual odd cofactor.

## Related primary results

G. L. Cohen's *On primitive abundant numbers*, Theorem 3, bounds the largest component \(R\) of a primitive rational \(y/x\)-abundant integer \(m\) by \(R<(ym/(2R))^2\). The proof also bounds \(R/\operatorname{base}(R)<ym/R\). Apply this with \(m=PQ\) and \(y/x=2X/A\) in lowest terms. This controls the larger component in terms of the other. Shapiro's fixed-rank theorem gives qualitative finiteness under the coprimality condition on the numerator of the level. [Cohen, pp. 128–129](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C3E55991ACF52C8895A6AAD10D934CE0/S1446788700019819a.pdf#page=6) · [Shapiro 1949](https://doi.org/10.1090/S0002-9904-1949-09238-8) · [Shapiro 1968](https://doi.org/10.1002/cpa.3160210202).

Pace P. Nielsen's *An upper bound for odd perfect numbers*, Theorem 1, gives \(m<(v+1)^{4^r}\) for odd \(m\) of rank \(r\) satisfying the fixed equality \(I(m)=u/v\). Yong-Gao Chen and Cui-E Tang's Theorem 2.1 gives \(m<(v+1)^{4^r-2^r}\) under the same equality. Nielsen's subsequent *Odd perfect numbers, Diophantine equations, and upper bounds*, Lemma 1.5, includes general odd integer bases in the equality problem. These explicit equality bounds concern a different denominator from the reduced threshold \(2X/A\) crossed here. No direct published two-block bound at a strict rational crossing was identified in this source check. [Nielsen 2003, Theorem 1](https://www2.math.ethz.ch/EMIS/journals/INTEGERS/papers/d14/d14.pdf#page=4) · [Chen and Tang 2014, Theorem 2.1](https://doi.org/10.1017/S0004972713000488) · [Nielsen, Lemma 1.5](https://mathdept.byu.edu/~pace/BestBound_web.pdf#page=5).
