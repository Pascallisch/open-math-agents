# R359 — an expanding ordinary fringe removes the gap test

Use the notation and initial complete proper \(h\)-lattice in
[R358](../threehundredfiftyeighth/oversized-lattice-bridge.md).
Thus \(A\) is odd and deficient, \(h\mid\gcd(A,\sigma(A))\),
\(a=A/h,\ S=\sigma(A)/h,\ s=S-a,\ d=a-s>0\). Suppose the
ordinary proper subset sums of \(A\) contain \([g,hs-g]\),
with positive integer \(g\). Set \(W=hs-2g\).

**Theorem.** Let \(p\) be a fresh odd prime and \(c\) a proper
divisor of \(A\). Set \(D=S-p+1\). If

```
p ≤ W+1,      p W ≥ A,      D ≥ 0,
C = g + ceil(max(0,g−hD)/(p−1)),
h(d−1)+C ≤ cp ≤ h(s+1)−C,
```

then the proper divisors of \(A p^u\) contain the complete
\(h\)-lattice for all \(u\ge0\). An abundant completion by any
one further fresh odd prime power is therefore semiperfect.
This uses no upper bound on the maximum successive gap in the
ordinary proper sumset.

## Proof

Let \(J_j=1+p+\cdots+p^j\), with \(J_{-1}=0\). For each of
the disjoint proper-\(A\) rows at scales \(1,\ldots,p^u\), use
only the ordinary interval from \(g\) to \(hs-g\) in the
coefficients. Before the row at scale \(p^j\), the available
interval from the previous rows has length \(WJ_{j-1}+1\),
which is at least \(p^j\) because \(W\ge p-1\). Thus all
translations in the new scaled interval join, and the result
after the last row is the integer interval from \(gJ_u\) to
\((hs-g)J_u\). Its length is at least \(Wp^u+1\). For \(u\ge1\),
the whole-core coins \(A,A p,\ldots,A p^{u-1}\) are disjoint
from these rows. Each optional addition joins because the
largest such coin is at most \(Wp^u\). Thus in \(B_u=A p^u\)
the ordinary proper center can have the growing radius
\(G_u=gJ_u\).

Write \(s_u=(\sigma(B_u)-B_u)/h\) and \(d_u=(2B_u-\sigma(B_u))/h\).
The height identities are

```
d_u − 1 = (d−1)p^u − D J_(u−1),
s_u + 1 = (s+1)p^u + D J_(u−1).
```

In the R358 induction, the needed margins are
\(h(d_u-1)+G_u\le c p^{u+1}\le h(s_u+1)-G_u\).
Substitution and division by \(p^u\) give the common required
extra margin

```
g + (g−hD) (1 − p^(−u)) / (p−1).
```

Its supremum over \(u\ge0\) is
\(g+\max(0,g-hD)/(p-1)\), whose ceiling is \(C\).
When \(d_u\le1\) no repair is needed because the two full-row
bands already meet. Otherwise use R358's reflection of the
entire target if the chosen top row already uses \(c\); this
keeps the added \(c p^{u+1}\) disjoint from all earlier coins.
Finally the translated \(h\)-lattice bands join because
\(S\ge p-1\). The rest follows from the complete-lattice
terminal theorem in [R355](../threehundredfiftyfifth/normalized-terminal-lattice.md).

## What changes in an actual escaped family

For \(A=315\), \(h=3\), \(g=3\), one has \(a=105\), \(s=103\),
\(d=2\), \(S=208\), \(W=303\). With \(p=157\), the ordinary
gap in R358 is \(\Delta=2\), so its fit \(314\le304\) fails.
Here the new dense-row fit \(157\le304\) holds, \(pW>A\),
and \(C=3\) with \(c=1\). The completion with \(q=163\) is
actually abundant and its excess \(46758\) is represented by
proper divisors already in \(B_1=315\cdot157\).

In fact, for **every** saturated feasible two-escape pair
over either \(A=315\) or \(A=1155\), take \(h=g=3\), \(c=1\).
The exact core controls have such ordinary centers and complete
3-lattices. In both cases \(S=2s+2\), \(s\ge103\), and R358's
freshness and saturation bounds give \(s+1<p<S+1\).
Thus \(D\ge1\), \(C=3\), and all margins follow directly
from \(s+2\le p\le2s+2\) and \(W=3s-6\). Every abundant
completion over either given core at two escaping bases is
semiperfect, with no exponent or excess bound. This is a
scope-limited consequence, not a claim of novelty for every
such instance or of necessary density in general.

The optional [finite control scan](core-fit-scan.py) enumerates
odd cores through 2,000,000 with \(s\ge4\), normalized deficiency
2 or 3, \(h>1\), and a saturated feasible pair. Only the first
fresh odd \(q>p\) need be tested for saturation at each \(p\),
since the saturation factor decreases in \(q\). At \(h=1\)
the proper sumset misses 2 for every such odd core. There
are 52 retained complete-lattice cores and 13,523 \((A,h,p)\)
combinations. All 40 old sufficient-fit failures pass the
new theorem, as do the others. There are no normalized
deficiency-three cases at this finite screen. These counts are
controls for the theory, not an unrestricted classification.

Director derived the expanding-center theorem and exact
controls. First Abundance audited both joins and the all-height
repair, and found the sharper \(D\)-dependent margin and excess
of the 157,163 example. R358 remains an alternative when
preserving a fixed ordinary fringe matters.
