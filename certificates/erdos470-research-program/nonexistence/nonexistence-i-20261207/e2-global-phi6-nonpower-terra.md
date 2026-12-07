# Global nonpower constraints for the deficiency-three Φ₆ factor

7 December 2026. Independent continuation of the director's assignment-I-minus analysis and the twelve-Wieferich synthesis. The director supplied the earlier assignment reduction and many-Wieferich count; their audit and hypotheses are in `e2-two-support-director-closure-terra.md`. This note uses the actual global identity σ(z²)=2z²−3, not finite output data alone. Independent review pending.

In the remaining lane n=s+1=12t, x=2^(n/3)=16^t, z=2^n+1, and B=x²−x+1 divides z. The earlier proof gives gcd(B,z/B)=1; every r|B is 1 mod24; and 3∤σ(z²) forces ν_r(B)≠1 mod3. In fact the full deficiency-three signature table narrows

    ν_r(B) ≡ 0,2,9,11 (mod 12) for every r|B.             (1)

The following two global exclusions are elementary and work for every t≥1:

* B is not a square: (x−1)² < x²−x+1 < x².
* B is not a cube. If t≡1 or 2 mod3, x≡7 or 4 mod9 respectively and B≡7 or 4 mod9, whereas cubes are 0,1,8 mod9. If 3|t, x=u³ with u=2^(4t/3)≥16, and (u²−1)³<u⁶−u³+1<u⁶, so B lies between consecutive cubes.

The nonsquare conclusion and (1) force a prime R|B with ν_R(B)≡9 or 11 mod12; in particular R⁹|B. The noncube conclusion and ν_r(B)≠1 mod3 force a (possibly the same) prime P|B with ν_P(B)≡2 mod3, hence ν_P(B)≡2 or 11 mod12. Thus the physical deficiency-three prime-square requirement occurs inside B itself. The two primes need not be distinct: exponent 11 mod12 can satisfy both conditions. These eliminate the entire all-even or all-3-divisible B-valuation patterns; neither assertion follows from the finite count of Wieferich primes alone.

If t≢0 mod3, the mod9 proof also forces some P above to be 4 or 7 mod9, equivalently P≡49 or25 mod72 since P≡1 mod24. Cube contributions of the other prime powers are 1 mod9. No such extra residue claim is made for 3|t.

For the prime R with odd valuation at least 9, LTE gives the exact identity

    ν_R(B)=ν_R(2^(R−1)−1)+ν_R(n).                        (2)

In particular, if n is squarefree outside 2 and 3 then ν_R(n)≤1, and R is a base-2 Wieferich prime of order at least 8: R⁸|2^(R−1)−1. If n is cube-free outside 2 and 3, the order is at least 7. Without these extra hypotheses the two terms in (2) may both contribute, so neither the ninth-order condition nor R⁸|n is forced separately.

## Optional published strengthening

B is not any perfect power. If B=y^k, k≥2, choose a prime divisor q of k and put X=x−1=16^t−1>1. Then

    (X³−1)/(X−1)=X²+X+1=B

is a qth power. Bennett and Levin, [*The Nagell–Ljunggren equation via Runge's method*](https://arxiv.org/pdf/1312.4037), Proposition 1 and the exception list (NL), pp. 1–2, imply that any exponent-3 instance is among their listed exceptions; the sole positive X there is 18. But X+1 is a power of 2, so X≠18. Hence gcd{ν_r(B):r|B}=1, and B has at least two distinct prime factors because every exponent is at least 2. This uses the cited external theorem; the square and cube exclusions above do not.

These results apply only to the specified I-minus D=3 singleton branch. They do not establish a bound on n or a contradiction to the existence of the relevant Wieferich primes.
