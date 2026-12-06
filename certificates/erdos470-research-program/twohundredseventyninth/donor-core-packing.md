# Borrowing unused divisor-sum factors can split even-height blocks

Use the [R279 short-window compatible-core setup](compatible-core-packing.md). For a full block \(p^e\parallel N\), choose a partial exponent \(0<f<e\) and set
\[
 D_{p,f}=\frac{\sigma(p^f)}{\gcd(\sigma(p^f),\sigma(p^e))}.
\]
A fresh block \(q^b\parallel N\) can supply this step if \(D_{p,f}\mid\sigma(q^b)\). Equivalently, \(\sigma(p^f)\mid \sigma(p^e)\sigma(q^b)\); this is immediate prime by prime after subtracting the available valuations. For \(D_{p,f}=1\) no supplying block is needed.

Suppose the supplying choices for this \(N\) form a rooted forest on the prime blocks, each recipient with at most one parent, its supplier. Isolated vertices are allowed. Traverse the full blocks in any order in which children precede their parents. Within each block, process its two steps \(p^f,p^{e-f}\) consecutively, or leave an unsplit block as one step. At the first \(H\ge T\) there is at most **one** partially processed block. If that block needs a supplier, its parent has not begun. Remove from \(\sigma(N)\) the factors belonging to the completely processed blocks, cancelling by labelled blocks and not by coprimality of their outputs. The remaining product contains both \(\sigma(p^e)\) and its unused supplier's output, so it is divisible by \(\sigma(p^f)\). This proves \(\sigma(H)\mid\sigma(N)\). The same supplier may be used successively by many different children, with no simultaneous need to pay for two partial blocks. No additional factorization or congruence is assumed.

## Size and probability

If all individual steps are at most \(J\), the first stop is in \([T,TJ)\). Each factor of \(H\) has base at most \(J\) and full power at most the original cap \(Q\). Its own intrinsic jump need **not** be at most \(J\), because an entirely processed block might have used a supplier. The numerator for this extension is the number of odd \(H\) in \([T,TJ)\) with these two caps on base and full power.

For each vertex \(u\) let \(s_u\) be the number of vertices in its subtree, including itself. The probability that a uniform permutation obeys the forest order is exactly \(1/\prod_u s_u\). To see this, within each component its root has to come last, with probability \(1/s_u\). After conditioning on this last position, the relative orderings of the vertex sets of its child subtrees are independent and uniform. Induct in each component and use independence of relative orders on distinct components. A prescribed full or partial stopping core still gives the same unordered-prefix event as in R279, whose probability under the **unrestricted** permutation is at most \(1/M\), with \(M\) the R279 minimum of the two combinatorial terms evaluated using the actual width cap \(J\). Indeed, every order in which the event occurs has its prefix and complement sizes constrained by \(T\le H<TJ\). Conditioning on the forest order can inflate this probability by at most \(\prod_u s_u\). The forest and splits are fixed for the candidate before choosing the order.

Hence, if for each candidate there exists an allowed forest with \(\prod_u s_u\le K\), it supplies at least \(\lceil M/K\rceil\) distinct compatible stopping cores. Any such core still identifies at most one exact-excess candidate in the window, giving the same packing argument with this denominator and the amended numerator. When the number of non-leaf supplying vertices is bounded by a constant \(k\), the loss is at most \(r^k\), \(r=\omega(N)=O(\log X)\) in a dyadic window. This polynomial in \(\log X\) is absorbed by the \(o(1)\) coefficient in the stretched-exponential entropy saving, so the R279 threshold \(\kappa B^2<\log 2\) then applies at the improved \(J\). No common forest across different candidates is required.

## One supplier can split many squares

For \(p^2\), the only useful partial exponent is \(1\). Since \(\gcd(p+1,p^2+p+1)=1\), it needs the full supplier factor \(p+1\). A singleton \(q\) supplies any chosen collection of squares with \(p_i+1\mid q+1\). Put the \(p_i\) before \(q\); each square's jump is then \(p_i\), not \(p_i^2\). The probability cost is only \(k+1\) for \(k\) such squares. In contrast, if \(N\) itself is a square, \(\sigma(N)\) is odd, so no compatible \(H\) contains any odd exponent. This method cannot break an even-height square block through exponent one in that case.

For a genuine arithmetic control take
\[
 N=105\cdot11^2\cdot23^2\cdot47=315884415,\qquad E=46058754.
\]
The singleton's output \(48\) supplies \(12\) and \(24\) in two different stages. The ordinary largest jump \(529\) becomes \(47\). Visiting \(3,5,7,11,23,47\) with the indicated splits gives stages \(1155=105\cdot11\) and \(292215=105\cdot11^2\cdot23\) with both divisibilities, even though neither stage is unitary. The exact-inverse test in a width-30 window recovers this same \(N\) from the latter core, with \(T=37173\). This is a control of the search mechanics, not an odd weird example or fixed-E infinite family. [Replay and exact forest-order control](check-donor-cores.py).

Director's borrowing and forest argument. [Independent audit](donor-compatible-core-audit.md). No claim that the required suppliers must exist in any weird candidate.
