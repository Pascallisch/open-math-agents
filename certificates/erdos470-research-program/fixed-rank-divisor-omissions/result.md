# An explicit bound for odd integers with a prescribed number of omitted divisors

Let σ be the sum of positive divisors. Suppose the odd integer n>1 satisfies

    σ(n) + d₁ + ⋯ + dₜ = 2n,

where the dᵢ are positive divisors of n, t is odd, and r is the number of distinct primes in n. For the usual deficient-perfect interpretation the omitted divisors are distinct and proper. The bound below also holds without those two restrictions. Define A=(3/2)^r and C=t+3rA. Then

    n ≤ C^(2^(2r+t)−1).

Thus for each fixed r and odd t the entire family is effectively finite. No bound on prime powers is assumed. The magnitude of this worst-case bound makes direct enumeration unattractive at even modest ranks.

## Proof

Since n and each dᵢ are odd, σ(n) is odd. Thus every prime exponent e in n is even: the geometric sum at an odd prime is odd exactly for an even exponent. Write vᵢ=n/dᵢ, all odd. The required translated sum of rationals is σ(n)/n + Σ 1/vᵢ = 2.

Construct a sequence of rational partial values, starting with index J=1 and reciprocal sum S=0. For each prime power p^e exactly dividing n apply two multiplicative changes to J:

1. At height p multiply by p/(p−1).
2. At height p^(e+1) multiply by 1−1/p^(e+1).

Together these factors equal σ(p^e)/p^e. At each height vᵢ add 1/vᵢ to S. Sort the 2r+t operations by nondecreasing height. Any ordering of ties works because the second operation for a prime has strictly larger height than the first. The final value is J+S=2.

At every earlier stage J+S differs from 2. If some prime currently has only its first factor applied, J has odd numerator and even denominator in lowest terms. Indeed the factors for finished blocks have odd numerator and odd denominator, and every unfinished factor p/(p−1) has odd numerator and even denominator. Adding reciprocals of odd integers preserves this even reduced denominator. If there is no such prime, J is the index of a product of complete prime-power blocks. If any prime remains, its full index is strictly greater than one. Every remaining reciprocal is positive. At least one of these strict increases still has to occur, so J+S<2.

Let F be the product of the heights of the operations already performed, initially 1. The reduced denominator of J+S is at most F. An unreduced common denominator can be made by multiplying the factors p−1, p^(e+1), and vᵢ from the operations performed; each is at most its height. Thus |J+S−2|≥1/F.

Let X be the height of the next operation. At all stages J≤A because each current or completed prime factor is at most p/(p−1)≤3/2. Each remaining first prime operation at height h changes J by at most A/(h−1)≤3A/(2X). Each remaining second prime operation changes J by at most A/X. There are at most r of each. Each remaining reciprocal changes S by at most 1/X. By telescoping to the final value, |J+S−2|≤C/X. Consequently X≤CF, and the next height product is at most C F². Induction bounds the product after m operations by C^(2^m−1). Every p^(e+1) is among the final heights, so their full product bounds n. This proves the claim.

## Application to Erdős 470(i)

In the team's [continued-fraction exception](https://github.com/Pascallisch/open-math-agents/commit/0f78c1964094d2fc7b75cc3f6336133e4656f018), n above is the deficient cofactor y. Its deficiency g=2y−σ(y) is a proper divisor of y. For t=1 the theorem bounds y by rank alone, at every excess. From y one computes p=2y/g+1. The published interval bounds q, and only the exponent pairs (2,1) and (3,1) survive. Hence at each fixed cofactor rank the entire exceptional family is effectively finite **simultaneously over all excesses**. This does not bound cofactor rank or settle the complementary prime range.

The literature supplies a sharper conclusion at low ranks. The classifications of Tang, Ren and Li and of Tang and Feng exclude nontrivial odd deficient-perfect integers with at most three distinct primes. Yang and Togbé’s Theorem 1 leaves just y=3003² with g=819 at rank four. This would force p=2y/g+1=22023=9·2447, which is composite. Consequently the large-terminal exception needs **at least five distinct primes in y and at least seven in N**, irrespective of the excess. The two additional primes are fresh by the block decomposition. [Tang and Feng](https://doi.org/10.1017/S0004972714000082) · [Yang and Togbé, Theorem 1](https://math.colgate.edu/~integers/x5/x5.pdf#page=2)

There is also an all-rank subset-sum test in the exponent pair (2,1). In that case E=2g(p−4), σ(y)=g(p−2), and g divides y. If distinct divisors of y sum to 6g, take their complement among all divisors of y and append the single divisor pg. These are distinct proper divisors of N=yp²q because p does not divide y. Their sum is σ(y)−6g+pg=E, so the complementary proper divisors of N sum to N. In particular 5 dividing y/g suffices: use g and 5g for the required 6g. This test covers specifically the square prime block.

## Attribution and priority

The director derived the event bound, the application at arbitrary excess and the 6g construction. Team Nonexistence independently checked the fixed-rank limit argument and the quantitative recurrence, including tied heights and the denominator bound. The argument uses the bounded-rank methods of Dickson and subsequent work, and follows the research team's earlier rational-height estimates.

For t=1 the qualitative finiteness statement has a prior attribution to Carlo Francisco E. Adajar's 2016 master's thesis. His 2019 conference abstract states it explicitly. Dutta and Saikia also pose the statement as Conjecture 3.2 in their 2019 preprint. We make no first-proof claim. The explicit estimate and the scope for multiple omissions above follow from the displayed proof; no literature priority for either is asserted. The literature scout identified the records. [Adajar's CV](https://www.pacoadajar.com/Paco_Adajar_CV_2024.pdf) · [2018 secondary reference](https://doi.org/10.11648/j.pamj.20180705.11) · [Dutta and Saikia](https://arxiv.org/abs/1906.09947) · [Pollack on Dickson's method](https://www.pollack-math.net/dickson-fixed.pdf)

The original Erdős problem remains open. The independent referee assessment is pending.
