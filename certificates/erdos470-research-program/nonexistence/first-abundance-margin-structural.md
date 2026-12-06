# Diagonal two-row repair with a reserved interval

Let N=p^a h, p fresh to h, and let R,T be disjoint sets of proper divisors of h. Suppose their subset-sum sets contain respectively all integers [b,b+p] and [f,g]. Then every integer in

    [(p+1)f+b, (p+1)g+b+p]

is a sum of distinct proper divisors of N. Indeed, if x=(p+1)t+z with t∈[f,g] and z∈[b,b+p], select a T-subset summing to t in both the 1 and p rows, and an R-subset summing to z in the 1 row. The sets are disjoint in each row; pd<N for d<h, even when a=1. Consecutive t values give adjacent blocks of p+1 integers. This applies at arbitrary rank and exponent and does not need primitivity, abundance, or a full center for h. As an excess test it suffices that the actual E lies in the displayed interval. The stronger concrete test x=(p+1)t+z works even when [f,g] or [b,b+p] is replaced by a single attained value. The condition is sufficient, not an equivalence with semiperfection or with a positive pigeonhole margin.

Actual first-abundance control: N=243705=3·5·7·11·211 is strictly primitive abundant, with E=1038. For p=3, h=81235. Choose the disjoint sets

    R={1,5,7,11,77,211,385},  T={35,55}.

P(R) contains [678,681]: 678=385+211+77+5, and 679,680,681 are obtained using the separate 1 or replacing 5 by 7. P(T) contains t=90. The resulting certified interval [1038,1041] includes E, giving the proper-divisor representation

    1038=385+211+77+5 + 35+55 + 3·35+3·55.

A direct truncated bitset computation gives L=347, |A|=199, |B|=148, |A∩B|=85, so the sufficient strict cardinality margin is zero although this structural certificate succeeds. The example confirms that a proof using only strict pigeonhole margin for every chosen p would miss genuine representations; it does not disprove the existential positive-margin conjecture, since other primes can have positive margin.
