# A rank-independent startup and fold without a consecutive-gap bound

Let \(H>1\) be odd and deficient. Write \(s=\sigma(H)-H\), \(D=H-s\), and assume that the proper-divisor subset sums of \(H\) contain the nonempty interval \([g,s-g]\), \(g\ge1\). Put \(B=s-2g\), and let \(\Delta\le g\) be the maximum gap in those proper-divisor sums, or use any bound \(1\le\Delta\le g\) on that gap. Let \(V\) be a fresh product of odd prime powers with distinct bases \(p<q_1<\cdots<q_n<2p\), \(n\ge1\) and \(p\) prime. No rank or exponent is fixed. For \(1\le k\le n\), let \(L_k\) and \(U_k\) be the sums of the smallest and largest \(k\) of the \(q_i\). Suppose

\[
\begin{split}
k(n-k)+B+1&\ge p,\\
(p+1)B-(U_k-L_k)+1&\ge 2p(\Delta+1),\\
(s-1)\sum_{\ell\mid V,\ \ell\ {\rm prime}}\frac1\ell&\ge2\Delta,\qquad s\ge H/p.
\end{split}
\tag{1}
\]

If \(N=HV\) is abundant and its actual excess satisfies
\[
E=\sigma(N)-2N\ \ge\ (p+1)g+U_k,
\tag{2}
\]
then \(N\) is semiperfect. In contrast to the [earlier consecutive-gap startup](../hundredfortyfourth/cardinality-full-fold.md), there is no assumption that the gaps between consecutive selected primes fit the old center. The interval condition (2) and the shell hypothesis remain necessary for this proof, not for semiperfection itself.

## Startup by restricted residues

