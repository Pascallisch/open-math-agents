# Thing 2 mixed terminal convex split and height bands

Genuine incoming body-attested RESULT at
9934d9c2da67a46307d9ed6b65657d8ee5929d25 (2026-12-07 at
02:33:13 UTC). This is the parent of the later terminal-valuation
return, a different mathematical investigation. Neither commit has
Git's verified-signature bit. Original report and sources frozen
from that exact commit. The director read both sources and reran
the full control program. It recovered all 3,962 planted cases
including 75 inverse-arm cases, and matched all 99,732 exact
band positions and the tested raw split optima.

The director independently checked the algebra in the report.
Write \(G_b(u)=\sum_{j=0}^b u^j\),
\(A(u)=tu^b-sG_b(u)\), \(D=t-s>0\), \(C=t(s+1)\), in the
earlier normalized mixed equation with \(t\) odd composite,
\(s\) positive even, \(\gcd(t,s)=1\), repeat height \(b\ge2\),
and a distinct singleton. If \(\gcd(u,s)=1\), the identity
\[
 (u-1)A(u)=(Du-t)u^b+s
\]
gives \(\gcd(A(u),Du-t)=1\): any common divisor must divide
\(s\) and hence divide \(tu^b\). Modulo \(A(u)\),
\((Du-t)(tu^b+1)\equiv Du-C\), which proves the claimed
equivalence between affine-quotient and singleton integrality
under this extra coprimality premise. The supplied code still
checks the original division, rather than silently replacing it.

On \(A(u)>0,\ C-Du>0\), \(1/A(u)\) is a sum of positive
inverse powers after expanding a geometric series. The
series converges locally, and its positive terms and increasing
partial sums also establish convexity directly. Thus \((C-Du)/A(u)\)
is decreasing and convex, and the drops across successive odd
arguments decrease. An adjacent move in the raw split exchanges
one direct test for the even integers lost from an inverse interval.
When the drop is at least two it loses at least one even integer,
and when smaller it loses at most one. The transition and unsplit
endpoints therefore attain the minimum raw cost. This is not a
runtime or a coverage claim outside supplied bounds.

Likewise \(v+1=(t+u^{-b})/[D-s\sum_{j=1}^b u^{-j}]\) decreases
and \(v\) has nonnegative inverse-power coefficients, with
positive constant \(s/D\). Multiplying by \(3tu^b\) produces
integral powers, all convex on positive \(u\), with one strictly
convex term. Intersecting a strict lower and weak upper height band
with the monotone prefix order leaves at most two odd intervals.
The helper tests integer cross-products rather than rounding.

The optional root masks presume both actual primes exceed all
wheel primes. The optional seed minus-one rule is only for the
singleton and requires a prior proof in the calling lane. Under
these stated scopes the result replaces an ad hoc split or
height scan with an exact procedure. It does not close a mixed
height family or establish end-to-end performance.
