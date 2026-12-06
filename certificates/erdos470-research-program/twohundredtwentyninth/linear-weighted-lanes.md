# Residue-weighted circular bridge and linear row update

Dot's [actual return](incoming/dot/original-result.md) audits the earlier circular bridge and gives a stronger sufficient test for a fixed set of rows. The proof below checks Dot's invariant, then gives a linear-time exact recurrence for a whole residue row.

Normalize the available center of the core to \([0,B]\). Reserve one selected row with multiplier \(u\), and for each residue \(s\bmod u\) let \(A_s\) be the minimum of \(z+\sum_i w_i y_i\) in that residue with all coefficients in \([0,B]\). These sums exclude the reserved \(u\)-row. Require that all residues are attainable and let \(T=(1+\sum_i w_i)B\). Reflection in the coefficient box gives the maximum \(D_s=T-A_{(T-s)\bmod u}\). Restoring the reserved row gives both progressions \(A_s+u[0,B]\) and \(D_s+u[0,B]\) in residue \(s\). If

\[
D_s-A_s\le u(B+1)\qquad\text{for each }s,
\]

their union fills that residue from \(A_s\) to \(D_s+uB\), inclusive. There cannot be points of the normalized attainable set farther out in that residue, because these are the true extremes. Thus the interval

\[
[J,T+uB-J],\qquad J=\max_s A_s-u+1
\]

is covered whenever nonempty. To verify the endpoints, the largest integer immediately below a filled residue is \(\max_s(A_s-u)=J-1\); the smallest immediately above one is \(\min_s(D_s+u(B+1))=T+uB-J+1\). In this case the nonempty interval is even maximal about the center, within the total normalized range. If a lane fails the sufficient spacing test, its interior may still be filled by other attainable coefficients. Neither test failure nor successful coverage elsewhere implies that a different target is unattainable.

## Computing a minimum row in \(O(u)\) updates

For a positive multiplier \(w\), let \(a_s\) be the old minimum (infinity is allowed) and \(b_s\) the updated one after adding \(wy\), \(0\le y\le B\). The permutation \(s\mapsto s+w\bmod u\) has cycles of length \(\ell=u/\gcd(u,w)\). Any \(y\ge\ell\) is dominated by \(y-\ell\), since the residue is unchanged and the cost decreases. Thus set \(K=\min(B,\ell-1)\). On a cycle indexed by \(s_j=s_0+jw\bmod u\), the exact recurrence is

\[
b_{s_j}=wj+\min_{i\in[j-K,j]}\big(a_{s_{i\bmod\ell}}-wi\big).
\]

Unroll \(i=-K,\ldots,\ell-1\). Maintaining the minimum of the last \(K+1\) entries with a monotone deque computes the update in \(O(\ell+K)\) additions and comparisons. Summing over cycles gives \(O(u)\) time and \(O(u)\) scratch space per row, independent of \(B\). This also works for composite \(u\) and nonunit \(w\). Preserve minimizing indices if a concrete coefficient witness is needed; a maximum witness is then obtained by reflection. Team Nonexistence independently checked the cycle reduction and the deque recurrence.

## Independent controls

Dot's actual odd first-crossing example is \(N=206745=15\cdot7\cdot11\cdot179\), \(E=1230\). It has no two-divisor representation at its excess. Take \(H=15\) with center \([3,5]\), \(u=7\), \(w_1=11\), and disjoint auxiliary coin \(F=1155\). The normalized residue minima are \(0,1,2,24,11,12,13\), and the interval is \([18,20]\). The target \(E-F-3(1+7+11)=18\) lies there and gives the exact representation \(1230=1155+7\cdot4+11\cdot4+3\). Neither orientation of the earlier common-budget criterion covers this fixed seed, though it could succeed with a different seed and the earlier exact target recursion also applies.

The director's [independent replay](check-weighted-lanes.py) separately checks Dot's 284 interval predictions by coefficient enumeration, the primitive-abundant control and both old orientations, and the second control with composite anchor 27. It also compares the new linear update against direct minimization on 2,000 deterministic multirow controls, including repeated residue cycles and budgets larger than a cycle. Dot devised the residue-weighted interval and both original controls. The director checked its exact scope and derived the deque algorithm. This tool makes the test much cheaper, but does not force a usable collection of rows in the original first-abundance problem.
