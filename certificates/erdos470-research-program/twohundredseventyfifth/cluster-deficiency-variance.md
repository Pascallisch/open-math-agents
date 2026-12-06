# A variance obstruction for nearby marked prime powers

Let \(N=A\prod_{i=1}^k(q+t_i)^{e_i}\) be odd, where the displayed blocks are at distinct fresh primes. Write \(0=t_1<t_2<\cdots<t_k=T\), so all offsets are even. Assume the remaining core is deficient, with \(d=2A-\sigma(A)>0\), and write \(E=\sigma(N)-2N\), of either sign. Put \(B=\sum_i e_i\), \(L(x)=\prod_i(x+t_i)^{e_i}\),
\[
 F(x)=\prod_i\left(\sum_{j=0}^{e_i}(x+t_i)^j\right),\qquad G=F-L.
\]
The marked exponents and \(k\) set the implicit constants. There is no dependence on the rank or exponents of \(A\).

For \(k\ge3\), or \(k=2,B\ge3\) outside the twin singleton/larger-height case, the bound is
\[
q\ll_{k,\mathbf e}
\max\left(d(1+T)^2,\ 
\left(\frac{|E|}{d(1+T)^2}\right)^{1/(B-2)}\right).
\]
In particular at fixed excess, \(N\gg_{k,\mathbf e,E}q^{B+2}/(1+T)^2\). If both the core deficiency and excess are bounded, the distinct bases cannot cluster in an interval of width \(o(\sqrt q)\), except for the explicit degeneracy of two singletons treated below. The result covers growing offsets rather than presupposing a fixed gap. It does not assert that an arbitrary number under study has such clustered prime powers.

## Exact equation and the first nonzero remainder

Put \(S=\sigma(A)\). The exact equation is
\[
 S G(q)=dL(q)+E.
\]
Let \(n_j\) count heights at least \(j\), and expand at infinity as
\[
 G/L=k/x+c_2/x^2+c_3/x^3+O(x^{-4}),qquad
 c_2=n_2-\sum_i t_i+\binom{k}{2}.
\]
Set \(u_i=t_i-1_{e_i\ge2}\). The next coefficient combination is
\[
 D=k c_3-c_2^2
  =\sum_{i<j}(u_j-u_i)^2
   -k(n_2-n_3)-\frac{k^2(k^2-1)}{12}.
\]
For the algebra, the coefficient of \(x^{-2}\) in block \(i\)'s index is \(1_{e_i\ge2}-t_i=-u_i\), and its third coefficient is \(t_i^2-2t_i1_{e_i\ge2}+1_{e_i\ge3}=u_i^2-1_{e_i=2}\). In the product the cross terms in the sum of the \(u_i\) cancel from \(D\), yielding the variance expression.

For \(k\ge4\), the differences satisfy \(u_j-u_i\ge2(j-i)-1\). The sum of the squared lower bounds is \(k(k-1)(2k^2-2k-1)/6\). Subtracting \(k^2(k^2-1)/12+k^2\) still leaves a positive value, since \((k-1)(3k^2-5k-2)>12k\). For \(k=3\), the two positive consecutive gaps have sum at least three, so the three squared differences sum to at least 14. If \(n_2\le2\) this gives \(D\ge14-6-6>0\); if \(n_2=3\) the two gaps are each at least two and the sum is at least 24, also giving \(D>0\).

At \(k=2\), let \(m=n_2-n_3\), the number of squares. Then \(D=(t_2-1_{e_2\ge2}+1_{e_1\ge2})^2-2m-1\). If the indicators agree this is nonzero by parity. If they differ, the difference in parentheses has absolute value at least one, and equals one only for a smaller singleton and larger fresh twin of height at least two. With exactly one square the expression is always nonzero (an odd square cannot equal three). Otherwise a zero occurs precisely for that twin with larger exponent at least three. For every nonzero case, \(|D|\gg_k(1+T)^2\): the extreme pair contributes at least \((T-1)^2\), the subtracted terms are bounded in \(k\), and each bounded-gap nonzero integer has absolute value at least one.

