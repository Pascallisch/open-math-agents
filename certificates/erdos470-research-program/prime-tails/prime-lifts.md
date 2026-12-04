# Raising one prime power in a rough abundant integer

Let N be an odd abundant integer and let R be its least prime. For every fixed ε with 0 < ε < 1 and every sufficiently large R, the following holds. For any prime p dividing N with p ≤ exp(R^(2−ε)), one can increase the exponent of p alone until the resulting integer is a sum of distinct proper divisors. This gives no assertion that the original N is already semiperfect. There is also an effective finite criterion. For example, when all primes of N are at least 13, it works for every prime factor through 156,728,328,192.

Write N = hp^a with p coprime to h, and put S = σ(h). Abundance gives S/h > 2(p−1)/p. The preceding one-prime lifting proof applies once the largest gap between successive subset sums of the proper divisors of h is at most 2h/p and τ(h) ≥ 4p−4. Indeed the gap of the full divisor digit set is then at most max(2h/p,2h−S), strictly below S/(p−1). Its reciprocal digit interval fills, and the complete set of prime-power multiples of the divisors of h supplies the finite correction. The resulting exponent can be taken at most max(a, floor((S−1)/(p−1))). [Proof of the lifting criterion](../excess-2310/smallest-prime.md)

Choose an odd prime lower bound r ≤ R and an integer X ≥ r. Let A be the product of q/(q−1) over all primes from r through X, let B=2(1−1/r), s₀=1−A/B and M=floor(Xs₀). Assume s₀≥1/r, M≥4, and binom(M,2)≥X. Let n be the first length at which the product q/(q−1) for the consecutive primes starting at r exceeds 2. Put L=max(M+1,n−1). Every prime factor p satisfying

    p ≤ min(2 X^(M−2), 2^(L−2)+1)

obeys the conclusion. A complete proof follows.

The sum s of reciprocals of distinct primes q>X dividing h exceeds s₀. Indeed S/h>2(p−1)/p≥B. The saturated contribution from the small bases is at most A, so the product of (1−1/q) over the large bases is strictly below A/B. This product is at least 1−s. Each large prime contributes less than 1/X, so there are at least M+1 large primes. Also N has at least n distinct prime factors by saturated index, and h has at least n−1. This proves τ(h) ≥ 2^L.

For increasing positive integer weights w_i, their maximum consecutive subset-sum gap equals max_i(w_i−sum_{j<i}w_j). Inductively the old subset sums and their translate by the next weight leave a larger gap only if the translated set begins above the old total; each positive gap of this form persists because all subsequent weights are at least w_i. For a proper divisor w_i=h/k with k>1, the smaller weights divided by h sum to the reciprocals of the divisors of h strictly above k.

If r≤k<X, the large primes alone have reciprocal sum s>1/k. For X^(t−1)≤k<X^t and 2≤t≤M−2, use all products of t distinct large prime divisors of h. They are greater than k. Summing over ordered selections, after i selections at most i/X of reciprocal mass has been removed. Thus their reciprocal sum as unordered products strictly exceeds

    product_{i=0}^{t−1} ((M−i)/X) / t! = binom(M,t)/X^t ≥ 1/X^(t−1) ≥ 1/k.

The middle inequality follows from binom(M,t)≥binom(M,2) in this range. These k give no positive gap. Every other k is at least X^(M−2), so its weight is at most h/X^(M−2). The two conditions in the lifting criterion now follow.

For the asymptotic statement take r=R and X=floor(r^(2−ε/2)). Mertens' product theorem gives A→2−ε/2 and B→2, hence s₀→ε/4. Thus M grows at least proportionally to X with a constant depending on ε. Both terms in the displayed bound eventually exceed exp(r^(2−ε)). This argument uses only the leading Mertens asymptotic.

The elementary figure at r=13 uses X=36, M=9 and n=41. Run `python axis_ranges.py` to reproduce it and the additional cutoffs with exact integer arithmetic. Team Nonexistence proved the lifting criterion and independently checked the director's large-prime product argument, including strict endpoints and the improvement to M+1 bases. Further analytic improvements are being investigated separately.
