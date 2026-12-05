# Divisor exchanges constrain a stopped interval at the true excess

Director's structural proof, independently reviewed by Team Nonexistence. This extends the [first-cut formula](../hundredfortyseventh/first-cut-certificate.md) without assuming a coprime split at the cut.

Let \(N\) be odd, abundant, with true excess \(E\). Suppose a fixed seed of distinct proper divisors has a symmetric attained interval of anchor \(A\le E\). Add each remaining proper-divisor coin in increasing order while it fits the current interval width. Let \(d<N\) be the first unused divisor that does not fit, let \(R\) be the mass of reserved seed coins at least \(d\), and write \(D=2d-\sigma(d)\), \(s=\sigma(d)-d\). Suppose also that the tracked interval has stopped before \(E\).

The exact truncated sum below the cut, with reserved mass, is
\[
U_d=s+R+dX,qquad
X=\sum_{\substack{u\mid d,\ w\mid N/d\\1<w<u,\ (u,w)=1}}\frac wu.
\]
The divisors of \(d\) below \(d\) account for \(s\). Every other divisor \(v<d\) of \(N\) gives the unique reduced exchange \(v=dw/u\), where \(g=\gcd(v,d)\), \(u=d/g\), and \(w=v/g\). In each prime coordinate \(w\) uses only the excess beyond the exponent in \(d\), so \(w\mid N/d\). Also \(w>1\) exactly when \(v\nmid d\). Conversely every displayed pair gives such a divisor and the reduced fraction determines it uniquely. The width condition and the premature target stop therefore give
\[
 dX\le\min(D+2A-2-R,\ E+A-1-s-R).
\]
Either bound can be used separately when its corresponding failure holds. In particular, the first bound alone excludes any reserved seed coin at or above \(d\) whenever \(D+2A-2<d\), since that would make \(R\ge d\).

## Unitarity and roughness forced by a dense cut

Set \(\delta=(D+2A-2-R)/d\). For a residual prime \(q\mid N/d\), let \(d_{(q)}=d/q^{v_q(d)}\). If \(q<d_{(q)}\) and successive divisors of \(d_{(q)}\) have ratio at most \(t_q\), the least divisor \(u>q\) of that integer gives \(q/u\ge1/t_q\) in \(X\). Consequently **a residual prime \(q\) with \(\delta<1/t_q\) must satisfy \(q>d_{(q)}\)**. Equality is impossible by coprimality, including when \(d_{(q)}=1\). For a fresh prime, this means \(q>d\), provided the corresponding density bound holds for \(d\). For an old prime, an individual coprime divisor \(u>q\) with \(q/u>\delta\) is enough to exclude any further exponent. If such exclusions hold for every old base, a cut that was *not assumed* unitary is now known to be unitary.

There are complementary power and sum versions. For distinct occupied \(p\mid d\) and residual \(q\mid N/d\), every \(p^i\mid d\) and \(q^j\mid N/d\) with \(q^j<p^i\) contributes a distinct \(q^j/p^i\) to \(X\). In particular if \(\delta\le1/p\), then \(q>p^{v_p(d)}\): otherwise take the smallest \(i\) with \(p^i>q\). A collection of smaller ratios may exceed the budget even when no single ratio does. For a comparable support with \(q/p\ge1/t\) on every inversion, \(\delta<1/t\) forces the occupied exponents to form an initial prime prefix, with only the last base possibly partially filled. This also includes repeated primes, since residual exponents are defined relative to \(d\), not only to the distinct support.

Once a cut is forced unitary with all fresh primes \(q>d\), abundance gives a rank restriction. If \(B=N/d\), then 
\[
\prod_{q\mid B}(1-1/q)<1-D/(2d),\qquad
\prod_{q\mid B}(1-1/q)\ge1-\sum_{q\mid B}1/q.
\]
The first inequality uses saturation in every exponent; the second follows by multiplying out inductively with positive factors. Thus \(\sum 1/q>D/(2d)\). For \(m\) distinct rough primes the sum is less than \(m/d\), proving \(m>D/2\), with no cap on the exponents.

## Removing the low-target branch at a large class of rough cuts

Suppose an odd deficient unitary core has \(d=hL\), \(D=2h\), \(L>3\), and a proper-divisor center \([F,d-2h-F]\) with \(F\le h\). Here \(h,L\) are odd positive integers. For an odd unitary completion \(N=dB\), \(B>1\),
\[
 (L-1)\sigma(B)-L B=E/(2h).
\]
Hence \(2h\mid E\), and \(4\mid\sigma(d)\) implies \(E\equiv2h\pmod{4h}\). The two attained old bands are \([F,d-2h-F]\) and \([d+F,\sigma(d)-F]\), the latter via the extra proper coin \(d\) of the completion. Off those bands, among \(0<E\le \sigma(d)\), the two end fringes contain no point of the congruence class. The central open gap is symmetric about \(d-h\) and has radius \(h+F\le2h\). If \(L\equiv1\pmod4\), that center is \(0\bmod4h\), and no class point lies strictly inside the gap. If \(L\equiv3\pmod4\), the sole possible exception is the center \(E=d-h\). But then the exact equation requires \((L-1)/2\mid B\), since \(L\) is coprime to \((L-1)/2\). When all fresh primes exceed \(d\), this is impossible because \(1<(L-1)/2<d\).

Thus, **at a rough unitary cut satisfying the core hypotheses, an odd weird completion must have \(E\ge2d\)**, the first positive member of its class past \(\sigma(d)\). The \(L\equiv1\) case does not need roughness. The unaligned case really needs an additional obstruction rather than the parity argument alone.

## Exact three-core checks

| cut d | anchor limit A | deficiency D | threshold on distinct fresh bases | excess lower bound for weirdness |
|---:|---:|---:|---:|---:|
| 585 | 36 | 78 | 40 | 1170 |
| 1155 | 3 | 6 | 4 | 2310 |
| 43785 | 92 | 210 | 106 | 87570 |

These are *conditional on the first failed coin being the given divisor at the stated anchor*, not unconditional lower bounds on odd weird numbers. The listed cores all have full divisor adjacent ratio at most 3. Each old prime fails the local exchange budget if repeated. For 585 the explicit denominators \(5,9,15\) for the old primes \(3,5,13\) are sharper than the full deletion-density shortcuts, and its parity seam \(E=546\) would force \(7\mid B\). The exact core centers and inequalities are in the [replay](check-exchange-cut.py). The use of genuinely unitary divisors makes the old-sum arithmetic exact without assuming that the whole predecessor is squarefree or bounding the original number. General existence of such a dense cut or another applicable target repair is still open.
