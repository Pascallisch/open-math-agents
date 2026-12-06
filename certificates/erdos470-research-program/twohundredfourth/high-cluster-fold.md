# Fold a large factor-two cluster at unrestricted rank

Write \(s(K)=\sigma(K)-K=s\). Suppose \(K\) has a proper-divisor subset-sum center \([g,s-g]\), with adjacent subset-sum gaps at most \(\Delta\). Here \(g\ge1\) and \(W=s-2g+1>0\). Let \(P\) be a product of \(m\ge2\) distinct fresh primes, with minimum \(b\) and maximum \(M\). The result below is for \(b\ge K\), where the original low center generally cannot be restored, and thus needs a different type of seed.

## General additive propagation

Use the [tied two-prime seed](../first-abundance/two-prime-nearby-bridge.md) with two tail primes \(p<q=p+d\), \(d\le W\), and
\[
 R=\max(0,\lceil(q-W)/d\rceil),\qquad
 a=p(2g+R)+dg+g.
\]
If \(R\le s-2g\), the rows \(1,p,q\) of proper \(K\)-divisors contain a symmetric interval \([a,(1+p+q)s-a]\). For self-contained verification, choose \(x,y,z\in[g,s-g]\) for the \(p,q,1\) rows respectively. At fixed \(t=x+y\), the attainable \(pt+dy+z\) form an interval, since steps of \(d\) are at most \(W\). When \(2g+R\le t\le2(s-g)-R\), the interval has length at least \(W+dR\ge q\), so successive values of \(t\) overlap or are adjacent; the endpoints are precisely those just given.

Assume also
\[
 2a\le sb,\qquad sb\ge\Delta M,\qquad (m-1)sb\ge\Delta M^2,\qquad s\ge K/b .
\tag{1}
\]
Then all proper-divisor subset sums of \(KP\) contain
\[
 [a,\sigma(KP)-KP-a].
\tag{2}
\]

To prove this, each new row \(w\mid P\) carries all proper \(K\)-divisor sums multiplied by \(w\), with adjacent gap at most \(\Delta w\). A current interval of length at least \(\Delta w\) therefore joins every shifted copy from that row, leaving its lower endpoint \(a\) and adding \(sw\) to its upper endpoint. The seed length is at least \(sb\) by \(2a\le sb\) and \(p,q\ge b\), so one can complete every first-degree row. For degree \(j\ge2\), let \(e_{j-1}\) be the sum of all degree-\(j-1\) products of primes in \(P\). For any degree-\(j\) product \(w\), the \(j\) immediate predecessors of \(w\) contribute at least \(jw/M\). Replacing two factors of \(w\) by one outside factor gives another \(\binom j2(m-j)\) distinct degree-\(j-1\) terms, each at least \(bw/M^2\). The two families of terms are disjoint. Thus
\[
 e_{j-1}\ge \frac{jw}{M}+\binom j2(m-j)\frac{bw}{M^2}\ge \frac{mbw}{M^2}.
\]
At this stage the interval length is at least \(s e_{j-1}(1-1/m)\), since \(e_{j-1}\ge mb\) and the loss \(2a\) is at most \(sb\). By (1) it is at least \(\Delta w\). This works all the way through the \(P\) row, with no restriction on \(m\).

The resulting interval covers \([a,s\sigma(P)-a]\). Use the still-unused proper divisors \(Kw\), for \(w\mid P,\ w<P\), individually as optional coins. Each is at most \(KP/b\le sP\), and the current length \(s\sigma(P)+1-2a\) is at least \(sP\) because \(\sigma(P)-P\ge b\) and \(2a\le sb\). Each coin joins its translate; their total gives (2). No divisor is reused.

## The cluster itself guarantees a seed in the sole-3 family

