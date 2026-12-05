# Joining separated dense-shell certificates with mixed divisor rows

Let \(N\) be odd and strictly primitive abundant, so every proper divisor is deficient. The excess is \(E=\sigma(N)-2N>0\). Suppose an earlier unitary factor \(X=M_1B_1\) has a set \(C\) of proper-\(M_1\) divisors times divisors of \(B_1\), with total \(W=\sigma(B_1)s(M_1)\). Denote the subset sums of \(C\) by \(P(C)\), including zero. Assume
\[
    [g,W-g]\subset P(C),\qquad g\ge1.
\]
In particular, \(1\) is a coin and the maximum spacing of consecutive subset sums is at most \(g\). The earlier dense-shell theorem supplies such a certificate with \(g=5Y^3\) at scale \(Y\).

Consider a disjoint second shell \(M_2\) on the complete prime powers of \(m\) bases \(q_1,\ldots,q_m\) in \([Z,2Z)\), each fresh to \(X\). Suppose
\[
     \min_i q_i\le W-2g+1,\qquad m\ge4(g+1),\qquad Z\ge10.
\]
Then \(N\) has a certificate for every \(E\) in \([g,5Z^3]\) using mixed divisors. If the second shell also satisfies the earlier density hypothesis, the mixed certificate joins the second shell's interval regarded as a subset of the proper-divisor sums of \(N\). Neither the rank nor any prime exponent is capped.

## Bridge proof

Let \(C'=C\setminus\{1\}\). It has total \(W-1\), and its subset sums have maximum spacing at most \(g+1\). Indeed \(P(C)=P(C')\cup(1+P(C'))\). For two consecutive terms \(u<v\) of \(P(C')\) with \(v>u+1\), the terms \(u+1,v\) are consecutive in \(P(C)\), so \(v-u-1\le g\). The distance bound is automatic if \(v=u+1\).

At each step, an integer interval of width plus one \(L\) can absorb any new collection whose subset sums have maximum spacing at most \(L\). Translating the old interval by each successive subset sum fills a larger interval, keeping the old lower endpoint and adding the total weight of the new coins to its upper endpoint.

1. Append the raw singleton primes \(q_i\), starting with their minimum. The old width plus one is \(W-2g+1\), large enough for the first prime. This adds at least \(Z\) to a width plus one already at least \(Z\), so all other \(q_i<2Z\) can also be appended. The resulting width plus one is at least \(mZ\).
2. Append each row \(q_i C'\). Its subset sums have spacing at most \(2Z(g+1)\le mZ\). All rows fit, and together they increase the width by \((W-1)\sum_i q_i\ge(W-1)mZ\).
3. Append each pair row \(q_iq_j C'\) for \(i<j\). Since \(W-1\ge Z\), the width before any pair row is at least \(mZ^2\ge4Z^2(g+1)\), an upper bound on its spacing. All pair rows fit. The added width afterwards is at least \((W-1)\binom m2 Z^2>5Z^3\).

The coins in \(C\), the raw singletons, the singleton rows and the pair rows are distinct. Their fresh prime supports distinguish rows, and removing \(1\) prevents the raw singletons from reappearing. Each coin omits the full \(M_1\) component and is therefore proper. This gives the claimed coverage.

If \(q_*\) was the first failed fold, \(q_*g>W-2g+1\) and \(W\ge4g\) imply \(q_*>W/(2g)\). For a first dense shell with \(W\ge Y^{99}/2\), if all the second-shell bases are at least \(q_*\), then \(Z>Y^{96}/40\). In this situation the second-shell density bound \(m\ge100Z^{3/4}\) implies \(m\ge4(g+1)\). The proximity requirement on its least base remains essential to the current proof.

## When this excludes weirdness

Let \(B_2\) contain all blocks of \(N\) below \(Z\), assume \(N=B_2M_2\), and assume \(M_2\) meets the density hypothesis. Its folded interval \([5Z^3,\sigma(B_2)s(M_2)-5Z^3]\) is valid by the earlier shell theorem, since \(s(M_2)\) is much larger than \((Z+2)5Z^3\) and all bases of \(B_2\) are below \(Z\). As \(B_2\) is proper deficient,
\[
   E=\sigma(B_2)s(M_2)-M_2(2B_2-\sigma(B_2))
       \le \sigma(B_2)s(M_2)-5Z^3 .
\]
Thus every \(E\ge g\) gives semiperfection. The excess is divisible by \(h=\gcd(2X,\sigma(X))\) since \(X\) is unitary. If \(h\ge g\), it follows that every such abundant \(N\) is semiperfect. More generally, the same conclusion follows whenever all positive multiples of \(h\) below \(g\) are covered by the first coin set.

Team Nonexistence showed that the original centered intervals are separated after the first failure and identified the need for mixed divisors. The director built the mixed-row bridge. Team Nonexistence independently checked the row-spacing proof, disjointness, endpoint and absorption. The surviving issue is the existence of a sufficiently close second shell, or a different bridge when it begins beyond the first width. [Separation proof](second-dense-shell-gap.md) · [Earlier dense-shell theorem](../window-escape-tail/dense-dyadic-divisors.md)

The direct [small control](check-mixed.py) starts from the proper divisors of 315, with \(g=3\) and \(W=309\). Its first shell prime 103 fails the old spacing test. Exact bitsets certify every target from 3 through 5,463,635 after the mixed rows. This illustrates the row mechanism without asserting that the small control meets the large-shell density condition.
