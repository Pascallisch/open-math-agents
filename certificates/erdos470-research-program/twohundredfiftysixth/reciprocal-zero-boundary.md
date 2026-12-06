# Wide reverse mixed pairs lie on polynomial boundary families

Use the [R255 setting](../twohundredfiftyfifth/reverse-pair-resultant.md): \(N=Hp^2q\) has exact excess \(E>0\), with distinct fresh odd primes \(p<q\), and both \(H\) and \(Hp^2\) are deficient. Fix the initial deficiency \(\delta=2H-\sigma(H)>0\) and assume \(\delta\equiv E\equiv2\pmod4\). The rank of \(H\) is unrestricted.

For every fixed \(\varepsilon>0\), all sufficiently large-base solutions satisfying \(q\ge p^{1+\varepsilon}\) must belong to a finite list of explicit one-parameter polynomial families of \((H,p,q)\). The list is indexed by possible zero positions \(m\) of a rational recurrence, with \(3\le m\le\lfloor1/\varepsilon\rfloor+1\). On an unbounded sequence in any one such family,
\[
 q\sim p^{\,1+2/(2m-1)} .
\]
For the specific deficiency-ten, excess-six case the first candidate family \(m=3\) is impossible by an integrality obstruction at 5. In particular in this case \(q=O(p^{9/7})\). This does not exclude polynomial prime values in the later families, and their reconstructed cofactors must still pass the exact divisor-sum test.

## The alternating reciprocal recurrence

Put \(h=p\delta-2H>0\), \(c=p\sigma(H)-hq>0\), and use the R255 integer \(\ell=\delta^2-j\). For large \(p\), that work gives \(h\gg p^{3/5}\), \(c=O(p^{2/5})\) and \(\ell\sim h^2/p>0\). Define
\[
 x_0=p+1,\quad x_1=h/\delta,\quad x_2=\ell/\delta^2,\quad e=E/\delta.
\]
All three inputs tend to infinity along unbounded sequences. The exact second relation of R255, after adding \(\delta^3+h\ell\) to both sides, gives
\[
 (1+x_0x_1)(1+x_1x_2)=F_1(x_1),
 \qquad F_1(T)=T^4+(3+e)T^3+4T^2+3T+1.
\]
Let \(F_{n+1}(T)=T^4F_n(-1/T)\), alternating \(F_1\) and \(F_2(T)=T^4-3T^3+4T^2-(3+e)T+1\). We can continue to enforce
\[
 (1+x_{n-1}x_n)(1+x_n x_{n+1})=F_n(x_n)
\]
by **a polynomial update**, so denominators remain bounded by a constant depending on \(\delta,E,n\) for each fixed index.

Indeed
\[
 Q_n(X,Y)=\frac{F_n(Y)-Y^4F_{n-1}(X)}{1+XY}
\]
is a polynomial: for each term of degree \(k\) in \(F_{n-1}\), the numerator contains the factor \((-1)^k-(XY)^k\) multiplied by \(Y^{4-k}\). Its value at \(Y=0\) is 1. Hence
\[
 x_{n+1}=x_n^3(1+x_{n-2}x_{n-1})
       +\left.\frac{Q_n(X,Y)-1}{Y}\right|_{(X,Y)=(x_{n-1},x_n)}
\]
is polynomial, including if \(x_n=0\). Substitution and the preceding product equation verify the new one exactly. Over the 2-adic integers, \(e\) is odd, the initial inputs are integral because \(4\mid h\) and \(\ell\equiv4\bmod8\), and all these polynomial coefficients are integral at two. Moreover both alternating polynomials equal 1 at both residues mod 2. Each factor \(1+x_{n-1}x_n\) is therefore a nonzero odd unit, although individual \(x_n\) could be zero.

## Positive growth, zero boundaries, and exact families

