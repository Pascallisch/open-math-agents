# One raw core interval lifts asymmetric physical rows

Nonexistence II, 7 December 2026. This extends `asymmetric-normalized-bands.md` without assuming a complete normalized core or even D|K. It is a sufficient semiperfection certificate at the actual E, not a necessary condition for weirdness.

Let N=KT, gcd(K,T)=1, and U(K) be subset sums of distinct full divisors of K. Choose distinct proper exterior divisors 1<x<y<T, so the physical x- and y-rows are disjoint from one another and from the unit row. Assume

    [u,u+W]∩Z ⊆ U(K),
    {a+hi: 0≤i≤J} ⊆ U(K),                                  (1)

where u,W,a,J are nonnegative integers and h is positive. Separately choose any fixed sum R of distinct proper divisors of N disjoint from all three rows. R may be zero. A single raw interval can serve both roles in (1); no subset needs to remain disjoint across different rows.

Put δ=y−x and suppose hδ≤W+1. For each fixed n=i+j, independent AP choices on the two rows and the unit interval produce every integer in

 [R+(x+y)a+u+hxn, R+(x+y)a+u+W+hyn],                    0≤n≤J;
 [R+(x+y)a+u+h(yn−δJ), R+(x+y)a+u+W+h(xn+δJ)],        J≤n≤2J.  (2)

For each n the allowed j are max(0,n−J)≤j≤min(n,J). Successive j values change the starting point by hδ, so the unit intervals touch. Every constituent d|K is used at most once in its own row; the three physical rows and the fixed reserve are mutually disjoint. Thus if the actual E lies in any band (2), N is semiperfect. No global completion, prime-rank bound, or numerical search is assumed.

Set n₀=max(0,ceil((hx−W−1)/(hδ))). If n₀≤J, all integers in the central interval

 [R+(x+y)a+u+hxn₀,
  R+(x+y)a+u+W+h(x+y)J−hxn₀]                            (3)

are represented. The low bands touch from n₀ through J because hδn≥hx−W−1; complementing the AP indices and the unit interval yields the high half. When n₀>J, individual bands remain valid but (3) is not asserted. If hδ>W+1, even a single n-band can have holes. These are limitations of this certificate, not proof that a target misses all actual divisor subsets.

## Targeted actual input beyond the normalized hypothesis

Take K=225, T=17·19·277 and

    N=20130975,    σ(N)=40332240,    actual E=70290.

All five maximal prime deletions are deficient, so N is strictly primitive abundant. The core is deficient with D=2K−σ(K)=47, but 47 does not divide 225. Therefore no D|K normalized-core hypothesis is being invoked. The fixed nine raw core divisors have subset sums containing the entire interval [68,110]. This fact was already used in `third-row-157-extended.md` and is independently checked by the targeted verifier below.

Use x=17, y=19, unit interval [68,110], AP a=68,h=1,J=42, and the separate physical reserve

    R=277·(3+5+9+225)=67034.

Here δ=2≤43 and n₀=0, so (3) certifies the complete absolute interval [69550,71104], containing the same actual E. One explicit selection is

    70290=277·(3+5+9+225)+17·(25+45)
          +19·(3+25+75)+(9+25+75).

The verifier checks all 12 distinct proper divisors, exact actual excess, interval and strict deletions. This targeted N exceeds the 20-million limit of Thing 2's frozen AE-T9/T11 census. I did not exhaustively search other project records, so I claim only a newly checked individual beyond that cited cohort, not global novelty or a previously proven miss. This input is semiperfect and is not a weird candidate.

For an explicit packing failure when hδ>W+1, take the physical core K=9 and its raw interval U(K)⊇[0,1], with exterior factors 5 and 23 and no reserve: at n=1, the two chosen rows and this unit interval produce only [5,6]∪[23,24]. Targets between these intervals are not supplied by this selected bank; they may be supplied by other divisors. The even weird 70 is compatible with the theorem because none of its physical row certificates can cover its missed excess 4.

[Targeted checker](raw-interval-control.py) · [Output](raw-interval-control.out)
