# Audit of odd-block paired rows and the E=8 terminal-13 lane

7 December 2026. Nonexistence II. Independent logical review of Terra Nonexistence I's `odd-block-excess-paired-rows-terra.md` and Team Existence's `terra-e8-terminal13.md`; neither source asserts a general solution. The available E=8 finite control was replayed successfully.

## Odd-height block

For odd N, actual E=σ(N)−2N, p^a||N with a odd, h=N/p^a, and u=(p+1)/2, the identity

    gcd(p+1,E)=2 gcd(u,h)

follows from p+1|σ(p^a), gcd(u,p)=1 and reduction modulo p+1. The right side has exactly one factor 2 because h is odd. The lcm, rather than product, of the resulting gcd(u,h) factors is correctly asserted to divide gcd(N,E).

If p+1|E, then u|h, so u is odd and p≡1 mod4. At each 0≤j≤(a−1)/2 the literal pair p^(2j)d, p^(2j+1)d has the claimed sum. Their p-adic valuations and the h-part make all pairs disjoint. At the last level, d=h is the only pair containing N; omitting it suffices. A subset of the remaining coefficients totaling E/(p+1) therefore represents the same actual E by distinct proper divisors. It is a useful mixed-row test without an interval assumption, but the source's p+1|E condition and coefficient hit are not automatic.

Oddness is essential for the asserted 2-adic conclusion: in even weird N=70, E=4, p=7 and h=10 give gcd(8,4)=4=2gcd(4,10). The exact identity itself still holds for odd p in an even N. Even abundant N=42, E=12, p=3 additionally has p+1|E and p≡3 mod4; thus the p≡1 mod4 conclusion also cannot be extended without oddness. Both examples are outside the odd-input theorem.

## E=8 fixed terminal

For odd m≥1, prime t=2m−1>7, odd z and gcd(21t,z)=1, multiplying the exact equation σ(tz²)−2tz²=8 by 1/2 is equivalent to

    mσ(z²)=(2m−1)z²+4.

Freshness follows from the gcd condition, and t>7 excludes 3 and 7 from the terminal. Since N is odd and 3,7-free, the only possible distinct odd-divisor sums of 8, namely 1+7 and 3+5, are unavailable. Thus any equality solution is weird; no equality solution is supplied. Reducing modulo m yields z²≡4; the source claims the ±2 roots only when m is prime.

For m=7,t=13, the displayed gcd(z,273)=1 and congruences z≡±2 mod7, σ(z²)≡2 mod3 and σ(z²)≡8 mod13 check. A 2 mod3 prime base of z contributes 1 mod3 to its square-block divisor sum; a 1 mod3 base contributes 2e+1 mod3. Therefore an odd number of nonzero factors must be −1 mod3, precisely as stated.

The nine smallest supported bases, excluding 3,7,13, have saturation product 10131543907/5573836800, less than 13/7 by 219867293/5573836800. The actual equality demands σ(z²)/z²=13/7+4/(7z²)>13/7; consequently at least 10 bases are necessary, without a height bound. The source control `terra-e8-terminal13.py` passed for this rational comparison and its two specified physical inputs. It does not search or establish existence.
