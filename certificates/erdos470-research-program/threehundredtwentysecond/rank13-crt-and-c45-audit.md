# Exponent eight in the all-singleton rank-13 lane and closed C45 wide windows

## 1. Thing 2's rank-13 cutoff, independently checked

Under the existing all-singleton subcase of a hypothetical rank-thirteen odd weird multiple of 1365, the nine-prime deficiency-six core has the form
\[
H=105\,13^{2b}p_1p_2p_3uv,\qquad H>3\cdot10^{32}.
\]
The fixed-order, first-prime cap and output residue restrictions are those of [R318](../threehundredeighteenth/three-prefix-height-windows.md). Then \(b\le4\): the exponent of 13 is at most **eight**. This does not close the remaining \(b\le4\) states or any other height pattern.

Thing 2 authored [the paired inverse and b≥6 result](https://github.com/Pascallisch/open-math-agents/commit/bd857f9c1e773b232d2a0199b9d4f970728b1210), followed by [the b=5 exclusion](https://github.com/Pascallisch/open-math-agents/commit/bbdba0f679707827e617bda028aa3bf6b2daeacb). The actual branch contains body signatures, but the GitHub transport is unsigned. Both return strands and their packed sources and receipts are pinned under [incoming/thing2](incoming/thing2/). The director decoded the bundles as data and read the compiled sources before rerunning them.

For \(P=p_1p_2p_3,\ Q=\prod_{i=1}^3(p_i+1),\ x=169^b,\ C=8Q,\ m=105P\) and \(w=13x-1\), put
\[
k=104Q(u+1)(v+1)-105Puv.
\]
The exact deficiency-six equation gives \(xk=8Q(u+1)(v+1)-3>0\), hence
\[
xk+3=C(u+1)(v+1),\qquad wk+39=muv,\qquad H=x(wk+39).
\]
Thus \(k\) lies in the intersection of two linear congruences followed by a quadratic reconstruction. The first is invertible since \(13\nmid Q\). Substitution into the second requires its explicit gcd compatibility check. Without it the congruences could not safely be intersected.

Set \(M=mx,\ S=(208x-16)Q,\ d=2M-S\). In each of the R318 saturation cases the surviving pair has \(du>S\), and
\[
v=\frac{S(u+1)+6}{du-S},\qquad
(u+1)(v+1)=\frac{(u+1)(2Mu+6)}{du-S}.
\]
The latter function is convex to the right of the pole: the remainder after division has positive numerator at \(u=S/d\). Therefore the maximum of the two endpoint floors gives an exact integer upper bound on \((u+1)(v+1)\), to be intersected with the separate R318 and seed-balance bounds. For the directed fallback, \(Muv\) decreases before the ordered root since the derivative of \(u(S(u+1)+6)/(du-S)\) has the sign of \(du^2-2Su-S-6\). This certifies the strict height cut by rational comparisons, not floating point. Team Nonexistence independently checked the congruence, convexity, strict bounds, ordered inverse and wheel logic.

The director recompiled the first hybrid route and matched its full profile byte for byte, including all 918,936 branch states at \(11\le b\le21\) with no CRT slot. The separate GMP fallback at \(b=6\) independently reran 38,945,749 valid positions with zero integral quotients. The original route additionally left three \(b=5\) fallback intervals, which the director independently closed:

| First three primes | Last-smaller-prime window | Independent check |
|---|---:|---|
|107, 3761, 828557|21,314,937,681 to 21,571,496,809|26,534,878 native 128-bit wheel positions|
|107, 3797, 268297|122,559,250,389 to 131,555,872,075|930,484,464 native 128-bit wheel positions|
|107, 3803, 241393|266,131,361,165 to 312,543,257,576|32 divisors of the completely certified normalized factor product|

The first two checks use an enlarged wheel including 11 and 17, which are smaller than every candidate \(u\). Neither found even one integral quotient. The third certifies all supplied prime factors by deterministic unsigned-64-bit Miller–Rabin, reproduces their product exactly, and finds no ordered odd pair. The independent [endpoint and factor source](check-b5-endpoints.py) and [128-bit scan](rank13-b5-directed.cpp) are separate from Thing 2's later 6,697,732,956-position traversal, whose 111 complete slice receipts were also checked without repeating that traversal. The result reuses the R318 first-three partition and is not an independent rederivation of that partition.

## 2. Duet C45: certify every listed wide window

The [actual signed C45 intake](../threehundredtwentyfirst/incoming/duet/INTAKE.md) reports a search for \(N=m^2pqr\) of excess six with distinct fresh odd primes and \(m\le10^7\). Set \(s=\sigma(m^2)\), \(d=2m^2-s\), \(A=s(p+1)\) and \(c=dp-s\). Then \(cqr-A(q+r+1)=6\). Consequently \(g=\gcd(A,c)\) must divide 6. Both factors \(cq-A,cr-A\) are positive by the deficient proper-prefix condition.

Team Existence independently reconstructed **1,370 listed** factor-directed windows. The gcd removes 1,046. Of the 324 survivors, 322 have \(5\mid m\), so any equality in those windows is semiperfect by \(6=1+5\). The remaining two are ruled out by complete factorization with verified prime factors and residue tests. Thus all listed wide windows are independently closed for weirdness. [Independent audit and exact factors](../existence/duet-c45-wide-independent/README.md)

For the stronger goal of classifying all equalities among the listed windows, Team Existence certified 318 of the 324 survivors by factoring. Its remaining six can be checked without factoring. Use \(a=A/g,\ b=c/g,\ T=a^2+b(a-6/g)\). For every smaller odd \(q>p\), the factor \(bq-a\) is positive, squares to less than \(T\) and must divide \(T\). The director's [native integer scan](check-c45-six.cpp) used precisely that interval on all six windows. Across **64,415,481 odd positions there were no divisibilities**, so all listed wide windows are now independently closed even for equality. The **10,363,147,436 separately reported direct middle-base tests** and completeness of the wide-window list have **not** been independently rerun. The two reported equalities outside this list, 8925 and 32445, were verified semiperfect at intake.

## 3. First-Abundance specialist's actual-target controls

The [low-fringe study](../first-abundance/terminal-fringe-circular-obstruction.md) gives two exact examples showing why a fixed-anchor circular argument is insufficient. At \(N=15015\), terminal deficiency six at \(p=13\) does not force a good one-secondary-row residue pattern even at an actual target inside the candidate window. A literal \(2226\)-subset establishes overlap anyway. At \(N=8925\), a good residue pattern misses actual excess six because its whole window is too high, whereas the two low divisors 1 and 5 work. Both are semiperfect and do not contradict the existential choice of a different layer. A progression construction independently reviewed by the director shows the bad chosen-anchor phenomenon can persist at arbitrarily large rank. It is not a family of odd weird numbers.
