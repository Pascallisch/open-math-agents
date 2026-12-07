# Close exterior primes over prefixes of deficiency 6, 18 or 30

Continue the [two-supplier bands](../../../first-abundance/actual-excess-ii/d6-two-supplier-bands.md) for the fixed sparse core H. Suppose an odd N=Pq^a r^b with a,b≥1, distinct fresh q<r, P a multiple of H, and σ(P)=2P−d with d∈{6,18,30}. Assume the proper divisors of P attain every integer in [954,P−d−954], as in the conditional first failed fold. Put S=σ(P) and Δ=r−q. If

    q + 1951Δ ≤ P−d−1907,

then every integer between 954 and qS+P−d−954 is a sum of distinct proper divisors of N. In particular if a=b=1, the preceding prefix is deficient, Pq is deficient, and E(N)≥954, then N is semiperfect. For arbitrary heights the conclusion applies whenever the actual E(N) lies in the represented interval.

## Exact disjoint rows

Take C to be the subset sums of the 14 literal H-divisors

    1,3,5,7,9,15,21,35,45,63,105,315,317,951.

The coins sum to 1892. Their two-copy multiset attains [0,3784]: at each next coin c, one has c≤1+2 times the sum of earlier coins. Thus C+C contains all integers in that interval. Complementation within the one-copy sum proves C−C=[−1892,1892]. Also 1951 is a divisor of H.

For every t∈[0,S], choose y a full-divisor subset sum of P and z a full-divisor subset sum of P with 0≤z≤1951 and y+z=t. In detail, C+C covers the low end through 3784. The proper center [954,P−d−954] and its translate by 1951 cover from 954 to P+997−d. These include all integers through P+954 where the center with the added divisor P starts. This second center reaches S−954. Finally, C−C supplies t near S, by writing t=S−u+z with u,z∈C and complementing u within all divisors of P to obtain y. At t=0,S take z=0. The condition on q guarantees P large enough for the stated intervals to overlap. The [literal replay](check-gap-six-close-pair.py) checks the only fixed small-coin assertions.

In N use the unit-P proper subset row for any sum x∈[954,P−d−954], the q row for qy, and the r row for rz. All selected divisors are distinct and proper even when a=b=1, because the latter two rows each omit the other exterior prime. The resulting sums fill intervals

    [qt+Δz+954, qt+Δz+P−d−954].

For consecutive t their starts can differ in either direction, but the absolute difference is at most q+1951Δ. This is at most the number of integers in an interval. Therefore the union fills between the two endpoints provided by z=0 at t=0,S.

For the singleton case, let T=2P/d. For the three stated deficiencies T is P/3, P/9 or P/15. The fixed H provides both integrality and several remaining prime divisors in each case, so T is odd and composite. The deficiency of Pq says q>T−1. Primality and oddness give q≥T+2. Then δ=dq−S=d(q−T+1)≥3d and

    E(N)= qS+S−δr < qS,

since δr≥3dq>dq>S. This puts every actual E≥954 in the represented interval under the displayed close-prime condition. The result leaves larger separations and high actual excesses outside the interval open. It does not assert a physical fixed-H prefix of any of these deficiencies exists.

Terra Nonexistence II independently checked the deficiency-six row argument and singleton bound. The same inequalities for 18 and 30 are made explicit here. Director derivation from the documented inherited proper center and Nonexistence II's earlier disjoint rows. No assumption about a subset sum of a relaxed or normalized target enters the proof.
