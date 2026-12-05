# Two simultaneous shifts close the remaining q≤L fringe

Let X=906465, s=σ(X)−X=786975, g=92, L=s−2g+1=786792. Let P(X) be the proper-divisor subset sums. The exact seed check `duet_fringe_two_offsets.py` confirms the 16 seed holes, all in the two fringes, and that no two differ by 2. In particular, if t,t+2∈P(X) with t+1 absent, then t−1∈P(X).

In the rectangle of `hundredtwelfth/duet-low-fringe.md`, assume q≤L. The earlier argument covers r≤L or δ=r−q≥2q−L. In the remaining case r>L and 0<δ<2q−L, we have δ<q. Use both shifted offsets, not just one:

    qt,  q(t−1)+r=qt+δ,  qt+r,  q(t+2).

They are available from qP(X)+{0,r}, and their consecutive differences are δ,q,q−δ, each at most L. Thus the translates of [g,s−g] meet across every 2q gap in qP(X). Gaps of q also meet because q≤L. The original argument in the cited note then joins this low interval to Duet's existing central window and reflects it, giving the full proper-divisor-sum interval [g,s(Xqr)−g] and maximal spacing at most 2. Its later-prime folding and semiperfection consequences therefore extend to all q≤L in the stated rectangle, without the earlier extra condition on r or δ. Example q=700001,r=786803 lies in the formerly uncovered subcase.

## Why universal low-fringe restoration fails beyond the seed sum

For any unitary extension X·V whose fresh prime bases all exceed s+1, the integer s+1=786976 is not a divisor subset sum: every divisor below it is a proper divisor of X, and all those proper divisors total only s. Thus a universal radius-92 interval is impossible once the smallest fresh base exceeds s+1, regardless of exponents or how many later blocks are added.

The stronger arithmetic control 787080 is the first multiple of 210 above s. It too is unattainable whenever every fresh base exceeds 787080. For example q=787091 and r=787099 are fresh primes in the close-pair rectangle, but 787080 is missing from their proper-divisor subset sums. Its divisibility by 210 matches the necessary divisibility of an actual excess; this remains only a subset-sum counterexample, not an assertion that this pair has excess 787080 or is weird. Universal restoration also fails within the short range L<q≤s+1: for consecutive primes q=786971,r=786979, the integer 786973 is a seed hole and 786973−q=2 is also a seed hole. Since r and X exceed it, the sum is unattainable. Likewise q=786959,r=786971 misses 786961. These are further subset-sum counterexamples, not odd weird numbers.
