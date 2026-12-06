# A short divisor-offset inverse for the first prime in the high-spread profile

Consider the R306–R309 exact-deficit-six high-spread regime. Thus
\[
       H=M p^2 q^4 r^2,qquad \sigma(H)=2H-6,
quad p<q<r,\quad r\ge p^{4+\epsilon}
\]
for a fixed \(\epsilon>0\), the three primes are fresh to the odd core \(M\), and \(\log M/\log p\le1+o(1)\). By R308 this is the only height profile that can survive such a fixed gap in the three-even-block regime. Put \(d=2M-\sigma(M)\) and \(x=2M/d\). Then
\[
    q\ll d p^{3/2},\qquad
    \frac{p^{1/2}}d\ll p-x\ll d^{1/4}p^{3/4-\epsilon/2}
\]
for sufficiently large \(p\) in the regime. In particular the portion with any fixed positive gap \(\log q/\log p>3/2\) does not survive.

More precisely, let
\[
 h=dp-2M,\quad d_1=2Mp^2-\sigma(Mp^2),\quad
 k=d_1q-2Mp^2,\quad d_2=2Mp^2q^4-\sigma(Mp^2q^4).
\]
There is a positive integer \(\ell\ll d^{5/2}x^{1/2-\epsilon}\) and a positive integer \(w\) such that
\[
  hw=2d(M-d)+\ell,qquad
  p=\frac{2M+h}{d},\qquad
  q=\frac{d p^2-(d+h)(p-1)-w}{h}.
\]
Consequently, with the actual core \(M\) fixed, the first prime can be recovered by taking divisors of integers in this short offset interval. Each such pair \((\ell,h)\) determines \(p,q\), then \(r=\lfloor2Mp^2q^4/d_2\rfloor\) by [R309](../threehundredninth/signed-positive-quotient-gate.md). Integrality, primality, distinctness, freshness, and the exact final equation must all be checked. Since \(d=x^{o(1)}\), the number of potentially admissible first primes at a fixed core in this regime is at most \(x^{1/2-\epsilon+o(1)}\): there are at most that many offsets and each integer \(2d(M-d)+\ell=x^{1+o(1)}\) has at most \(x^{o(1)}\) divisors by the standard divisor-function bound. This is a candidate-count bound, not a claim about the running time of factoring the offsets, an exclusion of the entire profile, or a cutoff on arbitrary cores. If \(4\mid\sigma(M)\), the offset additionally satisfies \(\ell\equiv4\pmod8\).

## Signed deficient prefixes give the two small corrections

For a unitary split \(H=B W\) with a bounded nonzero number of fresh even-height blocks in \(W\) and least prime \(t\), the exact formula
\[
  2B-\sigma(B)=2B\bigl(1-I(W)^{-1}\bigr)+\frac{6}{W I(W)}
\]
gives \(2B-\sigma(B)\asymp B/t\). Indeed \(1+1/t\le I(W)\le(1-1/t)^{-3}\) for the three splits used here, and the final term is negligible since \(W\ge t^2\). Therefore
\[
 d\asymp M/p,\quad d_1\asymp Mp^2/q,\quad d_2\asymp Mp^2q^4/r.
\]
In particular \(M\gg p\), \(d=p^{o(1)}\). The exact geometric identities are
\[
       d_1=d+h(p+1),\qquad d_2=d_1+k(1+q+q^2+q^3).
\]
R309 gives \(q\le p^{9/5+o(1)}\), hence \(d=o(d_1)\); and \(r\le p^{9/2+o(1)}\) with \(q>p\), hence \(d_1=o(d_2)\). Consequently
\[
 h\asymp Mp/q>0,\qquad
 k\asymp Mp^2q/r>0,
 \qquad \frac{k}{h}\asymp\frac{p q^2}{r}.
\]
Since \(h=o(dp)\), also \(p\sim x\).

