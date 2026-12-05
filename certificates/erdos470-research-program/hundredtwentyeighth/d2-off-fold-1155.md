# A genuine off-fold d=2 precursor and three-block control

M=1155=3·5·7·11 is an actual odd G=3 lattice-complete deficient precursor:

    σ(M)=2304=2M−6,  s(M)=1149,  m=M/3=385,  d=2.

Its proper-divisor subset sums have only the two holes 2 and 1147, so all multiples of 3 in [0,1149] are represented. The exact bitset is checked by `d2_off_fold_control.py`.

This precursor is reached from the lattice-complete cores 15→105→1155. At 15, normalized b=s/3=3, so the fresh base 7 fails the soft sufficient folding inequality p≤b+1. Nevertheless the proper sums of the actual resulting 105 are independently 3-lattice complete, and so are those of 1155. This shows the soft certificate is not a necessary condition; it does not challenge the previously proved first-failure theorems.

## Targeted inverse generation

For a deficient prefix X with one fresh singleton q left, D(Xq)=6 requires the exact inverse

    q=(σ(X)+6)/(2X−σ(X)).

We tested the explicit small factor template X=3^a5^b r^e, with 1≤a≤8, 1≤b≤6, prime 7≤r<200, e∈{1,2,3}, and required prime q>r. The only hit is X=105,q=11, giving M=1155. The code verifies the exact inverse; this finite template check neither classifies all d=2 cores nor duplicates an unbounded or existing worker.

## An actual strict abundant control

The precursor has room for the new three-base case: take p=1009,q=1013,r=1601, all fresh and above m=385. The first p fails the soft bound p≤s(M)/3+1=384. The prefix M p q is deficient with exact deficiency 1471710; the final r is the largest prime permitted by the strict singleton abundance inequality. The resulting odd number

    N=1155·1009·1013·1601=1890052761135

has actual excess 3410850 and every one-prime decrement is deficient. It is nevertheless semiperfect, as the following distinct proper divisors sum to that excess:

    1170015 + 1165395 + 233079 + 168105 + 167145 + 166485
    + 106365 + 52833 + 33621 + 33429 + 33297 + 21273 + 21189
    + 15195 + 15135 + 4803 + 3039 + 231 + 165 + 33 + 15 + 3.

The executable checks primality, the true deficit, every decrement and this explicit sum. This is a real strict abundant control outside the soft-fold certificate, not a weird-number witness. An actual deficiency-twelve d=4 precursor remains M=45, documented separately; neither fact resolves other prefixes or unrestricted rank.
