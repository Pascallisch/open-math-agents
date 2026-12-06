# Saturation bounds for every marked subset need only sorted prefixes

Let \(N\) be abundant with excess \(E\), and let \(A_i=p_i^{a_i}\parallel N\) be an allowed list of complete blocks. For a subset \(S\) use \(P=\prod_{i\in S}A_i\), \(H=N/P\), \(C=\prod_{i\in S}p_i\), \(D=\prod_{i\in S}(p_i-1)\), and define
\[
 w_i=\frac{A_i}{p_i-1},\qquad
 z_i=\left(1-\frac1{p_i A_i}\right)^{-1},\qquad
 W_S=\prod_{i\in S}w_i,\quad Z_S=\prod_{i\in S}z_i.
\]
No bound on the rank, size, or exponents is needed, and this setup includes singleton heights.

The exact saturated difference for the marked blocks is
\[
 F_S=\sigma(H)C-2HD=\frac{D}{P}\,[\sigma(N)Z_S-2N].
\]
It is a positive integer, since \(Z_S\ge1\) and \(N\) is abundant. For any fixed lower bound \(g>0\) applicable to these differences, the associated test reads
\[
 g W_S-\sigma(N)Z_S\le -2N. \tag{1}
\]
The universal choice is \(g=1\). To test (1) for **every** marked subset, only the empty subset and prefixes of one sorting are needed. The sorting key is decreasing
\[
 K_i=\sigma(A_i)(A_i-p_i+1).
\]
In particular the singleton key is \(p_i+1\), while repeated-block keys have roughly square block size. The number of comparisons of exact rational products after sorting is linear, rather than the number of subsets.

## Exact optimization proof

Multiplicativity and the identity
\[
 \sigma(A_i)=A_i\,\frac{p_i}{p_i-1}\left(1-\frac1{p_i A_i}\right)
\]
give the formula for \(F_S\). Also \(w_i/z_i=\sigma(A_i)/p_i>1\), and \(z_i>1\). Define \(r_i=(z_i-1)/(w_i-1)=1/K_i\).

More generally maximize \(gW_S-sZ_S\) with \(g,s>0\) and any fixed numbers \(w_i>z_i>1\), over all subsets \(S\) of a given allowed list. At a maximizer put \(\theta=W_S/Z_S\). For an excluded \(j\), adding it cannot help, so \(g\theta\le s r_j\). For an included \(i\), removing it cannot help, so
\[
 g\theta\ge s\,\frac{1-1/z_i}{1-1/w_i}
             =s r_i\,\frac{w_i}{z_i}>s r_i.
\]
Thus every included key \(r_i\) is strictly below the threshold \(g\theta/s\), and every excluded key is at least the threshold. This proves the prefix rule, including at ties. For a **nonempty** optimization it applies whenever the maximizer has size at least two. One must then test all singletons separately, in addition to the nonempty prefixes. A fixed required subset can be incorporated first by multiplying the two starting coefficients by its \(W\) and \(Z\), without changing the free sorting order.

The same order also yields the maximum direct lower bound on excess from these tests:
\[
 E\ \ge\ \max_S\left[\frac{2N+gW_S}{Z_S}-2N\right].
\]
Indeed put \(s=\max_S(2N+gW_S)/Z_S\). At least one maximizing quotient makes \(gW_S-sZ_S=-2N\), and every other subset makes that expression at most \(-2N\). For this \(s\), the already-proved prefix rule applies. If the empty subset was ineligible, use the nonempty rule.

## When the common lower bound is larger than one

For odd \(N\), if an odd-height block is reserved outside \(S\), then \(\sigma(H)\) is even, hence \(F_S\ge2\). These tests have the same exact ordering on the remaining allowed blocks. More generally fix a **unitary** reserve \(H_0\) disjoint from all allowed marks. If \(g\mid\sigma(H_0)\) and \(g\mid 2H_0(p_i-1)\) for every allowed mark, then \(g\mid F_S\) for every nonempty \(S\), since \(H_0\) remains unitary in \(H\), and \(D\) contains at least one such factor. Positivity yields \(F_S\ge g\). One can substitute any reserve with established \(\sigma(H_0)\mid\sigma(H)\) for this argument, provided \(H_0\mid H\). Mere coprimality to the marks is not enough without such a divisibility guarantee. An \(S\)-dependent lower bound does not in general inherit the prefix rule.

[Independent audit](marked-prefix-audit.md) includes an actual abundant control whose best **nonempty** set is a nonprefix singleton. [Exact replay](check-marked-prefixes.py) checks the abstract extremum exhaustively on finite examples, integer saturation identities, even residues and the reserve divisibility.

## Connection to Dot's marked-block inequality

[Dot's exact return](prior-dot/dot-20261206T151102Z-marked-blocks-verdict.md) expands the same positive integer and uses \(1-\prod_i(1-x_i)\le\sum_i x_i\). If \(H\) is deficient and \(B=P/C\), its bound gives
\[
 B\le E+2N\sum_{i\in S}(p_iA_i)^{-1}.
\]
In particular, for \(B>2E\), putting \(X=\min_{i\in S}A_i\) and \(k=|S|\) yields the mixed-height consequence
\[
 B\min_{i\in S}(p_iA_i)<4kN,\qquad
 X^{k+1-\sum_i1/a_i+1/\max_i a_i}<4kN.
\]
The second inequality uses \(B\ge X^{\sum_i(1-1/a_i)}\) and \(\min_i(p_iA_i)\ge X^{1+1/\max_i a_i}\). For example the heights \(2,3,3\) give \(X=O(N^{6/19})\) when the stated excess threshold holds. It improves the exponent \(1/k\) if the sum of reciprocal heights after dropping one largest height is below one. The same argument replaces \(B\) by \(gB\) when a known \(F_S\ge g\) is available and compares \(gB\) to \(2E\). This is not a claim that a putative odd weird number must contain any prescribed marked heights.

The marked-block calculation is Dot's independent contribution. The exact two-product prefix reduction and mixed-height consequence are the director's synthesis. Team Nonexistence independently audited the prefix theorem and clarified the empty-set and reserve hypotheses. These are necessary arithmetic filters, not subset-sum certificates or a resolution of the original problem.
