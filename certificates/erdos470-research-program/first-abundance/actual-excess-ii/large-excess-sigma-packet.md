# A forced σ(q^b) packet when the true excess exceeds the cofactor

Terra, 2026-12-07. This complements the director's sixth-power reduction in `actual-excess-directive/angular/order/two-block-true-shift-powers.md` and uses actual physical rows. The N=2688975 control and its earlier reserve witnesses are due to Thing 2; the paired-block witness here is a separate reconstruction. No arbitrary-rank odd-weird exclusion is claimed.

Let N=MPQ be strictly primitive abundant, P=p^a and Q=q^b complete prime powers, gcd(M,pq)=1, and E=σ(N)−2N>2M. Put K=MP and d=σ(Q). If

    d | 2MP,                                                   (1)

then d|E: multiplicativity gives E=σ(K)d−2KQ, and gcd(Q,d)=1. Strict deficiency of N/p also gives

    0 < t=E/d < σ(M).                                         (2)

Indeed, with H=N/P=MQ, the exact deletion identity is E=σ(H)−p(2N/p−σ(N/p))<σ(H)=σ(M)d. If t is a subset sum of proper divisors of K, repeat that same subset in each of the q^j rows, 0≤j≤b. These are distinct proper divisors of N and sum to dt=E. The construction is valid for arbitrary rank and any heights; it uses full q-layer packets but no assumption that M has a complete row.

A directly testable sufficient condition follows. Suppose the proper-divisor subset sums of K contain [g,s(K)−g], where s(K)=σ(K)−K, and suppose

    d g ≤ 2M,          s(K)−g ≥ σ(M).                          (3)

Since E>2M, (2) places integer t strictly above g and below σ(M), hence inside the actual proper-core interval. Together (1) and (3) therefore force semiperfection at this E. This condition is sufficient, not asserted to follow from strict primitivity. For a singleton Q=q, the common relation q=2p−1 ensures (1) automatically because q+1=2p divides 2MP.

## A genuine limit on the smaller-core conversion

The actual strictly primitive N=2688975=225·17·19·37 has E=135090. Choose M=3825=225·17, P=19, Q=37. Then E>2M, σ(M)=7254, s(M)=3429, d=σ(Q)=38 divides 2MP, and

    t=E/38=3555 ∈ (3429,3825).

Consequently t is not an M-divisor subset sum: it lies in the full-core central gap. In fact even unequal unit/q row digits cannot represent E. If E=x+37y with x,y∈U(M), then 0≤x≤σ(M) forces 3456≤y≤3651, wholly inside that same missing central gap. Hence U(M)+37U(M) misses the **true** E. This refutes the natural universal claim that the forced divisibility plus E>2M already gives a smaller-M two-row representation.

The actual target does have the larger-core packet promised above:

    3555=855+1275+1425,
    135090=(855+1275+1425)+37(855+1275+1425).

Each coefficient is a proper divisor of K=72675, so all six coins are distinct proper divisors of N. The actual proper-K subset sums contain [12,72393], and s(K)=72405≥7254+12; also 38·12≤2M. Thus this input satisfies the interval version (1)–(3), while the smaller M rows provably fail. Its five deletion deficiencies are 96330,8550,10070,7398,270 in input-prime order 3,5,17,19,37. The control is semiperfect, not weird.

The separate genuine T19 control N=1062765 also has E>2M for M=495, P=19, Q=113: d=114 divides 2MP and E/d=75=9+11+55. Both controls are known physical inputs, not a census. `large-excess-qpacket-check.py` verifies true excesses, deletions, the first control's smaller-core gap, the proper-K interval and its six literal divisor coins. The exact divisibility (1) and proper-center hypotheses remain the actual open restrictions for a general input.
