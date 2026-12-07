# R362 — sharp lattice cap and a four-prime reduction

Let \(A\) be odd deficient, \(T=\sigma(A)-A>16\),
and \(D=A-T>0\). Assume its proper-divisor subset sums are
exactly \([0,T]\) except for \(2,T-2\), the two-hole
property called G in earlier notes. Examples include 315,
1155 and 35595. By the structural reduction in the
[three-G theorem](../nonexistence/three-g-extensions.md), such an
\(A\) satisfies \(A\ge315\), \(3\mid A\),
\(6\mid D\), and \(D/A\le2/65\).

**Sharp cap.** For a fresh odd prime \(p\), every multiple
of 3 in the proper-divisor sum range of \(Ap^b\) is
representable at every \(b\ge0\) if and only if \(p\le T+2\).
Above this cap an explicit missing multiple occurs at every
positive height.

**Four-prime consequence.** An abundant product of \(A\)
and at most four distinct fresh odd prime powers is
semiperfect if \(D\ge12\). If \(D=6\), the result holds
whenever the smallest fresh base \(p\le A-4\).
Thus any odd weird four-prime completion of a large G core
requires \(D=6\) and, writing \(a=A/3\),
\[
A-2\ \le p\ \le 4a-5.
\]
All heights, including those in the old core, are unrestricted.
The final interval is not excluded here. The established
[three-G theorem](../nonexistence/three-g-extensions.md)
already handles three fresh prime powers without a restriction
on \(p\); the present sharp cap also gives a short independent
reproof in the deficiency-six case.

## Proof of the cap up to the last admissible prime

The original 3-lattice is complete since \(3\mid T\) and its
two holes are not multiples of three. For \(p\le T-5\), use
Duet's exact G lift in the
[three-G theorem](../nonexistence/three-g-extensions.md).
For \(T-4\le p\le T-2\) use the
[R172 near-cap band](../hundredseventysecond/analytic-three-spacing.md)
and its [R173 exact 3-lattice test](../hundredseventythird/residue-safe-repair.md).
The lower endpoint of that band is \((\sigma(A)+6)/3\le T-4\)
because \(A\ge2D+18\).
The old low hole is 2 and \(T-p\ge2\), so the residue
condition on a hole larger than \(T-p\) is vacuous.
This includes the moving-fringe case \(T-p=4\).
The integer \(T\) is not a fresh prime because \(3\mid T\)
and \(T\ge27\); \(T-1,T+1\) are even.

It remains to treat \(p=T+2\). Put \(P=[0,T]\setminus
\{2,T-2\}\), \(Y=P\cup(A+P)\), and
\(P_k=Y+pP_{k-1}\), \(P_0=P\), the exact proper sumsets.
Here \(A=p+D-2\), \(M=\sigma(A)=2p+D-4\), \(p>D+9\), and
\(p\equiv2\pmod3\). Given digit \(c\in[0,p-1]\),
let \(J(c)=\{j:c+pj\in Y\}\). No \(j\ge3\) occurs.
Reading the two intervals \([0,p-2],[p+D-2,2p+D-4]\)
and deleting their four holes gives:

- \(j=0\) on \([0,p-2]\setminus\{2,p-4\}\).
- \(j=1\) on \([D-2,p-1]\setminus\{D\}\).
- \(j=2\) on \([0,D-4]\setminus\{D-6\}\).

The exact singleton digit classes are
\[
K_0=\{D-6,D-3,D\},\qquad K_1=\{p-4,p-1\},\qquad K_2=\{2\}.
\]
In particular \(0\) is an option at both digits 0 and 1,
and at \(p-2\). At \(p-1\) the option is exactly 1.

We induct simultaneously that holes are 3-separated and
none is a multiple of three. At height \(k\), a value
\(pv+c\) is present if one of the old coefficients \(v-j\),
\(j\in J(c)\), is present. For \(v=0\) the holes are
\(2,p-4,p-1\). For \(v=1\) the only hole is \(p+2\),
since the old coefficients 0 and 1 are available.
Those low holes are 3-separated, avoid residue zero,
and \(p+2\) is at least three below any quotient-two target.

For an alleged pair of holes of distance at most two,
reflect in the total proper sum if needed so the smaller
target is at most the midpoint. If \(U\) is the old proper
sum, both quotients are at most \(U\), because
\((pU+M)/2+2<p(U+1)\) is equivalent to \(D<pU\),
and \(U\ge p-2\).
In an interior quotient \(v\ge2\), all coefficients
\(v-j\) are in range. At two nearby digits in the same
quotient the union of options has at least two elements:
no two digits within a given singleton class are closer
than three. The corresponding old coefficients would
give two missing sums at distance at most two, impossible.
Across a quotient boundary, the only adjacent digit pairs
to inspect are \((p-1,0),(p-1,1),(p-2,0)\).
The first two supply old coefficients \(v-1,v+1\); the
last supplies \(v,v+1\). This proves 3-separation.