Suppose the preceding fixed-index inputs tend to \(+\infty\) on an unbounded sequence. A negative nonzero next variable is impossible eventually: its magnitude is bounded below by the fixed denominator, so the preceding product would have a negative factor even though the preceding \(F\) is positive. If a next variable is bounded and nonzero on an infinite subsequence, pass to a fixed such value using the denominator bound. Then its preceding factor tends to infinity while its \(F\) is a fixed nonzero number; the following factor would tend to zero, contradicting its fixed denominator and nonvanishing. Thus on sequences without a zero at the next index, that variable must tend to \(+\infty\). The zero case is real and must not be discarded.

At all fixed positions prior to a first zero, the positive product identity gives \(x_{j+1}\sim x_j^2/x_{j-1}\) when the three variables are growing. In particular \(x_j\sim x_0 (x_1/x_0)^j\) in this range. If \(q\ge p^{1+\varepsilon}\), then \(hq<\delta p^2\) implies \(x_1/x_0=O(p^{-\varepsilon})\). If there were unbounded solutions with no zero at any index up through \(M=\lfloor1/\varepsilon\rfloor+1\), the preceding induction would give \(x_M\to+\infty\) and also \(x_M=O(p^{1-M\varepsilon})\to0\). This proves the finite list of zero indices. No uniform bound on denominators over infinitely many indices is assumed.

For a first zero \(x_m=0\), take parameter \(t=x_{m-1}\). The backwards start is \(x_{m-2}=(F_{m-1}(t)-1)/t\), a polynomial. The same polynomial update backwards then reconstructs all earlier variables, since the two reciprocal polynomials alternate and any actual solution has all earlier variables nonzero for sufficiently large \(p\) in the first-zero case. Thus \(H,p\) are polynomials in \(t\). The singleton \(q\) is also polynomial: with \(x=x_1,z=x_2,P=p+1\), the initial product identity gives
\[
 p+z-2=x[x^2+(3+e)x+4-Pz].
\]
The exact mixed residual and R255 definition of \(\ell\) give \(q=[p(p-1-x)-x^2-(3+e)x-2+zP]/x\). Substituting the previous identity leaves
\[
 q=P[x^2+(3+e)x+4-Pz]-p-x-(3+e).
\]
Both \(q\) and \(H=(\delta p-\delta x_1)/2\) still have to satisfy the original arithmetic, including primality, freshness and \(\sigma(H)\). For growth, \(x_{m-2}\sim t^3\) and backwards recurrence gives \(x_{m-3}\sim t^5\), and so on. Hence \(p\sim t^{2m-1}\), \(h\sim\delta t^{2m-3}\) and \(q\sim\delta p^2/h\sim t^{2m+1}\) by the exact R255 quotient. The growth claim is only for unbounded sequences in the stated boundary family, not a claim any such sequence exists.

## Excluding the first boundary at \(\delta=10,E=6\)

Here \(e=3/5\). If \(x_3=0\), take \(z=x_2\). The backward first equation gives \(x_1=z^3-3z^2+4z-3-e\), and the next gives
\[
 p=z^5-6z^4+17z^3-27z^2+24z-10+e(-z^2+3z-4).
\]
If \(v_5(z)<0\), the leading \(z^5\) has strictly smaller 5-adic valuation than every other term: in particular \(5v_5(z)<-1+2v_5(z)\). This contradicts integral \(p\). Thus \(z\) is 5-integral, but integrality of the last summand then requires \(z^2-3z+4\equiv0\pmod5\). Its discriminant is \(3\bmod5\), a nonsquare. Hence \(x_3\ne0\). The earlier \(x_2>0\) excludes that index already.

If \(q/p^{9/7}\) were unbounded, then \(h=o(p^{5/7})\). Along that sequence \(x_0,x_1,x_2,x_3\) all grow. If \(x_4=0\) on a subsequence, the first-zero law gives \(q\sim p^{9/7}\), a contradiction. Otherwise \(x_4\) grows on a subsequence but the recurrence gives \(x_4\sim x_0(x_1/x_0)^4=O(p^{-1/7})\), again impossible. This proves the stated cutoff. The [symbolic check](check-recurrence.py) derives the polynomial update, checks the \(x_3=0\) expressions and checks a further boundary degree without assuming that family is impossible.

Director's derivation; independent Team Nonexistence [third descent check](third-descent-audit.md) and [general recurrence audit](recurrence-audit.md).
