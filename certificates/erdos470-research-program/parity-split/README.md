# The square case extends to one prime at odd exponent

For every odd abundant N in which at most one prime has odd exponent, if all prime factors of σ(N) are at most 59, N is semiperfect. The other prime exponents, the size of N and its number of distinct prime factors are unrestricted.

Consequently, a hypothetical odd weird number whose divisor sum is 59-smooth has at least two distinct input primes at odd exponent. At any number k of such primes, their reciprocal sum exceeds 14224538813/20368444788813. In particular their smallest is less than 1432k, and it is at most 60000000000 independently of k.

## From the square theorem to arbitrary parity

Let A be the product of all exact prime powers in N with even exponents, and write N=AC. Then A is square, gcd(A,C)=1 and σ(A)|σ(N). Every multiple of a semiperfect number is semiperfect by scaling the selected divisors. In a hypothetical weird N the square A avoids the eight explicit semiperfect divisors in the [square certificate](../square-smooth/square-output-59.md). That certificate therefore bounds its abundancy index by

    I(A) = σ(A)/A ≤ R = 40708440500000/20368444788813 < 2.

For any pᵉ∥C, its index is strictly less than p/(p−1). Abundance gives ∏_{p|C}(1−1/p)<R/2. The elementary product lower bound ∏(1−x)≥1−Σx then gives Σ_{p|C}1/p>δ, with δ=1−R/2. This proves the rank-dependent smallest-prime bound since 1/δ<1432.

All these p+1 divide σ(N) because e is odd. To obtain the absolute bound suppose all p>B=60000000000 and sum over every even 59-smooth m>B in place of the values m=p+1. For s=2/5,

    Σ_{p|C}1/p ≤ (1+1/B) B^(s−1) 2^(−s) ∏_{q≤59, q prime}(1−q^(−s))^(−1) < δ.

The last strict inequality is certified with rational arithmetic in the independent verifier. It takes t_q=⌊1000·q^(2/5)⌋, replaces 2^(−s) by 1000/t₂ and each Euler factor by t_q/(t_q−1000), and raises the resulting comparison to the fifth power. This contradicts the reciprocal lower bound. The case k=0 was already excluded by Team Nonexistence’s square theorem.

## Exactly one prime at odd exponent

For k=1 we know p<1/δ<1432. If the odd exponent is e=1, check p+1. For e≥3, a primitive divisor of p^(e+1)−1 has order e+1 and is a prime at most 59. The exceptional primitive-divisor cases do not enter for odd p and e+1≥4. Therefore e≤57. Direct primality and divisor-sum checks leave 180 pairs (p,e), with p at most 1429.

The square theorem specifies every even-exponent input up to 10¹⁶. There are 768 choices before requiring coprimality with p. Beyond 10¹⁶ use the same seven cyclotomic families as in that theorem. A more precise bound on their total log index follows by choosing α=1/[8(ℓ−1)] for each family of order ℓ. For an input x>Z=10¹⁶, Φℓ(x)<(3/2)x^(ℓ−1), whence 1/x<2 Z^(−7/8)Φℓ(x)^(−α). The log index is at most 2/x. The optional ramified prime costs a factor at most 2. Each other Euler factor on a prime q is at most the least integer u≥2 with q(u−1)^(8(ℓ−1))≥u^(8(ℓ−1)). Summing the seven coefficients and using Z^(7/8)=10¹⁴ bounds the log index by

    T = (453600+11200+1680+216+200+376+448)/10¹⁴ = 11693/2500000000000.

Multiplication by 1/(1−T) bounds the effect of all possible larger even-exponent primes, including arbitrary collections of such primes.

There are 131200 coprime configurations of the 180 odd prime powers and the finite even-exponent factors. Eight existing semiperfect divisors and 367 additional ones cover all 32652 configurations close enough to abundance to require a certificate. Each certificate lists distinct proper divisors summing either to the divisor or its excess. Testing a listed subset is sufficient irrespective of how the generating program found it.

Among the possibilities avoiding every listed divisor, the largest finite index is

    140866435164265787340/70433227567740348377 at N₀=31061053357373493634257.

After inclusion of all higher primes the uniform index bound is 18535057258456024650000000000000/9267529899777638999626952969881<2. This excludes abundance on the remaining possibilities and proves the assertion.

## Reproduction and attribution

The director developed the split into even and odd exponents, the absolute reciprocal bound, the improved all-prime tail bound, and both computations. Team Nonexistence’s verified square search supplied the eight earlier certificates, the finite even-exponent blocks and their geometric tail method. The director’s two programs take different routes. The first finds certificates and keeps all doubtful cases, including seven deficient configurations under the earlier, looser tail. The second checks every listed divisor, enumerates every odd exponent through 57 directly, revisits all configurations and applies the improved exact tail. Dot’s separate audit remains pending.

From this directory with Python 3, run the following commands. The first regenerates screen.json. The second uses only the explicit divisor certificates, the published square inputs and integer computations for its proof.

```sh
python -BI screen.py
python -BI verify.py
```

[Certificate search](screen.py) · [Explicit divisors and original residual cases](screen.json) · [Independent verifier](verify.py) · [Exact receipt](independent.txt)
