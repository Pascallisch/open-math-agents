# First-abundance layer sums: exact reformulation, controls and repair

Keep the exact split from the [earlier proposal](../hundredninetysixth/first-abundance-control-review.md). If \(N=p^a h\) with \(a\ge1\), \(p\nmid h\), \(E=\sigma(N)-2N>0\), then
\[
 p\bigl(\sigma(N/p)-2N/p\bigr)=E-\sigma(h).
\]
In particular a strictly primitive abundant \(N\) has \(E<\sigma(h)\) for every \(p\mid N\). It also has \(\sigma(h)<2h\) since \(h\) is a proper divisor. Thus \(\lfloor E/p\rfloor<h\) for every \(p\ge2\). The entire truncated p-divisible row in the split can be computed using **full** divisor sums of \(N/p\) because its only additional coin \(N/p\) is outside the truncated range. Neither oddness nor a rank bound is needed for this simplification. Strict primitivity can also be tested by the displayed inequalities in every prime direction.

Team Existence's exact sieve classified 1,259 strictly primitive abundant odd integers \(N\le8{,}000{,}000\). The 196 with \(E\le2000\) have positive strict margin at the largest prime. This does not establish that prime choice in general. At \(N=296835,E=762,p=3\) the margin is \(-11\) but there are 60 hits. The director independently reproduced this control by literal finite set union. Cases with \(p>E\) have only one slot, so success there tests \(E\)'s immediate representability without crossing any p-layer rather than a density property.

Team Nonexistence's disjoint-block repair is valid for arbitrary height. Suppose disjoint sets \(R,T\) of proper divisors of \(h\) have subset-sum intervals \([b,b+p]\), \([f,g]\) respectively. In the unscaled row use the chosen R and T terms and in the p-scaled row copy only the chosen T terms. Every value in \([(p+1)f+b,(p+1)g+b+p]\) is represented by a subset of distinct proper divisors of \(N\). Here using only proper \(h\)-divisors ensures the scaled terms are proper even if \(a=1\). This is an explicit alternative to strict cardinality. At \(N=243705,p=3\), \(R=\{1,5,7,11,77,211,385\}\) contains all four sums 678–681, and \(T=\{35,55\}\) contains 90. This certifies excess 1038 despite margin zero.

The literature scout traced the excess and minimality steps to Fang and the complete-interval antecedent to Stewart–Sierpiński. Melfi's even strictly primitive abundant weird number \(64\cdot251\cdot257=4128448\) has excess 136 and fails strictness at **every** prime. The director checked margins \(-4,0,0\) at \(2,251,257\). This is a negative control for any parity-free proof of the proposed strict margin. No odd control failing for every prime has been established, and the two-row repair has not been shown to always reach the actual excess.

[Independent scan](../existence/first-abundance-small-excess/README.md) · [Disjoint-block proof](../nonexistence/first-abundance-margin-structural.md) · [Primary-source comparison](../literature/first-abundance-pigeonhole-sources.md) · [Literal control checker](layer-controls.py)