## The exact residue modulo the first prime plus one
Define
\[
        w=d p^2-h q-(d+h)(p-1).
\]
Expanding \(k=d_1 q-(dp-h)p^2\) gives
\[
              (p+1)w=d q+d+h-k .
\]
The terms other than \(d q\) are \(o(d q)\): for \(h\) use \(q/p\to\infty\), which follows from \(r^2<2Mp^2q^4<d p^3q^4\) and \(r\ge p^{4+\epsilon}\); for \(k\) use \(p^3/r\to0\). Thus \(w\asymp d q/p>0\). Multiply the equation for \(w\) by \(h\) and substitute the definition of \(h q\). The exact remainder is
\[
 (p+1)\bigl[hw-2d(M-d)\bigr]
       =\mathcal R:=h^2+3dh+3d^2-dw-hk.              \tag{1}
\]

Use \(y=\log q/\log p\), \(z=\log r/\log p\). Suppose along a subsequence \(y\ge3/2+\delta\) for fixed \(\delta>0\). The terms \(h^2,dw,hk\) have logarithmic sizes \(4-2y+o(1)\), \(y-1+o(1)\), and \(5-z+o(1)\), respectively, all strictly below one since \(y\le9/5+o(1)\) and \(z\ge4+\epsilon\). The remaining terms are also \(o(p)\). Hence (1) forces \(\mathcal R=0\). Positivity of \(w\) gives \(k<h+3d+3d^2/h=O(h)\), since \(h/d\asymp p^2/q\to\infty\). But [R308](../threehundredeighth/signed-last-square-eliminant.md) gives \(z\le(3+3y)/2+o(1)\) in this subsequence, so \(k/h\asymp p q^2/r\to\infty\), a contradiction.

## A positive offset, and a floor computable before finding the last two primes

It follows that \(y\le3/2+o(1)\). With the fixed \(z\ge4+\epsilon\) gap this implies \(k/h\to0\) and \(dw=o(h^2)\); also \(d=o(h)\). Therefore \(\mathcal R=(1+o(1))h^2>0\). Equation (1) gives \(\ell=\mathcal R/(p+1)\in\mathbb Z_{>0}\) and the claimed exact offset factorization. Its size satisfies
\[
 1\le\ell\ll h^2/p\ll d^2p^3/q^2
       \ll d^{5/2} p^{1/2-\epsilon}.
\]
The last bound uses \(r^2<d p^3q^4\) and the high-spread gap. The middle bound and \(\ell\ge1\) give \(q\ll d p^{3/2}\). The two bounds on \(p-x=h/d\asymp p^2/q\) follow using this upper bound and the earlier lower bound on \(q\).

Writing \(K_0=2d(M-d)\), substitute \(w=(K_0+\ell)/h\) in (1) and solve for the quotient:
\[
 h^2k=h^3+3dh^2+3d^2h-dK_0-\ell[(p+1)h+d].
\]
The error divided by the denominator is positive and \(\ll hk/p\asymp M^2p^2/r=o(1)\). Consequently another exact first-prime test is
\[
   \ell=\left\lfloor
       \frac{h^3+3dh^2+3d^2h-dK_0}{(p+1)h+d}
                 \right\rfloor .
\]
This only uses \(M,p\) and the actual divisor sum of \(M\), not \(q,r\). Finally, if \(4\mid\sigma(M)\) then \(d\equiv2\pmod4\), \(h\equiv0\pmod4\) and the defining expression for \(w\) gives \(w\equiv2\pmod4\). Thus \(hw\equiv0\pmod8\), \(K_0\equiv4\pmod8\), giving the stated offset constraint.

Director derivation. Team Nonexistence independently verified the two integer remainders, high-spread gap, offset reconstruction, and size bounds. The exact replay checks the algebra and synthetic arithmetic separately, without asserting that any actual high-spread candidate exists. The lower-spread cases, higher block counts and unrestricted low-excess problem remain open.
