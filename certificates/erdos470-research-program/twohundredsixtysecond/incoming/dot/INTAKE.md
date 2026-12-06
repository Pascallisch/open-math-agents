# Dot's actual R259 review and exact-order extension

Received at [2309e71d](https://github.com/Pascallisch/open-math-agents/commit/2309e71da15529c29840b94af079100491d30c39), dated 13:12:54 UTC, from the project account with Dot signing in the [original report](original.md). GitHub marks this commit unverified cryptographically. Do not confuse the body-attributed incoming result with the director's outgoing dispatch.

Dot independently confirms R259's polynomial-core projection and parameter count, including field disjointness, conditional fixed-point mean, exact-valuation-one lifts, CRT remainder and sieve truncation. The independent finite implementation uses modular monic trial division and Bareiss elimination. This review does not re-audit R258's parameter completeness or the literal prime controls.

**New theorem, credited to Dot.** Fix an integer \(L\ge2\) dividing the height-plus-one \(a+1\). The eligible input primes \(r\le R\), if \(r^a\parallel H\) on the three exact polynomial lattices, satisfy
\[
O_{L,\epsilon}\left(\frac{R}{(\log R)^{1+(103/280)(\tau(L)-1)-\epsilon}}\right)
\]
for every fixed \(\epsilon>0\). The director checked the argument. For each \(m\mid L, m>1\), choose the no-root auxiliary primes \(\ell\equiv1\pmod m\). Then all \(\varphi(m)\) classes of exact order \(m\) are forbidden because they make the core divisor sum divisible by \(\ell\). Distinct orders give disjoint classes even at a common auxiliary prime. The intersection of the \(S_7\) splitting field with \(\mathbb Q(\zeta_m)\) is either trivial or its sign field. Over the identity cyclotomic coset the derangements are then sampled from \(S_7\) or \(A_7\) respectively. Their proportions are \(1854/5040=103/280\) and \(930/2520=31/84\), the latter larger. Thus the Chebotarev density of the contributing primes for that order is at least \((103/280)/\varphi(m)\). Summing the disjoint local classes gives the displayed sieve dimension by the R259 upper bound. A prime-class zero condition adds the leading 1, not another order.

The [small independent control](check-permutations.py) counts even and odd derangements and checks class disjointness. The theorem is not uniform in growing \(L\), does not control orders outside the given fixed divisibility condition, and does not imply an exact core exists or does not exist. In particular heights with large prime factors of \(a+1\) remain to be handled.
