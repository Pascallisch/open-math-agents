# One second-prime candidate per remaining lopsided exponent box

Use the strong recovered 906465 fringe, the size bounds of the [two-terminal theorem](../two-terminal-rows/two-terminal-rows.md), and the lopsided hypotheses of the [singleton inverse](lopsided-singleton-inverse.md). In particular $D(M)=210$, $P=L+t$ where $L=M/105$, $t\ge2$ is even, $S=\sigma(M)=210(L-1)$, $r=Q/P>s_W/2$, $s_W=W-210$, and $r<L/t$. Assume every prime of $M/W$ is above 92, and in this recovered context at least 393401. The result is conditional on these predecessor hypotheses. No actual odd weird number is claimed.

The earlier exponent truncation yields seven small boxes. The separate [repeated-second-prime lemma](lopsided-second-power.md) removes $(1,2)$ as a new minimal abundant weird case. Here the remaining five boxes with first exponent at least two reduce to the same genuine absolute gap as $(1,1)$. In a fixed box and for fixed $M,P$, there is at most one possible $Q$. The following deletion of $(2,3)$ leaves five tests that suffice to decide existence of a weird two-prime-power completion for each supplied recovered predecessor and supplied $P$.

## Recover a center above the small absolute band

Put $S_X=S(P+1)$, $d=210(t+1)$, and $G=F+4Q$. The [five windows](lopsided-singleton-inverse.md) for full sums of $MP$ are valid throughout $[F,S_X-F]$. For any $z\in[F+3Q,S_X-F]$, the three alternatives $z,z-Q,z-3Q$ cannot all be holes by the exact same difference-set argument. The unused proper coins $Q,3Q$ therefore make this entire interval available using the full $0$ and $P$ rows and those two coins in the $Q$ row.

Before inserting the remaining full $Q$-row divisors, subtract the total $4Q$ of the two already used coins from the represented length. This leaves outside width $S_X-7Q-2F+1\ge210Q$. Indeed $Q<LP/2$, $F\le L/6$ and $S_X=210(L-1)(P+1)$ give this by a wide margin. The sorted residual-row lemma from the earlier two-terminal proof now appends every remaining $Q$-row coin, preserving an interval at least
$$
 [G,\ S(1+P+Q)-G].
$$
Its length is at least $SQ$ because $S_X\ge 2G-1$. All three rows used to construct it are full rows with disjoint divisor coins and stay proper in the product under consideration.

Three useful row-scale inequalities are
$$
 SQ\ge210P^2,\qquad SQ+SP^2\ge210PQ,\qquad SPQ\ge210Q^2.
$$
For the first, use $Q/P>s_W/2>3$ and $P<2L$. For the second, $210PQ-SQ=dQ$, while $SP^2\ge dQ$ by $Q<LP/t$. The third uses $Q/P<L/2<L-1$. Also $S$ is much greater than $P$ and $F$, by the inherited bounds.

Process the remaining full rows below the top in increasing total degree and in the order written below. Start after the full degree-one rows. The prior-row sums stated here are sufficient *width* contributions, because the initial width is at least $SQ$; each later fold adds the full row total to that width.

| Box | Degree two below top | Degree three below top | Degree four below top |
|---|---|---|---|
| $(2,1)$ | $P^2,PQ$ | none | none |
| $(3,1)$ | $P^2,PQ$ | $P^3,P^2Q$ | none |
| $(2,2)$ | $P^2,PQ,Q^2$ | $P^2Q,PQ^2$ | none |
| $(3,2)$ | $P^2,PQ,Q^2$ | $P^3,P^2Q,PQ^2$ | $P^3Q,P^2Q^2$ |
| $(2,3)$ | $P^2,PQ,Q^2$ | $P^2Q,PQ^2,Q^3$ | $P^2Q^2,PQ^3$ |

