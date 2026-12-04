# An effective upper bound for the remaining exterior-prime construction

Fix the seed B and a subset T of the 77 bases in the [construction](menu-proof.md). Write A=B∏p^(13kₚ−1) qᵉ for an optional fresh prime q>2000. Let D=B∏(p−1) over the entire list and H=474D. Whenever 0<|σ(A)−2A|≤24,

    A < H^(2^79).

Every prime and exponent in a surviving example of this construction can therefore be bounded in advance. This upper bound is far beyond practical enumeration. It is a bound on the cofactor A. The original question permits additional primes and different seeds.

To see that no perfect integer divides such an odd A, let P be an odd perfect divisor. It must have at least three distinct primes since (3/2)(5/4)<2. For any prime r write rᵃ exactly dividing P, allowing a=0. Then σ(P/rᵃ)>24. Indeed, at least two distinct odd primes remain, and equality requires P/rᵃ=15. For a>0 perfection would then require 4σ(rᵃ)=5rᵃ, impossible modulo r. At a=0 perfection implies σ(P)=2P>24. When multiplying any integer X by r, its shift E=σ−2·id satisfies

    E(Xr)=r E(X)+σ(X/r^v),  where r^v exactly divides X.

Thus E(P)=0, and every proper multiple of P has shift greater than 24.

Start at I(B)∏ₚ∈T p/(p−1), where I=σ/id. Sort one closing event t=p^(13kₚ) per chosen prime, and, if present, the two events q and q^(e+1). There are at most 79. At a closing event multiply the index by 1−1/t. At q multiply by q/(q−1). Every partial value is below 2.02 by the saturated bound in the preceding theorem. Each change has magnitude at most 3/t, including at q, where it equals the new value divided by q.

Let Pᵢ be the product of the first i event integers, P₀=1. The current rational denominator is at most D Pᵢ. Write completed factors with denominators that are powers of their own prime. Unclosed menu factors have denominators p−1 already included in D. If q is open, its denominator q−1 is smaller than its processed opening event. The current value differs from two. When some factor is saturated the largest saturated prime divides its displayed numerator, is fresh to B and does not divide any displayed denominator. Without a saturated factor this value is the index of a divisor of A, which has no perfect divisor.

At the first position with tᵢ₊₁≥H Pᵢ, the unprocessed changes total at most 3·79/(H Pᵢ)=1/(2D Pᵢ). The current distance from two is at least 1/(D Pᵢ), so the final distance is at least 1/(2D Pᵢ). The shift bound gives A≤48D Pᵢ. Before this cut the prefix products satisfy Pⱼ₊₁<H Pⱼ², hence Pᵢ≤H^(2ⁱ−1). If there is no cut, every exponent was processed and A≤B Pₙ with n≤79. Both cases give the claimed bound. [Integer constants and finite controls](check_height.py) · [Output](height.txt)

Team Nonexistence pointed out the unconditional finiteness of the true exterior set and the role of perfect divisors. The director derived this seed-specific bound and Team Nonexistence checked each step. The [general bounded-rank estimate](fixed-shift-bounded-rank.md) includes the classical perfect-core exceptions. Independent referee review is pending.
