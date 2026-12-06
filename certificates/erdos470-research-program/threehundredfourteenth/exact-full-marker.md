# An exact completion test for the full signed event schedule

Let \(N=M\prod_{i=1}^k u_i^{e_i}\) be odd, with distinct marked primes \(u_i\) coprime to \(M\), where \(k\ge1\) and \(e_i\ge2\). Write \(\Delta=\sigma(N)-2N\), \(D=|\Delta|\), and \(R_i=N/u_i^{e_i}\). Take \(c=3\) if \(\Delta>0\), and \(c=2\) otherwise. If
\[
                    c D^{e_i}\le R_i^{e_i-1}\quad\text{for all marked blocks,} \tag{1}
\]
then the full prime-power schedule satisfies the event gates of [R304](../threehundredfourth/signed-optimized-stop-marker.md). For \(D>0\) every actual event strictly precedes the residual marker \(N/D\); for \(D=0\) no marker is needed. Thus, with \(B=12k+1\), one has the exact final-denominator bound
\[
                     N\le \frac{(BM)^{4^k-k2^k}}{B}.       \tag{2}
\]
For example, if \(p=\min_i u_i\), \(m=\min_i e_i\) and \(L=M p^{m(k-1)}\), condition (1) follows from the one integer inequality \(cD^m\le L^{m-1}\). No parameter \(k,m,p\) must be fixed or large. This is stronger than the [asymptotic placement](../threehundredthirteenth/full-signed-schedule.md) when actual complementary masses are known.

## Proof

By (1), \(D<R_i\) for every marked \(i\), including \(D=0\). For a proper prefix \(X\) of the form \(M\) times a subset of the marked powers, let \(W=N/X\) and let \(t\) be its least base. Since \(N/t\ge R_i\) for the omitted base \(t=u_i\), we have
\[
 2N(I(W)-1)\ge 2N/t>D,\qquad
 (2X-\sigma(X)) I(W)W=2N(I(W)-1)-\Delta.
\]
So every such prefix is strictly deficient.

Take \(D>0\). Suppose some \(u^e\) has its correction at or after the marker, meaning \(u^{e+1}\ge N/D\), or \(R=N/u^e\le Du\). Then
\[
 u^{e-1}\ge R^{e-1}/D^{e-1}\ge c D.
\]
Set \(j=2R-u(2R-\sigma(R))\), a nonzero integer by freshness and oddness. With \(d=2R-\sigma(R)>0\) the exact relations are
\[
 j P_{e-1}(u)=d+\Delta,\qquad
 j u^e=\sigma(R)+\Delta(u-1).
\]
A negative \(j\) is impossible, since its first left side would be at most \(-u^{e-1}\le-cD\), whereas \(d+\Delta>-D\). Thus \(j\ge1\). In the positive case its second left side is at least \(u^e\ge3Du\), whereas its right side is less than \(2R+Du\le3Du\), contradiction. In the negative case the same reasoning gives \(u^e\ge2Du\), whereas the right side is less than \(2R\le2Du\). This includes ties at the correction height.

At any actual event before the full schedule is finished, either some block is active, making the greatest active prime a divisor of the reduced index numerator as in R304, or there are no active blocks and the index is that of a proper deficient prefix. Hence the index before the event is not two. Furthermore \(I(N)=2+\Delta/N<3\), since \(D<R_i<N\). The R304 bounded-tail comparison gives every genuine event height at most \(B\) times its current denominator envelope, also without a marker if \(D=0\). The envelope after all actual events is \(N\), so the optimized paired-event bound gives (2).

For the simplified condition, \(R_i\ge L\), \(D<L\), and
\[
     c D^{e_i}=(cD^m)D^{e_i-m}\le L^{m-1}L^{e_i-m}
                    =L^{e_i-1}\le R_i^{e_i-1}.
\]
In particular (2) need not use a fixed marked rank or an asymptotic \(o(1)\). It is a conditional multiplicative bound and supplies no general additive exclusion for odd weird numbers.

Director proof. Team Nonexistence independently audited the exact all-rank cutoff with \(c=3\), the no-marker perfect case and the optimized full denominator. The \(c=2\) deficient refinement follows by dropping the strictly negative deviation term, as displayed.