Modulo \(p\) the \(n\) bare primes \(q_i\) give distinct residues. The [Dias da Silva–Hamidoune restricted sumset theorem](https://doi.org/10.1112/blms/26.2.140) gives at least \(\min(p,k(n-k)+1)\) residues using \(k\) distinct coins. Adding the residues of \([0,B]\) covers all residues by Cauchy–Davenport and (1). The case \(B\ge p-1\) also follows immediately from the latter interval alone. Let \(t\) be any integer in \([U_k,L_k+(p+1)B]\). Choose a sum \(Q\) of \(k\) distinct \(q_i\)'s so that \(t-Q\) has residue \(z\bmod p\) with \(z\in[0,B]\). We have \(0\le t-Q\le(p+1)B\). If \(B<p\), the residue \(z\) is the least nonnegative one and hence \(t-Q=z+px\) with \(0\le x\le B\). If \(B\ge p\), every integer in \([0,(p+1)B]\) has that form by overlapping the translates \(px+[0,B]\). After undoing normalization on the unscaled and \(p\)-scaled proper-\(H\) rows, this proves the seed

\[
I=[(p+1)g+U_k,\ (p+1)g+L_k+(p+1)B].
\]

Its fixed reserved coin set consists of all proper-\(H\) coins in those two rows and all bare \(q_i\), whether or not a particular representation uses them. Their total is \(T_0=(p+1)s+\sum_i q_i\). At all later stages, never reuse those coins.

## Folding by proper rows before adding full-core coins

The old center and endpoints \(0,s\) give the bound \(g\) on the maximum gap. Deleting the unit coin increases the maximum gap by at most one. In detail, for sorted positive coins \(c_j\) the maximum gap of all subset sums is the maximum of \(c_j-\sum_{i<j}c_i\): a positive gap of this size is not filled by any later coin, and inductively each new translate has no larger gap other than the possible gap between the ends of the two whole ranges. Deleting the smallest coin 1 raises the bound for each remaining coin by one.

Adding a disjoint row whose scaled subset sums have maximum gap \(d\) to an integer interval of \(d\) or more points preserves an interval and increases its width by the row mass. By (1), we may first fold all the \(q_i\)-scaled proper-\(H\) rows with their bare unit coin removed. This gives width at least \((s-1)\sum_i q_i\), which is at least \((s-1)M_1/2\) for the full degree-one divisor-scale mass \(M_1=p+\sum_i q_i\).

For degree \(j\ge2\), write \(u_j\) for the least degree-\(j\) divisor of \(V\), with prime occurrences counted with multiplicity, and \(M_j\) for the sum of the distinct degree-\(j\) divisors. The [exact cross-degree inequality](../hundredfortyfifth/cross-degree-reciprocal.md) gives
\[
M_{j-1}\ge u_j\tau,\qquad \tau=\sum_{\ell\mid V,\ \ell\ {\rm prime}}1/\ell.
\]
The degree-one width and (1) therefore let the smallest degree-two proper row fit, even at gap \(\Delta u_2\). At later degrees the preceding proper row mass is \(sM_{j-1}\), which is stronger. Within each degree the consecutive scale ratios are at most two: the exponent-vector graph is connected by moving a single occurrence between two distinct bases, and each move changes scale by a factor less than two. Once the row at \(w\) fits, adding its mass \(sw\) gives enough width for the next row, because the entering width was at least \(\Delta w\) and \(s\ge\Delta\). This includes the top proper row, of mass \(sV\).

We have left every full-core coin \(Hw\), \(w\mid V\), unused. Add those with \(w<V\) now: their maximum is \(HV/p\le sV\), and \(HV=N\) is omitted. All added rows and coins are disjoint by coprimality. If \(I=[l,u]\), the final interval covers
\[
[l,\ \sigma(N)-N-(T_0-u)] .
\]
Indeed all the proper coins outside the reserved set have now been added in full. Also \(T_0\le N\): writing \(Q=\prod_i q_i\), one has \(\sum_i q_i\le Q\), \(V\ge pQ\), and \(pQH\ge(p+1)H+Q\) since \(p,Q,H\ge3\). Consequently \(E\) never falls beyond the right endpoint; (2) places it inside the final interval. Its complementary subset of proper divisors sums to \(N\).

## Allowing arbitrary global prime spread

It suffices that consecutive fresh bases have ratio at most two, even if their global ratio is unbounded. Select any subset of the \(q_i\) whose residues modulo \(p\) are distinct. Use only this subset in the restricted-sum startup, interpreting \(n,L_k,U_k\) there within the subset. Reserve only its bare coins. Replace the startup width condition by width at least \((\Delta+1)q_1\), with \(q_1\) the smallest of **all** primes after \(p\), and assume \(s-1\ge\Delta+1\). The reciprocal condition in (1) stays over **all** prime bases.

At degree one, fold in increasing order, using nonunit proper-\(H\) rows for the selected primes and full proper-\(H\) rows for the unselected primes. Each has gap at most \((\Delta+1)q_i\) and contributes at least \((s-1)q_i\), so after the first row the width doubles the scale needed for the next. The degree-one mass bound still uses all prime bases. In each higher degree, legal transfers between adjacent bases already connect the exponent-capacity graph, by repeatedly moving units left until the vector is left-filled. Thus the ratio bound within a degree still holds. The final loss bound is no larger than before, since fewer bare coins were reserved. All other parts of the proof apply without a bound on \(q_{\max}/p\). This separates a local residue-rich startup from a potentially much wider remaining completion.

## Conditions that force the necessary row budget from abundance

For a simple explicit corollary, suppose
\[
s\ge H/2,\quad B\ge\max\{10,4(\Delta+1)+2\},\quad p\ge B^2,\quad DB\ge8H,\quad
(s-1)(1-1/p)D\ge4H\Delta.
\]
An abundant completion guarantees (1) with \(k=\lfloor B/2\rfloor\). Indeed the saturation bounds give
\[
\frac{n+1}{p-1}>\log\frac{2H}{\sigma(H)}\ge\frac{D}{2H},
\qquad
\tau>(1-1/p)\frac{D}{2H}.
\]
Thus \(n+1>4(p-1)/B\), implying \(n\ge3p/B\) here. Since \(k\le B/2\le p/(2B)\) and \(k\ge(B-1)/2\), the restricted-sum count satisfies \(k(n-k)\ge(5/4)(1-1/B)p\ge p\). The shell also gives \(U_k-L_k\le kp\), so the seed width is at least \(p(B-k)+B+1\ge2p(\Delta+1)\). The displayed reciprocal and size assumptions give the other inequalities in (1). It therefore suffices in this corollary that the actual excess exceed or equal \((p+1)g+2pk\), an explicit upper bound for the left endpoint in (2). This does not settle smaller actual positive excesses.

## A check with a gap larger than the old width

With \(H=315\), \(s=309\), \(g=3\), take \(p=1009\) and \(q_i\) the 30 smallest and 30 largest primes in \((1009,2018)\). The skipped gap \(1217\) to \(1787\) is 570, exceeding the old width 304, so the older consecutive-gap startup does not directly apply to that whole set. The new argument uses \(k=17\) and certifies the interval \([36363,327089]\) before folding. The actual singleton product is abundant with excess above its left endpoint. The same local seed works after appending a prime chain through 120011, over a hundred times the anchor, with adjacent ratios still at most two. The [independent arithmetic controls](check-shell.py) quantify the gaps, check exact reciprocal margins and verify the startup by a literal fixed-cardinality subset program. No full divisor enumeration of either enormous product is needed or claimed.

The director derived the restricted-residue startup, the proper-row-first fold and the abundance-forced budget. Team Nonexistence independently checked the residue-to-interval argument, the reserved-coin fold, the upper loss and the abundance thresholds. This uses the established additive theorem and cross-degree bound at their exact scopes. The new theorem is rank-independent within its shell, not a proof that arbitrary first crossings have such a shell or avoid the low excess fringe.

The [sparse first-crossing construction](fixed-core-seed-obstruction.md) shows why the particular count guarantee cannot be forced at every fixed core. It leaves target-aware residues, weighted lanes and changing the core open.
