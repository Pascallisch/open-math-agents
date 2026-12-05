# Finite-palette gap and a support-specific exterior bound

For any finite odd-prime palette S, there is an effectively calculable ε(S)>0 such that every deficient integer B supported on S has I(B)≤2−ε(S). This is a Dickson-style finite-palette result, not a new fixed-rank theorem. To see the strict limiting separation, choose a subsequence on which each exponent is fixed or tends to infinity. If at least one exponent is saturated, let r be the largest saturated prime. In the limit's unreduced index numerator r occurs, but r divides neither a fixed-base denominator nor s−1 for any saturated s≤r. Thus the limit cannot equal 2. If every exponent stabilizes, the index is eventually constant, and a fixed perfect value cannot be approached by strictly deficient values. A finite exponent-box search computes a positive gap: discard floors with index ≥2, retain rational saturated ceilings <2, and split remaining open rays. An infinite path would give an index limit equal to 2 and would require at least one saturation, which was excluded. A fixed perfect floor is discarded rather than used as a gap example. This overlaps the earlier project discussion in blind-003-review.md and the prior work surveyed in literature/fixed-rank-deficient-priority.md.

Suppose an odd weird N=yp^a q^b has two exterior primes p<q, y is 31-smooth, and its core has certified index ceiling I(y)≤R<2. Abundance gives 2(1−1/p)(1−1/q)<R, and since q>p,

    2(1−1/p)^2 < R.

This bounds p. If p>2/(2−R), then directly

    q < [2/(2−R)](p−1)/(p−2/(2−R)).

For p at or below that pole, the simple formula gives no uniform q bound. Nevertheless p belongs to a finite set, and the full proper divisor B=yp^a is deficient: a perfect or semiperfect B would make N semiperfect, while an abundant weird B would have at most one prime above 31, contrary to the prior smooth-input theorem. Apply the finite-palette gap to S∪{p}. As p ranges over its finite bounded set the minimum gap remains positive and is effective, and abundance forces q<2/ε. This handles arbitrary exponents qualitatively; a generic gap computation can be huge and is not a practical unrestricted search certificate.

A sharper explicit instance follows from the independently checked unrestricted-parity core boxes `check-all-parity-core-frontier.py`. If the 31-smooth support is {3,7,13,17,19,23,29}, then E=6 and the cover has only two exponent boxes:

    y=3·7·13²·23·17^a·19^b·29^c,
    a,b≥6 and c=4 or c≥6.

Saturating the last three factors gives

    I(y)<R=(4/3)(8/7)(183/169)(24/23)(17/16)(19/18)(29/28)
          =1142774/571389.

With the previously established p≥524309, the displayed exterior inequality yields q<299583823812/477229<627757. Since q is prime, q≤627749. This uses neither strict primitivity nor an exponent-height cutoff. `check-support-index-caps.py` and `support-index-caps-check.txt` compute all 14 support ceilings using exact rational arithmetic. For each of the other 13 support sets, its largest retained-box ceiling is at least 2(1−1/524309); this particular one-line global q bound therefore encounters the pole there. That is a limitation of this simple ceiling, not evidence that those supports permit actual examples or lack effective q bounds.
