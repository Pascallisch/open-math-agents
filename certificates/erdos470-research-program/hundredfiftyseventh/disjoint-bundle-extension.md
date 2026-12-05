# Repair an actual divisor target with disjoint residue bundles

Let \(N\) be odd, let its excess \(E=\sigma(N)-2N\) be positive and even, and take a proper divisor \(d\) with \(d\le E<2d\). Choose \(g\mid\gcd(d,E)\), put \(m=d/g\) and \(t=(E-d)/g\). The [previous reservoir](../hundredfiftysixth/normalized-exchange-reservoir.md) uses coins divisible by \(g\). We now allow coins not divisible by \(g\), as long as they come in disjoint groups with sum \(0\bmod g\). Such coins cannot overlap the scaled proper divisors \(gD_{\rm prop}(m)\), even if a coin happens to divide \(d\).

Any subset of proper coins not individually divisible by \(g\) whose sum is divisible by \(g\) can be partitioned into disjoint groups of at most \(g\) coins each with the same zero residue property. Indeed, if \(g\) or more coins are present, compare the \(g+1\) prefix sums of the first \(g\) coins modulo \(g\) and remove one nonempty zero-sum block. Continue. Any remaining set of fewer than \(g\) coins already has sum divisible by \(g\). This is an exact decomposition, not a guarantee of enough short or cheap groups. At \(g=3\), a minimal nonempty group of nonzero residues is exactly an opposite pair, or a triple of one residue.

## Odd interval recovery using just pairs

Fix one of the anchors divisible by \(g\), for example \(d\). Suppose allocated scaled coins give every odd normalized value in \([L,L+2W]\), for odd \(L\). A pair of distinct unused odd coins of opposite residue modulo \(g\) has size \(2g b\) for an integer \(b>0\). Assume all pairs are disjoint from one another and from allocated coins and anchors. In any chosen order satisfying
\[
 b_i\le W+1+\sum_{j<i}b_j,
\]
their shifts extend odd coverage to \([L,L+2W+2\sum b_i]\). The proof is induction: an odd interval and its even translate overlap or touch without missing an odd integer precisely under the displayed upper bound. An anchor whose normalized residual lies in the interval now represents the actual excess. There is no rank or exponent restriction.

An immediate sufficient supply test uses only unused nonzero-residue coins at most \(g(W+1)\). If their counts in the residue classes are \(c_j\), one can select \(\sum_{1\le j<g/2}\min(c_j,c_{g-j})\) pairs; each is initially affordable since \(b_i\le W+1\). Their normalized extent is at least twice their count, even without using their actual weights.

## Multiplicative sources

For distinct odd multipliers \(u,v\) with \(u+v=2gh\), take any set of positive \(x\mid N/\operatorname{lcm}(u,v)\) with \(\gcd(x,uv)=1\), \(g\nmid ux\), and both \(ux,vx<d\). Then \((ux,vx)\) are pairwise disjoint off-lattice pairs of size \(2g h x\). A collision between the families would force the same valuations at every prime of \(uv\), hence \(u=v\). In particular multiplicative translates can supply actual shifts \(b=h x\), not hypothetical intervals.

Team Nonexistence also found a fresh-prime construction: if \(d q_1q_2\mid N\) with distinct primes \(q_1,q_2\nmid d\) and \(g\mid q_1+q_2\), then \((q_1x,q_2x)\) for all \(x\mid d\) are disjoint exterior pairs. Their coins are proper and outside \(d\). Here even if one coin is itself divisible by \(g\), reserve the pair before allocating any exterior coins. The maximum gap in full-divisor subset sums of \(d\) is
\[
\Delta=\max_j\left(x_j-\sum_{i<j}x_i\right)
\]
for its ordered divisors \(x_j\). The lower bound follows from the gap between sums using only earlier coins and any sum using \(x_j\) or later. The upper bound follows by adjoining translated copies inductively, with the only possible new maximum the separation of the end of the old set from the start of its translate. Applying the pair criterion with \(h=(q_1+q_2)/(2g)\) recovers the complete odd interval through \(L+2W+2h\sigma(d)\) if \(h\Delta\le W+1\). The valid argument uses the full divisors of \(d\) as shift labels, not as overlapping original coins.

## Verified actual controls

1. \(N=5985,\ E=510,\ d=285,\ g=15\) is strictly primitive and \(d\) is nonunitary. Every divisor of \(N\) divisible by 15 and at most \(E\), taken together as a full coin set, misses \(E\). The opposite residue pair \(9,21\) repairs the anchor \(315\): \(510=315+9+21+15+45+105\).
2. \(N=600495,\ E=2850,\ d=1995,\ g=95\) is strictly primitive with nonunitary \(d\). The stronger all-multiples-of-95 test also misses \(E\). The two off-lattice coins \(43,147\) repair it: \(2850=1995+43+147+665\).
3. \(N=43065,\ E=270,\ d=165,\ g=3\). The pair construction \(u=1,v=5\) at \(x=1,11\) supplies the distinct pairs \((1,5),(11,55)\). Neither alone repairs the anchor in the scaled proper-divisor set, but both do: \(270=165+1+5+11+55+33\).
4. Team Nonexistence's control \(N=15015,\ E=2226,\ d=1155,\ g=7\) starts with every odd target from 45 to 75 in \(P(165)\). The exterior pairs \((39,143),(91,273)\) yield shifts 26 and 52, costing 13 and 26 on the half-axis. The criterion gives 153 and this represents \(E\). The older reservoir happens to admit a different representation here, so this illustrates interval expansion rather than failure of all older coins.

The first two examples show a strict expansion over a recovery method confined to multiples of the normalizer. The third and fourth check two-step composition. None says that every possible odd weird number must have enough short zero-sum bundles or a suitable seed interval. Team Nonexistence independently proved the pair extension and fresh-prime construction and supplied its control. The director derived the nonmultiple reduction, complementary residue count, general multiplicative multipliers and additional controls. [Team proof](zero-sum-bundle-reservoir.md) · [Integer replay](check-disjoint-bundles.py)