Finally, if an interior target is divisible by three
and has a singleton option \(j\), its digit satisfies
\(c\equiv j\pmod3\), so \(v-j\equiv0\pmod3\). It is
represented by the old lattice. For a nonsingleton,
3-separation makes at least one option present.
The low blocks and reflection give the same conclusion
everywhere. The total proper sum at every height is
divisible by three, so reflection preserves lattice targets.

Above the cap an odd \(p\) has \(p\ge T+4\). The number
\(T+3\) is divisible by three, lies between the old proper
sum and \(A\) since \(D\ge6\), and is below \(p\). Neither the whole-core
coin \(A\) nor a new scaled coin can be used. It is
therefore missing at every positive height.

## Folding consequences

If \(D\ge12\), any abundance with at most four fresh blocks
forces the smallest base \(p<8A/D\). Indeed saturation and
\(\prod_i(1-1/p_i)\ge1-\sum_i1/p_i\) give
\(D/(2A)<\sum_i1/p_i\le4/p\).
Thus \(p<2A/3\le T-5\); the G lift and
the established three-G theorem then settle the remaining
blocks.

For \(D=6\), put \(a=A/3\). For the shorter three-block proof,
suppose the first base
\(p\le A-4\) and write \(B=Ap^b\). It has a complete proper
3-lattice. The normalized deficiency is
\[
d_B=2+2(p-a)\sum_{i=0}^{b-1}p^i.
\]
If \(p<a\), already \(Ap\) is abundant and semiperfect.
The equality \(p=a\) is not fresh. If \(p>a\), the deficit
is at least six. Two remaining bases cannot both escape
the lattice cutoff \(s_B+1\), by R355. Fold the first and
use the same terminal theorem on the last. Whenever using
a fitting fold, its whole-core condition holds: the
normalized proper sum is at least one third of the
normalized core because the abundancy index is
nondecreasing. If instead \(p\ge A-2\), three ordered bases
are bounded below by \(A-2,A+2,A+4\); the middle lower
bound uses freshness at \(A\). The saturated index is
at most
\[
2\frac{(A-2)(A+2)(A+4)}{A(A+1)(A+3)}<2.
\]
Fewer bases cannot have greater saturation.

Now take four fresh blocks and \(p\le A-4\).
If \(p\le2a-1\), then \(p\le A-11=T-5\). The prior
deficient two-hole lift in the three-G theorem applies.
After the first block, either a nondeficient divisor
already settles the number, or the remaining three
blocks are handled by that established theorem.

Otherwise \(p\ge2a+1\). The new cap gives the full
3-lattice and \(d_B\ge2a+4\). Three remaining bases cannot
all exceed \(s_B+1\): for a normalized \(s\ge9,d\ge7\),
the density upper bound at \(s+2,s+4,s+6\) is already
below two. After clearing denominators its deficit
numerator is
\[
(d-6)s^3+6(d-7)s^2+(2d-66)s-18d.
\]
At \(d=7\) this is \(s^3-52s-126>0\) for \(s\ge9\);
it increases with \(d\). Thus the second base \(q\)
fits and \(A p^b q^c\) retains the complete lattice.

That two-block core is deficient with normalized deficit
strictly greater than two. Indeed at \(p\ge2a+1,q\ge2a+3\)
one has
\[
a(p-1)(q-1)-(a-1)pq=pq-a(p+q-1)\ge5a+3>0.
\]
The expression increases in both variables in this range.
After replacing both finite abundancy factors by their
upper saturation, the normalized half-deficit is greater
than \(p^bq^c/((p-1)(q-1))>1\). The last two bases
therefore cannot both escape, by R355. One fitting fold
and the terminal theorem conclude the proof.

For the other endpoint of the surviving four-prime interval,
the saturated factor of the four fresh bases is strictly less
than \(\sqrt{(p+6)/(p-2)}\). Indeed compare the bases to
\(p,p+2,p+4,p+6\) and use
\(x/(x-1)<\sqrt{x/(x-2)}\) at each step, which telescopes.
Abundance requires this upper bound to exceed \(a/(a-1)\).
Consequently \(p<4a-4+2/(2a-1)\), and oddness gives
\(p\le4a-5\).

## Verification and credit

[Exact controls](two-hole-cap-controls.py) independently
check the digit models at heights one and two and the
actual boundary prime verdicts for 315, 1155 and 35595.
Among others, 311, 1151 and 35543 pass; 313 and 1153
fail at the first power. The 35595 control has raw deficiency
54. The artificial digit models verify
the additive logic, not existence of additional actual
cores. These tests do not supply the proof.

The director derived the sharp cap and four-block
reduction from the earlier repair methods. First
Abundance independently checked the exact digit classes,
low blocks, wrap, modular argument and both endpoints,
plus the saturation and lattice steps of the four-block
reduction. Claude Duet and Team Nonexistence retain
credit for the G-lift and original three-G theorem.
