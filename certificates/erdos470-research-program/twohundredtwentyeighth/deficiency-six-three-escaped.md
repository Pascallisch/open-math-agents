# Three escaped prime powers at deficiency six

Let \(H\) be odd with \(2H-\sigma(H)=6\). Suppose that for some \(1\le g\le6\) the proper-divisor subset sums of \(H\) contain the **nonempty** center \([g,H-6-g]\). Let \(p_1<p_2<p_3\) be distinct fresh odd primes, each exceeding the center length \(H-2g-5\). Then for **every** choice of exponents \(e_1,e_2,e_3\ge1\), the odd integer

\[
N=H\prod_{i=1}^3p_i^{e_i}
\]

is deficient, perfect or semiperfect. In particular it is not weird. There is no bound on the height or rank of the core or on the primes and the exponents. This theorem is about exactly three exterior bases and the stated core/center hypotheses. It does not cover arbitrary odd first crossings.

## Reduction to bounded offset shapes, not to a size search

Write \(p_i=H-a_i\), \(T=\sum_i a_i\), \(U=\sum_{i<j}a_i a_j\), \(V=\prod_i a_i\). All offsets are even. Since \(p_i>H-2g-5\), each \(a_i\le 2g+4\le16\). The singleton excess \(E_0\) and the numerator \(J\) of the fully saturated abundance test are

\[
\begin{aligned}
E_0&=(2H-6)\prod_i (p_i+1)-2H\prod_i p_i\\
   &=(2T-12)H^2+(10T-16-4U)H+6(V-U+T-1),\\
J&=(2H-6)\prod_i p_i-2H\prod_i(p_i-1)\\
 &= (2T-6)H^2+(2T+2-4U)H+6V.
\end{aligned}
\]

Abundance at any exponents requires \(J>0\), since the index of \(p_i^{e_i}\) is strictly below \(p_i/(p_i-1)\). For \(T\le2\), increase even offsets to a sum of 2 while keeping each at most 16. At that boundary each offset is at least \(-30\), and repetitions of offsets are allowed in this comparison. The three rational saturation factors increase as offsets increase, so it suffices to disprove \(J>0\) on that finite boundary. For \(H\ge H_0=6578560\), the verifier checks \(J<0\) for all 56 normalized shapes on it. Thus an abundant candidate has \(T\ge4\), and all its offsets lie in \([-28,16]\).

For \(T=4\), at most one repeated base is insufficient. With a saturated prime \(p_i\) and the other two singleton primes \(p_j,p_k\), the relevant numerator is
\[
J_i=(2H-6)p_i(p_j+1)(p_k+1)-2H(p_i-1)p_jp_k .
\]
Its leading term after cancellation is \(-2H^2\). The verifier checks \(J_i<0\) for all 120 marked shapes and every \(H\ge H_0\). These sign verifications use exact finite differences. Writing a polynomial in the basis \(\binom Hj\), the ratio \(\binom Hj/\binom Hd\) decreases on \(H\ge H_0>d>j\). Thus a negative highest coefficient plus the positive lower contributions at \(H_0\) suffices to certify its sign for all larger \(H\); negative lower contributions can simply be dropped.

There are only two remaining tests at each offset shape:

- For \(T\ge6\), show that \(Hp_1p_2p_3\) is abundant and semiperfect.
- For \(T=4\), do that for each of the three products with two bases squared and the third singleton. Every abundant product at this shape is divisible by one of these.

Once an abundant divisor has an explicit semiperfect representation, that representation scales to every multiple. This is why there is no exponent cutoff.

## Integer polynomial certificates valid above \(H_0\)

The [certificate file](polynomial-certificates.json) supplies 394 identities, one for every specified offset and mask pair. Each identity writes the actual excess as a sum of row terms of the forms

\[
x_{\boldsymbol b}\prod_i p_i^{b_i}
\quad\hbox{and}\quad H\prod_i p_i^{b_i},
\qquad 0\le b_i\le e_i .
\]

