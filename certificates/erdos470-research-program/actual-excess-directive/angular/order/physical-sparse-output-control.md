# A physical E942 control that passes two block tests

The director constructed Q with full prime powers

    317⁴ · 967 · 991 · 997 · 1033 · 1051 · 1087 · 1951 · 68311
         · 173592403 · 88494327859513 · 43202142560108113.

Both Q and N=315Q cross their respective thresholds strictly: I(Q)>105/104 and I(N)>2, and every proper divisor is below the corresponding threshold. Q obeys the required support, gcd(Q,σ(Q))=1 and gcd(σ(Q),105·157)=1.

For F=104σ(Q)−105Q the full passing input modulus gcd(Q,104σ(Q)−157) is exactly 317⁴. Precisely two of the twelve block divisor sums divide 105Q+157, namely 968 and 998. In particular F≡157 modulo 4,877,676,032,694,872. Nevertheless F>157. The divisors of N at most 942 sum to just 941, so no subset sums to 942. Its actual excess, 6F, **is** represented by 26 distinct proper divisors. Complementation among the proper divisors therefore proves N semiperfect.

The [exact replay](check-e942-sparse-control.py) gives the 26 terms, checks every single-prime deletion for both thresholds, and proves primality with complete p−1 certificates or trial division. No exhaustive search claim is involved. To find the control, start with the deficient 317⁴ and adjoin admissible primes to approach the threshold from below. For a final deficient prefix H, A=104σ(H) and D=105H−A, a singleton q gives F(Hq)=A−Dq. A progression enforcing the old block congruences below the crossing A/D supplied the displayed last prime. This construction and explicit representation are the director's. An independent referee review is outstanding.

This control isolates the remaining issue in the [sparse output theorem](sparse-output-crossing.md). It satisfies the actual crossing and the additive miss at the specified target on the same integer. A large finite collection of compatible residues, here compressed into one modulus, still has to discriminate the true shift. The two passing outputs do not meet the theorem's guaranteed lcm bound for this retained cofactor.
