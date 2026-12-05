# Recover the actual excess with a normalized exchange reservoir

Let \(N\) be odd with positive even excess \(E=\sigma(N)-2N\), and let \(d\) be a proper divisor with \(d\le E<2d\). Take any \(g\mid\gcd(d,E)\), and put \(m=d/g\). Write \(P(m)\) for the subset sums of distinct proper divisors of \(m\), including the empty subset. Neither unitarity nor deficiency of \(d\) is required.

Every scaled coin \(g x\) for \(x\) a proper divisor of \(m\) is a proper divisor of \(d\) and is below \(d\). For the anchor \(d\) alone, an omitted actual \(E\) therefore forces the odd positive number \((E-d)/g\) to be an actual gap of \(P(m)\). This is only a necessary condition. A second anchor or an exterior coin can repair such a gap.

## An exact reservoir for testing the real target

Take a set \(\mathcal A\) of anchors, all multiples of \(g\) among the proper divisors in \([d,E]\), including \(d\). Let \(\mathcal W\) be any collection of exterior proper divisors \(w<d\) with \(g\mid w\) and \(w\nmid d\). Use only coins in these sets and in the scaled proper divisors of \(m\). These are disjoint coin sets. At most one anchor fits since \(E<2d\).

Let \(H=P(m)+\mathrm{SS}(\mathcal W/g)\), a sumset of integer subset sums. Within this reservoir, **there is a representation of \(E\)** exactly when \(E/g\in H\), or some \(a\in\mathcal A\) satisfies \((E-a)/g\in H\). If the number of anchors exceeds the number of odd gaps of \(H\) through \((E-d)/g\), then one of the anchored tests must succeed. The normalized distances are distinct positive odd numbers because \(E\) is even and each anchor is odd. This tests only the actual target, not the existence of a long proper-divisor interval.

The earlier exchange parametrization has a particularly simple normalized filter. For \(w<d\), \(w\mid N\), \(w\nmid d\), let \(c=\gcd(w,d)\), \(u=d/c\), and \(v=w/c\). Then \((u,v)=1\), \(1<v<u\), \(v\mid N/d\), and \(w=dv/u\). Thus
\[
g\mid w\quad\Longleftrightarrow\quad u\mid m,\qquad w/g=(m/u)v.
\]
Both directions also hold for arbitrary triples satisfying these divisibility conditions: \(u\mid d\) and \(v\mid N/d\) make \(w\mid N\), even when \(d\) is nonunitary. This extracts precisely the exterior exchanges usable in the chosen scaled lattice. A convenient sufficient choice of \(g\) is \(\gcd(d,\sigma(d))\) when \(\sigma(d)\mid\sigma(N)\), for example when every prime exponent successor in \(d\) divides the corresponding one in \(N\). This sufficient hypothesis is not required for the reservoir itself.

## Two strictly primitive abundant controls

- Team Nonexistence: \(N=43065,\ E=270,\ d=165,\ g=3,\ m=55\). The normalized anchor target 35 misses \(P(55)\). The exterior exchange \(w=87\) gives \(u=55,\ v=29\), so its normalized coin is 29 and the residue 6 is \(1+5\). Thus \(270=165+87+3+15\).
- Director: \(N=7245,\ E=486,\ d=345,\ g=3,\ m=115\). The normalized anchor target 47 misses \(P(115)\), whose total proper divisor sum is 29. The second anchor \(483\) has normalized target 1, so \(486=483+3\).

In both controls \(d\) is nonunitary, \(\sigma(d)\mid\sigma(N)\), and removing any one prime leaves a deficient integer. Neither control asserts \(d\) is the first cut for a specific interval method. An omitted normalized target is not sufficient for weirdness.

Director derived the multi-anchor criterion and the normalized exchange filter. Team Nonexistence derived the unitary actual-target reduction, verified its extension to arbitrary \(g\), and supplied the first control and the exterior repair. [Team proof](first-cut-unitary-actual-target.md) · [Integer replay](check-anchors-and-suppliers.py)
