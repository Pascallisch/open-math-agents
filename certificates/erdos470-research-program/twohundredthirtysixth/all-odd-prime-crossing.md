# An unconditional closure for the full odd-prime first crossing at small core index

Fix an odd deficient core \(H\) (including \(H=1\)). Start at \(x\) beyond its prime factors and append **every odd prime** in increasing order until \(N=HP\) first becomes abundant. If
\[
 I(H)=\frac{\sigma(H)}H<\frac{677}{500}=1.354,
\]
then every sufficiently late crossing of this type is semiperfect. This includes **no core at all** (\(H=1\)), every odd prime core (in particular \(H=3\) and \(5\)), and any other fixed core under the indicated index. The previously reported full-progression BV criterion cannot cover these examples at modulus two. Here the stronger supplier input comes from a fixed-shift theorem. No uniform numerical onset is asserted, and arbitrary subsequences are not covered.

## Extracting a supplier reservoir from Baker–Harman

We use Baker–Harman (1998), *Shifted primes without large prime factors*, §7, (7.1), printed p. 356, for fixed shift \(a=-1\). Their notation in that estimate counts input primes in \([Z,2Z)\); the published Theorem 2 states infinitude, while the displayed estimate itself is uniform for sufficiently large \(Z\) and fixed sufficiently small \(\varepsilon>0\). Here is the required consequence, rather than an appeal to an unstated density theorem. [Primary paper, §7](https://bibliotekanauki.pl/articles/1390777.pdf#page=26)

Let \(\theta=677/1000\). The quantity \(\sum_{Z\le p<2Z}\log(p+1)=Z+o(Z)\) by the prime number theorem. Factor each \(p+1\), and split its log contribution by the prime factor \(r\) and multiplicity. The first-power contribution from \(r\le\sqrt Z\) is \(\tfrac12Z+o(Z)\): use Bombieri–Vinogradov for \(r\le\sqrt Z/\log^B Z\) at the two endpoints, and use \(\sum_{r\le t}(\log r)/(r-1)=\log t+O(1)\) to evaluate the main term. Weighting the aggregate prime-count error by \(\log Z\) is permissible with a larger log saving. For \(\sqrt Z/\log^B Z<r\le\sqrt Z\), Brun–Titchmarsh bounds the contribution by \(O(Z\log\log Z/\log Z)=o(Z)\). The first-power contribution from \(\sqrt Z<r\le Z^{\theta}\) is less than \((1/2-3\varepsilon)Z\) by (7.1) for \(a=-1\).

Higher powers make \(o(Z)\) total contribution. For \(r^k\le\sqrt Z\), \(k\ge2\), Brun–Titchmarsh gives \(O(Z/\log Z)\) after summing \((\log r)/\varphi(r^k)\), a convergent sum. For \(\sqrt Z<r^k\le2Z+1\) use the integer count \(O(Z/r^k+1)\). Its reciprocal term is \(O(Z^{7/8})\) because
\[
 \sum_{r^k>\sqrt Z,\ k\ge2}\frac{\log r}{r^k}
 \le Z^{-1/8}\sum_{r,k\ge2}\frac{\log r}{r^{3k/4}}
 =O(Z^{-1/8}),
\]
where the latter sum may even run over all integers \(r\ge2\). The sum of the added ones is \(O(\sqrt Z\log^2 Z)\). Fixed shifts cause no boundary issue.

Consequently the first-power contribution from \(r>Z^{\theta}\) is \(\gg Z\). Each supplier \(p\in[Z,2Z)\) has at most one such factor, since \(2\theta>1\) and \(Z\) is large. Its contribution is at most \(\log(2Z+1)\), so there are \(\gg Z/\log Z\) distinct suppliers. An individual \(r\) can serve at most \(O(Z/r+1)=O(Z^{1-\theta})\) suppliers. Thus at least \(\gg Z^\theta/\log Z\) distinct prime factors \(r>Z^\theta\) are supplied. This count is all that is needed, not a claim that suppliers or factors are equidistributed.

## Both sides of each shift precede the crossing

Choose fixed \(D\) with \(1/\theta<D<2/I(H)\), and put \(2Z=x^D\). For the full odd-prime range from \(x\) to \(x^D\), the sum of reciprocals tends to \(\log D\) and its sum of reciprocal squares tends to zero. Hence the limiting abundancy index with the core included is \(I(H)D<2\). This entire prefix is deficient and included before crossing, because the supplier factor has \(r>Z^\theta>x\) for sufficiently large \(x\), and the supplier belongs to \([Z,2Z)\). Here \(r<p\) because \(p\) is odd and \(r\) is an odd prime factor of the even number \(p+1\), so \(r\le(p+1)/2<p\). Every \(r\) and its supplier therefore appears. It follows that their distinct product divides the positive excess \(E=\sigma(N)-2N\) and is at least \(\exp(cZ^\theta)\) for some \(c>0\).

For modulus two, the [proper-center and optional-fold theorem](../twohundredthirtyfourth/ap-crossing-low-excess.md) would force \(E=O(x^4/\log x)\) in any weird first crossing. Its interval and upper-endpoint arguments extend verbatim to \(H=1\) with the following properness check: the starting ground after grade completion consists entirely of proper divisors of \(P_0\). Each later row multiplies such a divisor by a factor coprime to \(P_0\), so its \(P_0\) part remains proper and it cannot equal \(P_0R=N\), even with no core. The overshoot estimate from the deficient predecessor is unchanged. The two excess bounds contradict, proving the theorem.

**Robust supplier count.** The same supplier reservoir survives omission of a sufficiently small constant proportion of the \(Z/\log Z\) supplier *scale*, and omission of a sufficiently small constant times \(Z^\theta/\log Z\) of the potential large target primes: each missing supplier kills at most one edge and each missing target kills at most \(O(Z^{1-\theta})\) edges. This is an alternative deterministic inventory condition for the thinned-support theorem, when a separate retained starting center, tail fit and actual deficient direction are available. It does not assume these inventory conditions in arbitrary odd factorizations.

Director's argument. The literature scout independently checked the primary weighted estimate, signs, dyadic quantifier, the deduction of a reservoir and the special properness point for \(H=1\). The first-abundance specialist checked the crossing application separately. See the [literature audit](baker-harman-shift-one-audit.md) and [finite controls](check-odd-first-crossing.out).
