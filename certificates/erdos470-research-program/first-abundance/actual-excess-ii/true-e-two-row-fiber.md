# A true-excess two-row fiber and a primitive miss

7 December 2026. This records an exact local criterion and an independent hand reconstruction of the director's previously frozen control N=23082885 from `prime-deletion-two-row-average.md`. It complements the positive-tilt and distinct-support criterion in `tilted-row-collisions.md`. No broad search or odd weird candidate is claimed.

Let N be odd strictly primitive abundant, E=σ(N)−2N>0, p^a||N and H=N/p^a. Write D(N/p)=2N/p−σ(N/p)>0. The physical deletion identity is

    E=σ(H)−p D(N/p), so 0<E<σ(H).                         (1)

Define U(H) as all subset sums of the distinct divisors of H and put K=floor(E/p). The sets

    X={j∈[0,K] : E−pj∈U(H)},     Y=U(H)∩[0,K]

have a common point precisely when the true E is a subset sum from the two independent p-valuation rows {d:d|H} and {pd:d|H}. The rows are physically disjoint. Since H is deficient, σ(H)<2H; (1) makes E<pH even if a=1, so the only possible improper divisor N cannot enter a witness. The exact sufficient criterion

    |X|+|Y| > K+1                                            (2)

follows by pigeonhole on [0,K]. It is a distinct-value condition; a number of representations or the global subset surplus is not a substitute. Localizing to any subinterval J⊂[0,K] gives the sharper sufficient condition |X∩J|+|Y∩J|>|J|. For a singleton p-block, the two rows contain every divisor of N, so an unrestricted existential assertion of a hit for every input already contains the odd semiperfection problem.

## Strictly primitive actual-E miss

For the director's N=23082885=3²·5·7·127·577, actual E=246 and p=3, H=2564765, σ(H)=3551232. Every maximal prime deletion is deficient; in order 3,5,7,127,577 the exact deficiencies are 1183662,1538818,824358,2838,138. The companion checker verifies (1) and all physical claims.

The unit-row divisors affordable at E are 1,5,7,35,127, and the p-row coefficients affordable at E are 1,5,7,35. Their combined actual coin mass is 175+144=319>E. Nevertheless the two-row target misses. Indeed without the coin 127 all the other affordable coins together sum to 192, so a two-row witness would have to contain 127 and hence require

    u+3v=119,    u,v∈U({1,5,7,35}).

The subset-sum set is

    {0,1,5,6,7,8,12,13,35,36,40,41,42,43,47,48}.

Since 0≤u≤48, one needs 24≤v≤39. The only possible values are 35 and 36, leaving u=14 or 11, neither attained. Thus E is missed by these two rows although both the universal interval E<σ(H) and the affordable-mass bound hold. In (2), K=82 and X,Y have cardinalities 11 and 16, with empty intersection; the exact lists are in the checker.

This is not a weird example: the same actual E has the physical repair 246=127+105+9+5, with 9 in the previously unused p² row. The control therefore refutes only a fixed two-row or aggregate-mass implication. It does not refute an inequality using new row-specific support information, a representation with more rows, or an existential theorem about a different prime.