Degree two uses the three inequalities directly. A pair $P^2Q^j,PQ^{j+1}$ uses the first and second inequalities multiplied by $Q^j$, with its $Q^{j+1}$ parent already available. A pair $P^3Q^j,P^2Q^{j+1}$ uses the first and second multiplied by $PQ^j$, with its $PQ^{j+1}$ parent already available. A trailing $Q$-power uses the third inequality after the preceding row in the same degree. These cover all successive folds in the table. The full-row maximum gap is at most $210$ times its scale.

Writing $w=P^aQ^b$ and $H_0$ for the total of all full rows below $w$, this gives $[G,H_0-G]$. The actual excess is $E=H_0-210w$. If $E\ge2G-1$, the top proper-$M$ row joins by the spacing bound, representing $E$ in the resulting proper-divisor center. If $G\le E<2G-1$, the lower interval already represents it, since $H_0\ge S(1+P+Q)>3G$. Thus any weird case has $E<G<S_X-F$. Low $E<F$ is handled by the old valuation and low coverage as before.

## The same true gap, and polynomial inversion

For $F\le E<G$, the five-window localization and the $Q,3Q$ shifts apply verbatim: they use only rows below $P^2$ and $Q^2$ and the absolute screened interval. They give $E<F+Q$ and the first window near $PW$. The odd-multiple-of-105 endpoints again reduce the necessary interval to
$$
 PW-d<E<PW.
$$
If this interval is a genuine $MP$ hole, it is not filled by new powers: $P>W$ here because $M/W$ has a prime base at least 393401 (and $M=W$ cannot be lopsided), so $P^2>PW>E$. Also $E<F+Q<2Q$, so among divisors involving $Q$ only $Q$ itself can occur. Exactly as in the singleton, the old gap and the test $E<Q$ or $E-Q\notin A(M)$ are therefore necessary and sufficient in the stated box.

For a fixed box put $X=MP^a$ and $d_a=D(X)\ge d$. Its exact surplus as a real polynomial of $q$ is
$$
 E(q)=(2X-d_a q)\sum_{j=0}^{b-1}q^j-d_a.
$$
At $b=1$ its slope is $-d_a$, and the gap has length $d$, so there is at most one integer $q$. At $b\ge2$ (here $b\le3$), on the candidate interval $E(q)<PW<3q$ and $q>3$, the logarithmic derivative of $\Sigma(q)=\sum_{j<b}q^j$ is below $(b-1)/q$. Therefore
$$
 E'(q)<-d_a\Sigma(q)+2(3+d_a/q)<-d_a(\Sigma(q)-1)\le-d_a.
$$
Furthermore $E'(q)/q^{b-1}=\sigma(X)\sum_{j=1}^{b-1}j/q^{b-j}-b d_a$ is strictly decreasing. Once a candidate reaches the gap the polynomial lies on the unique descending branch. Two integer arguments in the gap would therefore have a drop greater than $d$ between them, impossible. The possible integer can be isolated using exact polynomial comparisons on that branch and then checked for primality, freshness, the old gap and the remaining low $Q$-coin test.

The localized $(2,3)$ box is impossible. If $T=2MP^2-d_2Q>0$ then $T$ is a positive multiple of 210, hence at least 210. But $d_2=210(1+t(P+1))<210P^2$. At $b=3$ this gives $E=T(1+Q+Q^2)-d_2>210(Q^2-P^2)>3Q$, contrasting with the localized $E<PW<3Q$. Thus the only needed boxes are $(1,1),(2,1),(2,2),(3,1),(3,2)$. A possible witness in one of these boxes still needs every actual arithmetic and divisor check.

This is an exact reduction for supplied $M,P$ and the stated recovered shape, not the elimination of all such pairs. No unbounded prime or seed search is certified by it. **Attribution:** director derived the wide initial three-row repair, degree table and polynomial inverse. Team Nonexistence independently checked the distinct coins, width, all row-parent inequalities and derivative. The earlier signed Duet and Team Existence work supplied the antecedent center and gap tools.
