# Moving singleton and two fixed marks at exact defect κ

Internal derivation, 2026-12-07; no independent replay of the cited S-unit proof or Dot approval is claimed. This gives necessary conditions, not an all-rank exclusion.

Assume an actual solution 104 sigma(Q)=105Q+157 has Q=Hs, s a prime not dividing H, 317⁴ and 953² exactly dividing H, and positive preceding defect

    κ=105H−104 sigma(H).

Then κ(s+1)=105H−157 and the raw single-mark gap of s is κ+157. In particular

    105Q=s[κ(s+1)+157],

so for fixed κ, Q is asymptotic to κs²/105 as s grows.

For p in {317,953}, write H=p^e R with e=4 or 2 respectively, and set

    A_p=104p sigma(R), B_p=105(p−1)R, D_p=A_p−B_p.

The raw gap at that fixed mark in the *full* Q is exactly

    K_p=D_p s+A_p=D_p(s+1)+B_p.

Multiplying D_p by S_p=sigma(p^e) and using the actual defect gives the exact cofactor equation

    S_p D_p=105R−pκ.

For κ=1 or 19, R contains the other marked block and the fixed 631, so the right side is strictly positive. Thus D_p is a positive integer and K_p>s. The explicit factors are

    S_317=10129994941=11·311·2961121,
    S_953=909163=181·5023.

In particular each same cofactor R must satisfy 105R=pκ mod S_p. These congruences are compatible and are not themselves a global obstruction.

The existing fixed-two-mark theorem in moving-single-gap-ratio.md applies directly to the *fixed* bases 317 and 953, with unrestricted other rank and heights. For every fixed finite prime set S and every ε>0 its ineffective constants give

    [K_317 K_953]_(S-complement) ≫ s^(1−ε),
    [K_317 K_953/gcd(K_317,K_953)^2]_(S-complement) ≫ s^(5/9−ε),

where the exponent loss absorbs the conversion from Q to s. Thus the unequal-valuation part of these two explicitly related affine gaps must have genuinely large prime-power content outside every fixed finite set. This transfers the nonlocal result to a moving-terminal κ=1 or κ=19 candidate, but does not contradict it or make its constants effective. Applying the two-fixed-mark theorem with the second mark itself set to moving s is not justified: its constants depend on the marked primes, and the known uniform moving-mark losses are too large in the regime Q≈s².
