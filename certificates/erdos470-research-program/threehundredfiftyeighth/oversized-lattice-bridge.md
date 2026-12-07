# R358 — repairing the normalized gap across an oversized prime

Write \(A\) for an odd deficient core, \(h\mid\gcd(A,\sigma(A))\), and
\(a=A/h, S=\sigma(A)/h, s=S-a, d=a-s>0\). A complete proper
\(h\)-lattice means each of \(0,h,\ldots,hs\) is a sum of distinct proper
divisors of \(A\). Individual divisors in such a representation are not
required to be multiples of \(h\).

**Bridge theorem.** In addition to the complete lattice, assume the
ordinary proper-divisor subset sums of \(A\) contain the integer
interval \([g,hs-g]\) for some integer \(g\ge 1\), and their maximum
successive gap is at most \(\Delta\). Let \(p\) be a fresh odd prime and
let \(c\) be any fixed proper divisor of \(A\). If

```
p Δ ≤ h s − 2g + 1,       p s ≥ a,        p ≤ S + 1,
h(d−1) + g ≤ c p ≤ h(s+1) − g,
```

then \(A p^u\) has a complete proper \(h\)-lattice and an ordinary
proper-divisor center of radius \(g\), for every \(u\ge 0\). In particular,
for any distinct fresh odd prime \(q\), every abundant \(A p^u q^v\)
with \(v\ge 1\) is semiperfect. No assumption \(p\le  s+1\) is needed.

## Ordinary center, independently of gap repair

Use the disjoint rows \(p^j D\), for \(0\le  j\le  u\), where \(D\)
is the set of proper divisors of \(A\). The row sumset has gaps at
most \(p^j\Delta\). A contiguous interval of length at least this
gap can be translated by every achievable row sum, and the resulting
integer intervals join. At the \(j\)-th attachment the existing
interval length is \(hs\sum_{i=0}^{j-1}p^i-2g+1\), at least
\(p^{j-1}(hs-2g+1)\). The stated inequality gives the required fit.
After these rows and for \(u\ge 1\), the interval length is at least
\(p^u hs\). Append the distinct whole-core coins \(A p^j\) for
\(0\le  j<u\), which fit because \(ps\ge  a\). Their addition reaches
the ordinary proper-divisor sum minus \(g\), with left endpoint \(g\).

## Lattice induction using an off-lattice adjustment

Put \(B_u=A p^u\), \(a_u=B_u/h\), \(S_u=\sigma(B_u)/h\),
\(s_u=S_u-a_u\), \(d_u=a_u-s_u\), and \(T=p^{u+1}\).
The proper coins of \(B_{u+1}\) partition into all coins of \(B_u\)
and the top row \(T D\). By induction, the unscaled full row realizes
every \(h\)-multiple in the two normalized bands
\([0,s_u]\) and \([a_u,S_u]\), the latter by using \(B_u\).
The top row realizes every \(hTt\) for \(0\le  t\le  s\).

Fix such a \(t\). A possible missing target in the translated band
is \(h(Tt+w)\) with \(s_u<w<a_u\). The result is immediate if this
gap is empty. Otherwise choose any top-row representation of \(ht\)
using \(D\). If it uses \(c\), reflect the entire target in the total
of the proper coins of \(B_{u+1}\) and complement the top-row choice.
This replaces \((t,w)\) by \((s-t,S_u-w)\), still with \(w\) in the
unscaled gap, but now the chosen top-row subset omits \(c\). It
suffices to represent the reflected target since its certificate can
be complemented back. We may therefore add the coin \(cT\) to a
top-row subset that omits it. The remaining target, \(hw-cT\), is
in the ordinary proper center of \(B_u\) provided

```
h(d_u−1)+g ≤ cT ≤ h(s_u+1)−g.
```

Indeed the extremal values to check are \(w=s_u+1\) and \(w=a_u-1\).
These bounds persist: \(d_u=d p^u-S(p^u-1)/(p-1)\) and \(S\ge p-1\),
so \(d_u-1\le (d-1)p^u\) and \(s_u+1\ge (s+1)p^u\).
Multiplying the base inequalities by \(p^u\) thus gives the claim.
The physical coins used in the two rows are disjoint. This argument
does not presume that both signs of a change are locally available
in a chosen representation.

It follows that the full translated band \([Tt,Tt+S_u]\) is attained
in units of \(h\) for every \(0\le  t\le  s\). The bands join since
\(S_u=S(1+p+\cdots+p^u)\ge  p^{u+1}-1\). The last endpoint
\(Ts+S_u\) is exactly \(s_{u+1}\). This proves the induction.
If \(B_u\) is nondeficient, the lattice itself represents \(B_u\)
by proper divisors. Scaling preserves this property. Otherwise
apply the complete-lattice terminal theorem in [R355](../threehundredfiftyfifth/normalized-terminal-lattice.md)
to \(B_u\) and \(q\).

## Consequence for two escaped prime bases

Suppose \(s\ge 4\), \(d\ge 2\), and an abundant finite-height
\(A p^u q^v\) has distinct fresh odd primes \(s+1<p<q\). R355
gives \(d\le 3\). Independently, saturation and \(q\ge  p+2\) imply
\(S p(p+2)>2a(p-1)(p+1)\), i.e. the quadratic
\(-d p^2+2Sp+2a\) is positive. Its value at \(S+1\) is negative
and it decreases thereafter, so \(p<S+1\). The condition \(ps\ge  a\) follows from \(s\ge 4, p>s+1, a=s+d\le  s+3\). Thus in
this lane the only remaining bridge checks are the ordinary-center
fit and existence of a proper divisor \(c\) with the stated margins.
If both hold, there is no weird extension at any height or excess.
This does not prove those checks for all complete lattices and does
not close extensions with three or more escaping bases.

## Exact controls and provenance

- First Abundance's strict primitive abundant control has \(A=315\),
  \(h=3\), \(p=107\), \(q=109\), \(c=1\), \(d=2\), \(g=3\) and
  \(\Delta=2\). Both primes exceed \(s+1=104\). Its excess is
  \(65430=(315\cdot107)+31725\). The remainder is an explicitly
  attained proper divisor sum of \(315\cdot107\).
- At \(A=675\), \(h=5\), \(p=127\), \(g=23\), \(d=22\), the
  unscaled adjustment \(c=1\) fails the lower margin \(128\).
  The coin \(c=3\) meets both margins. Here \(p>s+1=114\); literal
  proper-coin bitsets verify both retained properties at heights 1
  and 2. This control tests the new adjustable coin, not abundance.

The director derived the bridge and two-prime consequence using the
R355 normalization and the earlier ordinary fold. First Abundance
independently verified the induction and saturation bound, supplied
the reflect-then-toggle repair and found the \(315\) control. The
director verified that control with explicit coins and supplied the
\(675\) control. The evidence is [replayable](bridge-controls.py).