Now define the integral polynomial \(J=k^2 L-(kx-c_2)G\). The expansion gives degree \(B-2\) and leading coefficient \(-D\) when \(D\ne0\), and
\[
 G(q)\mid dJ(q)+k^2 E.
\]
All constants here come from exact integer polynomials, not an assertion that nearby real values solve the equation.

## Uniformity in the width of the cluster

In the expansion of \(F-L\) as a sum of products, at least one geometric polynomial is replaced by the sum of its terms below the top power. The coefficient of \(x^{B-1-j}\) in \(G\) is therefore \(O_{k,\mathbf e}((1+T)^j)\), since each shifted product has degree at most \(B-1\). Similarly the coefficient of \(x^{B-j}\) in \(L\) is \(O_{k,\mathbf e}((1+T)^j)\). With \(c_2=O_k(1+T)\), the coefficient of \(x^{B-j}\) in \(J\) has the same bound. Thus for \(q\gg_{k,\mathbf e}1+T\), with a sufficiently large constant,
\[
 |J(q)|\asymp_{k,\mathbf e}(1+T)^2q^{B-2},
 \qquad
 G(q)\asymp_{k,\mathbf e}q^{B-1}.
\]
The lower-degree terms in \(J\) are absorbed geometrically by the leading term. Hence if \(k^2|E|\) is smaller than half the lower estimate for \(d|J(q)|\), the divisible expression is nonzero and must be at least \(G(q)\) in absolute value. This forces \(q\ll d(1+T)^2\). If the excess is larger, the second term in the asserted bound already controls \(q\). Values of \(q\) below the separation threshold are absorbed by the first term since \(d\ge1\).

For fixed \(E\) and large \(q\) the excess term is negligible. Then \(d\gg q/(1+T)^2\), and the original identity gives \(A\gg S\gg dq\) when \(q\gg1+T\). Consequently \(N\gg q^{B+2}/(1+T)^2\). If \(q\ll1+T\), the trivial \(N\ge L(q)\ge q^B\) suffices for that bound instead. For \(k\ge3\) and negative \(E\), the leading sign of \(J\) makes cancellation impossible in the large-\(q\) region. The direct bound then improves the excess term to \(|E|^{1/(B-1)}\).

## The two short exceptions

* If the smaller twin is a singleton and the larger twin \(q+2\) has height \(a\ge2\), one has \(F=(x+2)^{a+1}-1\), \(G=2(x+2)^a-1\), \(c_2=0\), and \(J=2x\). This includes the only vanishing-variance branch. At fixed excess and sufficiently large \(q\), \(2dq+4E\) is positive and divisible by \(G(q)\), so \(d\gg q^{a-1}\), \(A\gg d q\), and \(N\gg q^{2a+1}\). The exact formula handles the square height too.
* Two singleton blocks with gap \(T\) have \(G=2x+T+1\) and \(J=1-T^2\). Unless \(E=d(T^2-1)/4\), divisibility gives \(q\ll d(1+T)^2+|E|\). The equality is an exact cancellation and cannot be ruled out by this division. It requires \(4\mid d\) since \(T\) is even, and forces \(S=d(2q+T-1)/4\). It still requires the actual core divisor-sum equation, so is not a construction of a weird number.

The earlier [near-cluster inverse](../hundredeightysixth/close-cluster-inverse.md) uses a different quotient and does not need a small core deficiency, with stronger effects in some fixed-gap even-height cases. Here the variance prevents an exact linear-quotient collapse in all clusters of at least three blocks, including mixed parity and growing gaps. The bounding constant can depend on the marked exponents. Dispersed factors and unrelated additive obstacles remain.

Director coefficient identity, size argument and controls. [Independent Team Nonexistence audit](cluster-deficiency-variance-audit.md) and [literal polynomial and divisor controls](check-cluster-variance.py). No external priority claim.