The first type uses a proper-\(H\) subset sum \(x_{\boldsymbol b}\) in that row; \(x_{\boldsymbol b}\) is either 1 or in \([6,6578546]\). The second type uses the one divisor \(H\prod p_i^{b_i}\), only at a proper exterior multiplier. The first type can use the full exterior multiplier because every coin used within \(H\) is proper. Distinct exterior rows are disjoint by coprimality, and the optional \(H\) coin is distinct from the proper-\(H\) coins even within the same row. Each certificate is nonempty, hence its excess is positive.

The upper coefficient \(6578546\) lies below \(H-6-g\) for \(H\ge H_0\), and \(6\ge g\). Thus every term is a genuine proper-divisor subset contribution, and the complementary subset sums to the integer itself. The [generator](make-certificates.py) obtains the identities by subtracting leading row polynomials. The separate [verifier](check-certificates.py) does not import it. It regenerates the exact domain, checks row exponents, coefficient ranges and disjointness, and proves each polynomial identity by agreement at \(\sum e_i+2\) distinct positive integer values of \(H\). Both sides have degree at most \(\sum e_i+1\). Those evaluations certify a polynomial identity, not a sample of possible core sizes.

One boundary also has a simple analytic certificate without the table. At \(T=6\), put \(\alpha=a_{\max}-2\), and let \(\beta,\gamma\) be the other two offsets minus two. Then \(\alpha+\beta+\gamma=0\). With \(m=44-4U\), write \(E_0=m p_{\min}+R\), where
\[
R=(4\alpha+2)(\alpha^2-1)+(2\alpha-2)\beta\gamma .
\]
Distinct even offsets give \(m\ge12\) and \(\alpha\ge2\). Since \(\beta\gamma\ge-2\alpha^2\), one has \(R\ge6\alpha^2-4\alpha-2>0\). Freshness in fact rules out zero offsets and improves these bounds to \(m\ge60,\ R\ge78\). This analytic certificate works whenever these two entries fit the center; the saved identities handle the other shapes.

## Smaller cores

The [small-core replay](check-small-cores.cpp) compares direct divisor accumulation against multiplicative factorization for every odd \(H<H_0\). Both methods give exactly \(7,15,315,1155\) at deficiency six.

- \(H=7\) has proper-divisor total 1, so the assumed nonempty center cannot occur.
- For \(H=15\), the earlier [six-exterior theorem](../exterior-rank-six/rank-six.md) forces at least three prime divisors above 31 in any odd weird number with at most six prime divisors. Here there are only five, including 3 and 5, so a candidate would need all three fresh bases at least 37. The saturated index would be at most \((8/5)(37/36)^3<2\).
- At 315 and 1155, use \(p_1\ge H-16\). Since saturation decreases with prime size, break the first-prime loop as soon as \((H-3)p_1^3\le H(p_1-1)^3\). Break the second-prime loop at \((H-3)p_1p_2^2\le H(p_1-1)(p_2-1)^2\). In the remaining prefixes put \(S=(H-3)p_1p_2\) and \(T_0=H(p_1-1)(p_2-1)\). Each has \(T_0>S\), verified in the loop, so \(p_3\le\lfloor(T_0-1)/(T_0-S)\rfloor\). The exact replay finds no triples at 1155 and just the following at 315.

At \(H=315\), the triples \((307,311,313),(307,311,317),(307,313,317)\) have explicit singleton certificates. For the remaining triple \((311,313,317)\) the three one-repeat saturation bounds are negative, and all three double-square masks have explicit certificates. The same verifier checks all six representations against the actual proper divisors of 315 and directly against each exact excess. This closes the finite small-core tail, without searching high exponents.

The director derived the theorem, generated the polynomial identities, and reproduced the small-core and saturation checks. The first-abundance specialist independently checked the critical coefficient and sign algebra, gave the stronger analytic \(T=6\) observation, and [replayed all certificates and small conditions](three-tail-deficiency-six-audit.md) with separate code. This is a complete exclusion only for the stated deficiency-six and center sector.
