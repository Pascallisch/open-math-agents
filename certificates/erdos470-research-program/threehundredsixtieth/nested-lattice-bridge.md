# R360 — one subgroup of residues suffices for the lattice bridge

Let \(A\) be odd deficient, and let \(h\mid\gcd(A,\sigma(A))\).
Put \(a=A/h,\ S=\sigma(A)/h,\ s=S-a,\ d=a-s>0\).
Assume that the proper-divisor subset sums contain the complete
lattice \(0,h,\ldots,hs\). Fix \(j\mid h\). Instead of an ordinary
integer interval, assume only that the same proper sumset contains
all \(j\)-multiples between \(jg\) and \(hs-jg\), for an integer
\(g\ge1\). In units of \(j\) write
\[
W=hs/j-2g.
\]
Let \(p\) be a fresh odd prime and \(c\) a proper divisor of \(A\)
such that \(j\mid c\). With \(D=S-p+1\) and
\[
C=g+\left\lceil\frac{\max(0,g-(h/j)D)}{p-1}\right\rceil,
\]
assume \(D\ge0\), \(p\le W+1\), \(pW\ge A/j\), and
\[
h(d-1)+jC\ \le cp\ \le h(s+1)-jC.
\]

**Then the complete proper \(h\)-lattice persists in \(A p^u\)
for every \(u\ge0\).** Any abundant completion by one more fresh
odd prime power is semiperfect. For \(j>1\) the repair uses only
one subgroup of the ordinary residues, and does not require any
ordinary contiguous center.

## Proof

Use the dense strip of the proper \(A\) row in units of \(j\).
Its endpoint difference is \(W\). If \(J_i=\sum_{k=0}^i p^k\),
the previous \(i\) rows have interval length \(WJ_{i-1}+1\)
in these units, at least \(p^i\) by \(W\ge p-1\).
The next scaled strip therefore joins. After the last row,
the optional distinct whole-core coins \(A,A p,\ldots,A p^{u-1}\)
are \(j\)-multiples and each fits by \(pW\ge A/j\). Thus
\(B_u=A p^u\) has a proper \(j\)-strip of fringe \(jgJ_u\)
in the original units.

In the \(h\)-lattice induction of
[R358](../threehundredfiftyeighth/oversized-lattice-bridge.md),
a missing normalized coefficient \(w\) in the unscaled middle
would need the residual \(hw-c p^{u+1}\) in the proper strip of
\(B_u\). If the new top-row subset already uses \(c\), reflect
the **entire target** in the full proper-divisor sum first as
in R358, and complement the completed certificate back.
The residual is a \(j\)-multiple since \(j\mid h,c\). The
height identities of [R359](../threehundredfiftyninth/expanding-fringe-bridge.md)
show the needed margin, in units of \(j\), is
\[
g+\frac{(g-(h/j)D)(1-p^{-u})}{p-1}.
\]
It is at most \(C\) at every height. Hence the residual falls
within the propagated strip. There is nothing to repair if
the two unscaled \(h\)-bands already overlap or meet. The
translated bands join because \(S\ge p-1\), proving the
lattice induction. If \(B_u\) is nondeficient it is already
semiperfect by its complete \(h\)-lattice. Otherwise apply
the all-height terminal result of
[R355](../threehundredfiftyfifth/normalized-terminal-lattice.md)
to \(B_u\) and the final fresh prime.

## Two escaped primes at index three

Suppose \(h=3j\), \(s\ge4\), \(d=2\) or \(3\), and the inner
strip has \(1\le g\le\lfloor(s-d+1)/2\rfloor\). Then **every
abundant completion by two distinct fresh odd primes \(p<q\)
both exceeding \(s+1\), at any positive heights, is semiperfect**.
Choose \(c=j\). Saturation as in R358 gives \(p<S+1\), hence
\(p\le2s+d\) and \(D\ge1\). The bound on \(g\) gives
\(W=3s-2g\ge2s+d-1\), so \(p\le W+1\); since \(p\ge s+2\),
\(pW\ge3(s+d)=A/j\). Also \(C\le g+1\). The upper toggle
margin follows from \(2s+d\le3(s+1)-(g+1)\).
For the lower margin \(p\ge3(d-1)+C\), if \(d=2\) use
\(s\ge5\) odd and \(p\ge s+2\). If \(d=3\), \(s\) is even
and \(p\ge s+3\); for \(s\ge6\) this is at least \(6+g+1\).
At \(s=4\) the possible \(g\) is 1, hence \(C=1\) by \(D\ge1\).
Thus both margins hold. When \(g=1\), the endpoints make
the inner lattice complete and the elementary R355 fold is
already enough. The point of the new result is that \(g>1\)
is also permitted.

## Exact control with no ordinary center

Take \(A=1989=3^2\cdot13\cdot17\), \(h=117\), \(j=39\),
\(p=19\), \(c=39\) and \(g=1\). Then
\((a,S,s,d)=(17,28,11,6)\), \((W,C)=(31,1)\).
The ordinary midpoint positions 643 and 644 are both absent
from the proper subset sums. Thus there is no nonempty symmetric
ordinary center at all. Nevertheless the \(39\)-strip and
\(117\)-lattice are both certified by literal bitsets at
heights zero, one and two. \(p=19>s+1\), and appending
the fresh \(q=5\) gives the strictly primitive abundant number
188955 with excess 15210. Its explicit sum of proper divisors
is in the [exact controls](nested-controls.out).
Here \(q\) is below the escape threshold, so this example
demonstrates the bridge itself, not the two-escape corollary.

A second control shows why the inner strip need not itself be
a complete lattice. For \(A=7155=3^3\cdot5\cdot53\), \(h=135\),
\(j=5\), \(p=47\), and \(c=45\), use \(g=25\).
The proper \(5\)-lattice misses 120, but its central strip
and the complete proper \(135\)-lattice both check. Here
\((a,S,s,d)=(53,96,43,10)\), \(W=1111\), \(C=25\).
The ordinary target 2199 is absent, so any ordinary symmetric
center has fringe at least 2200. The old R359 coin margin
therefore requires \(3415\le47c\le3740\), which no proper
divisor satisfies. The nested repair meets its margin, and
appending \(q=11\) gives the strictly primitive abundant number
3699135 with excess 66690. The retained strip, complete
\(135\)-lattice and excess certificate are checked exactly.

Director derived the nested repair and the index-three
consequence, and constructed and replayed the actual control.
First Abundance independently audited both joins, residue
alignment, reflection and the at-any-height conclusion.