Suppose the input is a sole-output-3 odd weird candidate after the first failed ordinary fold \(p_1=b\), with preceding core \(K\). Use the [verified starter profile](../twohundredth/sole-three-nine-large-primes.md) and the [signed-deficiency exclusion](../twohundredsecond/deficiency-six-and-late-fold.md). With \(\gamma=499/500\), these give \(K\ge55335\), \(g\le26\), \(\Delta\le3\), \(s\ge W>\gamma K\) and \(\delta=K-s\ge42\). Assume \(K\le b\le M\le2b\). Every fresh suffix prime has the shifted-smooth form \(2^i3^j-1\) with \(i\ge1\). Abundance implies
\[
 \sum_{r\mid P,\ r\ {\rm prime}}\frac1r>\frac{\delta}{2K}\ge \frac{21}{K},\qquad m>\frac{21b}{K}.
\]
In \([b,2b]\), each exponent \(j\) gives at most one value of \(i\), since the range for \(r+1\) has ratio strictly below two. Therefore \(m\le 1+\log_3(2b+1)<\log_2 b+3\le9b^{1/10}\); the last inequality uses \(\log_2 b<6b^{1/10}\), immediate from the maximum of \(\log x/x^{1/10}\). Combining gives \(W>2b^{9/10}\).

Put \(D=\lfloor b^{9/10}/2\rfloor\), so \(2D\le W\) and \(D\ge b^{9/10}/3\). There is a pair of primes of distance in \([D,W]\). If not, split the sorted prime list into clusters at adjacent gaps \(>W\). Every internal gap is then \(<D\), and a first displacement at least \(D\) from a cluster's minimum would be \(<2D\), impossible. Thus every cluster has span \(<D\).

A cluster of eleven terms is impossible. Order those terms instead by increasing \(i\) in \(r+1=2^i3^j\). Their \(i\)'s are different and \(j\)'s strictly decrease, by the ratio less than two. For consecutive terms \(r,r'\) in this exponent order, \(\gcd(r+1,r'+1)\le |r-r'|<D\). Since the larger \(i'\) term has the smaller \(j'\), its quotient by this gcd is \(2^{i'-i}>b/D\). Ten such steps give \(2^{i_{\max}-i_{\min}}>(b/D)^{10}\ge1024b>2b+1\), impossible. Each cluster therefore has at most ten terms. There are at most \(1+b/W\) clusters, so \(m\le10(1+b/W)<21b/K\), a contradiction using \(b\ge K\) and \(10(1+1/\gamma)<21\).

Take the guaranteed pair. Because \(s\ge W>2b^{9/10}\), the inequalities \(D\ge b^{9/10}/3\) and \(b\ge55335\) give \(D\ge32b/s\). Now \(R\le2b/D+1\le s/16+1\), since \(q-W\le p\le2b\). This is at most \(s-2g\). Using \(p\le2b,\ d\le W\le s\le K\le b\) in the expression for \(a\) gives
\[
 2a\le b(10g+4R)+2g\le sb,\qquad
 a\le b(5g+2)+g+12b^{11/10}.
\]
The remaining conditions in (1) follow from \(s>\gamma K\), \(M\le2b\), \(\Delta\le3\), and \(m-1>21b/K-1\ge20b/K\). In particular \((m-1)sb>20\gamma b^2\ge\Delta M^2\).

Therefore a sole-3 odd weird candidate with this high clustered suffix must satisfy
\[
 0<E<a\le b(5g+2)+g+12b^{11/10}\le132b+26+12b^{11/10},
 \qquad E=\sigma(N)-2N.
\]
Indeed (2) represents every \(E\ge a\), as its upper endpoint is \(E+N-a\ge E\). The latter holds since \(N=KP\ge Kb\ge a\), by \(2a\le sb\) and \(s<K\). Otherwise the complement would certify semiperfection.

This is a gap compression at **unrestricted suffix rank**, not a proof that the residual low excesses are impossible. It requires a sole-3 first-failure profile and a factor-two suffix, and does not apply when the suffix is spread over widely separated scales. On that family the hard part is now the first-crossing excess below a bound just above linear in its first failed prime, not an arbitrary target at the height of the full product.

Credit: First Abundance specialist for the tied interval seed; director for the combinatorial all-degree bound, shifted-smooth seed existence and excess corollary. The [independent First Abundance audit](../first-abundance/high-cluster-audit.md) and Team Nonexistence independently checked the new steps, without redoing the cited starter certificates. An [exact replay](high-cluster-check.py) also checks the inequalities and literal interval union for a high cluster with an actual low missing target.
