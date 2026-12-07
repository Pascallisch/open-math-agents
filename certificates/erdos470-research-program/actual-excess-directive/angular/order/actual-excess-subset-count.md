# How many proper-divisor subsets must collide?

Let N be odd and abundant, with all proper divisors deficient. Write E=σ(N)−2N>0, P for the largest prime factor, and τ(N) for the number of divisors. Then the number of subsets of the proper divisors satisfies

    2^(τ(N)−1) > N(1+E/(2N))^(P+1).

Consequently at least (P−1)E/2 unordered pairs of distinct subsets of proper divisors have the same sum. This is an actual-excess result for any smallest odd weird number, at every rank and every height. The pair may have any common sum, and counting it gives no distinct-row overlap at a prescribed value. This limitation matters for Pascal's [first-abundance overlap proposal](../../../hundredninetysixth/first-abundance-control-review.md).

## Keeping the amount by which the index crosses its target

Use integer α<β and the hypotheses and notation of the [mixed product comparison](convex-prime-block-crossing.md). Denote the final index by I and the product of all full block divisor sums by S. Let s<0 be the last actual slope in its prescribed increasing order, and λ=−1/s. Then at the first crossing of β/α,

    αS · (I/(β/α))^λ < (α+1)^D,

where D is the product of one plus each block exponent.

In the reference comparison the cumulative reference cost at prefix j is ((α+1)^D_j−1)/α. If any proper prefix has actual cost strictly below its reference, freeze it. The new integer numerator α' then satisfies α'+1≤(α+1)^D_j. On the remaining shorter list the first crossing is still terminal and its overshoot I/(β/α) and last actual slope do not change. Induction proves the bound. Otherwise every proper prefix has nonnegative actual minus reference log-cost. Convex tangents and summation by parts give log(I/I_ref)≤s log(S/S_ref) as in the companion proof. Since I_ref<β/α, multiplication by λ cancels the last log-cost and gives αS(I/(β/α))^λ<αS_ref=(α+1)^D−1. This argument also covers a single block.

At base r and height b let μ be the weighted mean of j=0,…,b with weights r^j. Then −1/s_i=μ/(b−μ). At b=1 this equals r. At b≥2 and r≥3 the deficit b−μ is the mean of a truncated geometric distribution on 0,…,b, strictly below 1/(r−1)≤b/(r+1). Thus −1/s_i≥r at every block. The last actual slope maximizes −1/s_i, so λ≥P. Take α=1, β=2 and all blocks of N. Every proper prefix is deficient, so the full list crosses for the first time at N. The claimed subset-count inequality follows by replacing λ by P and writing σ(N)=2N+E.

The range of possible proper-divisor sums is the integer interval [0,N+E]. If S_0 subsets enter at most R bins, the number of unordered equal-sum pairs is at least S_0−R, because binom(k,2)≥k−1 for each occupied bin. Bernoulli's inequality and the strict bound above give S_0≥N+(P+1)E/2+1 because P is odd. Subtracting N+E+1 bins proves the pair count. Neither this calculation nor its multiplicities control the location of the collisions. For example 945 has plentiful subset collisions and still misses the positive value 2. Its actual E is 30 and is representable. Even the smaller general pigeonhole inference from global collisions to the actual excess fails at the even strictly primitive weird number 70.

Director's weighted comparison and physical consequence, independently checked by Terra Nonexistence I and II; the explicit pair count was sharpened by Terra I. Related work includes Pascal's direct overlap proposal and the Cook/Nielsen product comparison for unit factors. External referee review and prior-art assessment remain open. The positivity of a subset coefficient at the specific actual E is the unresolved objective.
