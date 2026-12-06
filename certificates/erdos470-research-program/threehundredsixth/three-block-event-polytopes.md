# A three-block signed height reduction without a prime-spread hypothesis

Let \(H=M p^a q^b r^c\) be odd and satisfy \(\sigma(H)=2H-6\). Here \(p<q<r\) are distinct fresh complete prime-power blocks, with all three heights positive and even, and \(\gcd(M,pqr)=1\). Consider a regime with \(p\to\infty\) and \(\log M/\log p\le1+o(1)\), as occurs at a fixed-three-block first fold failure in [R301–R304](../threehundredfourth/signed-optimized-stop-marker.md). No bound is assumed on \(q/p\) or \(r/p\) or on the exponents in advance.

Then eventually **only the 34 base-ordered triples in the exact table** can occur. In particular
\[
 a+b+c\le18,\qquad (a,b,c)\le(12,10,6)\ \text{coordinatewise},
\]
and the sizes satisfy
\[
 q\le p^{2+o(1)},\qquad r\le p^{5+o(1)},\qquad H\le p^{33+o(1)}.
\]
For reference, the largest weighted-height value 32 permitted by the closed relaxation occurs in the \((6,6,4)\) profile at \((\log q/\log p,\log r/\log p)=(9/5,19/5)\). This is an extremum of the necessary envelope, not evidence of a number with those proportions. The result does not exclude all three-block cases or any arbitrary number of blocks. [Full table and exact values](three-polytope.txt).

There is also an **effective statement**. If \(\log p\ge30000\) and \(M\le p^{1+1/10000}\), the same 34 profiles and the same exponent bounds hold. In this finite version the upper exponents on \(q,r,H\) can be taken as \(201/100,301/60,33.0801\), respectively. These are sufficient entry thresholds for this reduction, not numerical exclusion bounds for all other cores.

## All actual events occur before the marker

For any marked \(u^e\) let \(R=H/u^e\) and \(d_R=2R-\sigma(R)>0\). The exact identity
\[
 (2R-d_R u)(1+u+\cdots+u^{e-1})=d_R-6
\]
has a nonzero integer coefficient since \(u\nmid2R\). That coefficient cannot be negative when \(u>6\) and \(e\ge2\); the right side would otherwise have magnitude at least \(u+1>5\) despite \(d_R\ge1\). Put \(h=2R-d_Ru>0\). The equivalent identity \(h u^e=\sigma(R)-6(u-1)\) shows \(u^e<2R\), hence \(u<\sqrt{2R}\). For \(R>72\) this gives \(6u<R\). In particular its correction height \(u^{e+1}\) is strictly below \(H/6\). The same applies to every marked block, and its earlier activation is below the marker too. This step permits using **actual** event order, with no guessed completion of the schedule.

## Limit envelope and effective padding

Write \(y=\log q/\log p\) and \(z=\log r/\log p\). R304 with three blocks and \(B=37\) gives \(H\le6(37M)^{40}\). Every fixed regime above therefore has \(a+by+cz\le39+o(1)\); the exponents, all even and positive, eventually sum to at most 38. The coordinates \(y,z\) are bounded independently of the selected triple. The weighted bound alone uses no assumption on their spread.

The three activation heights on normalized logarithmic scale are \(1,y,z\); the respective correction heights are \(a+1,(b+1)y,(c+1)z\). For a particular chronological order impose nondecreasing heights, the three activation orders and each activation before its correction. For every event with normalized height \(X\), R304 gives the gate
\[
        X\le \frac{\log(37M)}{\log p}
             +\sum_{\rm active} x_i+\sum_{\rm completed}a_i x_i,
             \qquad (x_1,x_2,x_3)=(1,y,z).
\]
This upper bound uses \(p_i-1<p_i\) in the active denominator. The active and completed states are those **before** the event itself. Taking a subsequence with fixed heights and order and with convergent \((y,z)\), the constant term becomes at most one. Allowing nonstrict order is essential: a limiting tie need not be an actual tie. With finitely many height triples and orders, a profile absent from all closed limit cells cannot occur arbitrarily far in the given regime. The same compactness argument bounds the trace of \(y,z,a+by+cz\) by the exact maximum plus \(o(1)\). Dividing \(\log H\) by \(\log p\) adds at most \(1+o(1)\) to the weighted value.

For the effective version, \(\log(37M)/\log p<1.01\), and
\[
   a+by+cz\le39(1+1/10000)+(\log6+40\log37)/\log p<39.01.
\]
The even-height cap 38 still follows, and chronological rows still have **zero** slack. It suffices to relax only the six gate constants and total-height constant by \(1/100\). The same exact profile set survives this relaxation, with coordinate maxima \(201/100,301/60,802/25\) for \(y,z,a+by+cz\); the stated \(H\) exponent adds \(1+1/10000\).

## Exact verification of the finite reduction

There are \(\binom{19}{3}=969\) ordered even positive exponent triples summing to at most 38, and 15 orders respecting increasing activations and the three pairing constraints. A fixed pair of triple and order gives an explicitly bounded two-variable polyhedron cut out by affine rational inequalities. Each nonempty such cell, including a segment or single point, has a vertex at the intersection of two independent active boundary lines. The first algorithm tests those intersections by cross multiplication. The second constructs the same inequalities independently from the accumulated block state, then eliminates one variable by pairing its upper and lower affine bounds. Both algorithms agree on feasibility and on three projected extrema for every cell, with and without the effective slack. They give **83** nonempty closed order cells and **34** ordered exponent triples out of 14,535 schedule tests. [Reproducible dual exact algorithms](exact-three-polytope.py).

Director extension using the signed event bound and actual last-block identities. Team Nonexistence independently checked the normalized scope, chronology, and exact profile calculation. The effective test certifies the same necessary profile list, not a list of solutions.
