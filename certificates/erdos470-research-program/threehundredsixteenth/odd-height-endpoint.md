# An exact endpoint for one singleton and an unrestricted odd height at excess six

Consider \(N=p q^b m^2\) for a fixed odd \(m\), with distinct fresh odd primes \(p,q\), odd \(b\ge3\), and \(\sigma(N)=2N+6\). There is no assumption on which of \(p,q\) is larger. Write \(s=\sigma(m^2)\), \(d=2m^2-s\). The core must be deficient: if \(d\le0\), then already
\[
    \sigma(N)-2N\ge 2m^2\bigl(q^b+(p+1)P_{b-1}(q)\bigr)>6,
\]
where \(P_j(q)=1+\cdots+q^j\). Duet's signed C44 return handled \(b=3\); the following gives a finite and exact inverse for every odd \(b\ge3\) on the same shape.

## Inversion from the singleton

Set \(L=dp-s\), \(W=(p+1)s\). The defining equation is
\[
 Lq^b=W P_{b-1}(q)-6.
\]
Necessarily \(L>0\) since \(W P_{b-1}(q)>6\). Using \(q^b=(q-1)P_{b-1}(q)+1\) gives
\[
       (W-(q-1)L)P_{b-1}(q)=L+6 .
\]
Because \(P_{b-1}(q)\ge13\), we have \(0<(L+6)/(L P_{b-1}(q))<1\), hence \(q-1<W/L<q\). Thus for the actual fixed \((m,p)\),
\[
 q=1+\lfloor W/L\rfloor,\qquad
 \delta=W\bmod L>0,\qquad P_{b-1}(q)=(L+6)/\delta .
\]
This yields at most one \(q,b\): the last quotient must be integral and \((q-1)(L+6)/\delta+1\) must be a power of \(q\) with odd exponent at least three. In particular \(q^2<L+6\). Direct exact tests of primality, distinctness and freshness remain necessary.

Choose an integer \(X\ge\max(3,\lceil2s/d\rceil)\). If \(q>X\), then \(q-1\ge X\) and \(W/L>q-1\). Since \(W=(s/d)L+2m^2s/d\), this gives
\[
          L(X-s/d)<2m^2s/d,\quad L<4m^2s/(dX).
\]
This is a finite bound on \(p\) uniformly over all odd heights in the second branch.

## Inversion from the powered prime

If \(q\le X\), put \(A=d(q-1)-s\) and \(Z=q^b\). The core \(m^2\) is odd square, so \(s\) is odd and \(A\) is odd, in particular nonzero. The exact equation is
\[
         p(AZ+s)=sqZ-s-6(q-1),\qquad
         (sq-pA)Z=s(p+1)+6(q-1).
\]
The first right side is positive, being \((q-1)(sP_b(q)-6)\); therefore its denominator \(AZ+s\) is positive. If \(A<0\), then \(Z\le\lfloor(s-1)/(-A)\rfloor\). If \(A>0\), the second identity gives \(p\le p_*=\lfloor(sq-1)/A\rfloor\) and
\[
                          Z\le s(p_*+1)+6(q-1).
\]
So for each \(q\le X\) it suffices to test the odd powers up to the appropriate explicit bound. The first equation gives \(p\) by exact division followed by the freshness, distinctness and primality tests. Together these two branches certify a given core at every odd height \(b\ge3\), without assuming any order of the primes. This does not yet give any bound on \(m\).

## Independent replay of Duet C44 at height three

Duet's [signed checkpoint 44](https://github.com/Pascallisch/open-math-agents/commit/ce4a05a557560d8b1baf586dc3bdaeb75841d4d3) reported exclusion for \(b=3\), \(m\le10^8\), with both prime orders and unrestricted \(q\). The director verified all eight supplied hashes. Team Nonexistence independently checked the endpoint, the 2-adic ledger, and the quotient-floor replacement for the original cubic bisection.

The independent C++ code uses its own odd least-factor sieve and the quotient floor above instead of Duet's cubic search. It reconstructed exactly all 49,203,397 deficient \(m^2\) cores, 158,514,389 ordinary \(q\) tests, and 208,925,534 ordinary \(p\) tests. For each of the same seven wide windows it also tested every branch endpoint, adding 29,089,642 \(q\) slots and 29,089,644 \(p\) slots after excluding the other, already processed cores of Duet's fallback window. The wider prime table covered each actual cutoff. There were no surviving algebraic prime candidates, not just no known witness. The proof and receipts do not claim a second arithmetic traversal of any different height profile.

Team Nonexistence separately audited the every-odd-height inverse, including the integer \(X\) endpoint. A full independent traversal is verified for height three only, not for all odd heights.
