# Excess six, 5-free squarefree sole-output-three inputs

Suppose N is odd and squarefree, σ(N)=2N+6, all prime divisors of σ(N) belong to {2,3}, and 5∤N. The independently proved reciprocal-tail bound for this class forces 3|N. Every proper divisor at most 6 is then among 1 and 3, so N would be weird.

Write N=3U, and p+1=2^a(p)3^b(p) for each p|U. From 4σ(U)=6U+6,

    U+1 = 2^(1+Σa(p)) 3^(Σb(p)−1).

If b(p)>0, then p≡−1 mod 3; if b(p)=0, then p is a Mersenne prime other than 3, with a(p) odd and p≡1 mod 3. Thus the number k of positive b(p) is odd, and the equation forces Σb(p)≥2.

In fact k≥3. If k=1, the supplier is at least 11. For the other inputs, even allowing every odd exponent a≥3,

    Σ 1/(2^a−1) ≤ (8/7) Σ_(a odd≥3) 2^(−a) = 4/21.

Since ∏(1+u_i)≤1/(1−Σu_i) for nonnegative u_i with sum below 1, these Mersenne inputs have squarefree index at most 21/17. Including 3 and the unique supplier gives at most (4/3)(12/11)(21/17)=336/187<2, contradicting abundance. Therefore at least three distinct fresh primes have b(p)>0. This is unconditional within the stated class and has no rank cutoff.

For comparison, without invoking abundance, if exactly one supplier p has b=b(p)≥2 and U=pV, the exact equation forces v_3(V−1)=b−1. Indeed U+1=2^a3^bV−(V−1) and v_3(U+1)=b−1. The abundance bound excludes this subcase, but the identity may be useful for related targets.

The eight smallest allowable 5-free inputs are 3,7,11,17,23,31,47,53, whose squarefree index product is less than 2. Thus rank is at least 9; this is weaker than, and compatible with, the unbounded three-supplier condition. No exact solution is asserted.
