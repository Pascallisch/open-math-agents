# Quantitative bounds on the largest full prime powers

Let \(N\) be odd abundant of excess \(E=\sigma(N)-2N>0\), and take any \(k\ge1\) distinct full prime-power blocks \(Q_i=p_i^{a_i}\parallel N\). Write
\[
A=N/\prod_{i=1}^k Q_i,qquad Q=\min_i Q_i,qquad
B_k=k2^{k+2},\qquad u=2^k-1.
\]
Either the cofactor \(A\) is perfect, in which case \(N\) is semiperfect, or
\[
Q\le \max\left(2B_k(B_kA)^u,\ [2E(B_kA)^u]^{1/k}\right).
\]
There is no assumption on the rank of \(A\), its exponents, or on the chosen block heights. This is a size relation among the complete blocks, not an exclusion of any fixed total number of primes.

In particular if \(Q_{(k)}\) is the \(k\)-th largest complete prime power of an odd weird \(N\), then
\[
Q_{(k)}\ll_k \max\left(
N^{u/(1+ku)},\ E^{1/[k(1+u)]}N^{u/[k(1+u)]}
\right).
\]
For \(k=2\), this is \(O(\max(N^{3/7}, E^{1/8}N^{3/8}))\). Hence even at varying excess \(E\le N^{3/7}\) the second largest full block is \(O(N^{3/7})\). At fixed excess, two complete prime powers cannot both be of square-root size along an unbounded sequence. A single large block is a separate case.

## First crossing after saturation

Write \(I(n)=\sigma(n)/n\). If \(A\) is abundant, the identity at the unitary split gives \(E\ge (\sigma(A)-2A)\prod_i Q_i\ge Q^k\), already sufficient. Assume \(A\) strictly deficient. Sort the selected bases so that \(p_1<\cdots<p_k\). Define
\[
J_j=I(A)\prod_{i\le j}\frac{p_i}{p_i-1},\qquad
D_j=A\prod_{i\le j}(p_i-1)
\]
with the empty product interpreted as one. For \(j\ge1\), \(J_j\ne2\): after clearing denominators the equality would put \(p_j\) on the left but not the right. This uses freshness relative to \(A\), oddness, and \(p_i-1<p_j\) for every \(i\le j\). Hence \(|J_j-2|\ge 1/D_j\) for every \(j\), also for \(j=0\) by deficiency.

Full saturation gives \(J_k>I(N)>2\). Let \(j\) be the first index with \(J_j>2\). For \(i\le j\), before that step,
\[
2<I(N)\le J_{i-1}\left(1+\frac1{p_i-1}\right)^k .
\]
Since \(J_{i-1}<2\), the mean-value inequality for \((1+x)^k\) on \(0\le x\le1/2\) gives \(2-J_{i-1}<B_k/(p_i-1)\). Combine this with \(2-J_{i-1}\ge1/D_{i-1}\) to get
\[
p_i-1\le B_k D_{i-1},
\qquad D_i\le B_k D_{i-1}^2,
\qquad p_i-1\le (B_k A)^{2^{i-1}}.
\]
These prime bounds are needed only through the first saturated crossing. No assumption about how quickly the later bases grow is used.

## Cancel a denominator for each finite-height error

For each selected block, \(I(p_i^{a_i})=(p_i/(p_i-1))(1-1/(p_iQ_i))\). The unsaturated factors not yet included in \(J_j\) have index at least one. Therefore
\[
J_j-2\le\frac EN+J_j\sum_{i\le j}\frac1{p_iQ_i}.
\]
This follows from \(1-\prod(1-x_i)\le\sum x_i\). On multiplication by \(D_j\), the rational gap gives
\[
1\le \frac{E\prod_{i\le j}(p_i-1)}{\prod_{i=1}^k Q_i}
+J_j\sum_{i\le j} \frac A{Q_i}\prod_{l\le j,\,l\ne i}(p_l-1).
\]
The inequality keeps the useful cancellation of \((p_i-1)/p_i<1\) in each height error. Put \(K=(B_kA)^{2^j-1}\). The product in the first term is at most \(K\). For each error the missing denominator saves one factor with exponent at least one, so \(A\prod_{l\ne i}(p_l-1)\le K\). Since \(jJ_j\le2k(3/2)^k\le B_k\), we obtain
\[
1\le K\left(E/Q^k+B_k/Q\right).
\]
One of these two terms is at least \(1/2\), giving the result, even with \(u\) replaced by \(2^j-1\) for the actual crossing index. For the \(k\) largest blocks, \(A\le N/Q^k\); substituting this separately into the two alternatives gives the displayed bound on \(Q_{(k)}\).

For example if the first saturated prime already crosses in a chosen pair, \(u=1\), and for fixed excess that pair has \(\min Q_i=O_E(N^{1/3})\). The general pair bound is weaker because a second rational near-threshold denominator may intervene. The [replay](check-first-saturation.py) checks the exact inequalities over actual abundant inputs in a small finite window. The theorem itself is not an extrapolation from that window.

The restriction leaves open the case where abundance is spread over many smaller blocks. Nor does it force any particular divisor-sum representation. It is independent of the previous small-excess additive fringe or fixed output-part hypotheses.

Director's quantitative argument and exact controls. The [Team Nonexistence audit](first-saturation-large-block-audit.md) independently verifies the first-crossing denominator, cancellation and second-largest-block consequence. No general novelty or priority claim is made for the first-saturation method itself.
