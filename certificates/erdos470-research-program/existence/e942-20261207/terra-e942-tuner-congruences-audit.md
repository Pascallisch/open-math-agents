# Audit of the director's simultaneous k−19 and residual congruences

Internal independent audit, 2026-12-07. This is a specialization of the existing R376 finite-difference machinery, not a rediscovery and not an E942 witness or Dot approval.

Retain the established constants G=317⁴·631, r=953, a=104 sigma(G)sigma(r²), b=105Gr², gcd(a,b)=1, 157∤ab, gcd(b,176)=gcd(a+19,b)=1. Given M, set J=lcm(M,19ab,157). Choose unit local classes for genuine primes t,s and for the prime tuner successor l= z mod J, so that

    bt−a(t+1)z = 19 (mod J),
    19(s+1) = bt−157 (mod J).

At every prime-power factor of a or b, take z=1, t=(19+a)/(b−a), s=(bt−176)/19. Denominators are units, including modulo powers of 2. At primes of a the numerator t is a unit and s=−157/19; at primes of b, gcd(a+19,b)=1 and s=−176/19. At 19 take s=1, t=195/b, z=(bt−19)/(a(t+1)); modulo 19 these give (t,s,z)=(13,1,9). At every remaining odd prime ell, ell>=11 and a,b,19 are units: avoid t=0,−1,19/b,176/b and solve by the displayed formulas for s,z. At 157 also require t+1 nonzero; s+1=bt/19 mod 157 is automatically nonzero. These are unit classes and lift to the required prime powers. At primes of b, t+1=−19/a and s+1=−157/19 are units. CRT and Dirichlet therefore supply arbitrarily large genuine t,s,l; impose s=1 mod t separately and select s above all earlier fixed divisor sums.

Choose a new prime u=1 mod J above t,s and the earlier output product, then l=z mod J greater than all fixed input and filter primes. Put U0=u^(l−1), so U0=1 and sigma(U0)=z mod J. The prime-successor order argument excludes every earlier input/filter prime from sigma(U0), while u cannot divide earlier outputs. Choose u large enough that adding even its saturated index preserves strict deficiency of the fixed 315G r² t s prefix.

Choose the neutral R376 finite-difference shell W after U0, with d=1 mod J larger than all fixed inputs, bases v=1 mod J and v=−1 mod d, and exponent d−1. Then W=sigma(W)=1 mod J; the common successor and the −1 mod d class rule out cross-padding output divisibility without ordering assumptions. The existing translated finite-difference and dense-shell arguments give strict primitivity and semiperfection at the actual E, with E tending to infinity. Both project gcd filters hold.

For V=t U0 W, Q=G r² V s, define k=bV−a sigma(V) and F=104 sigma(Q)−105Q−157. The exact identity

    F=bV−157−k(s+1)

shows that the two tuned equations give k−19=F=0 mod M. Strict primitivity of N=315Q, on deleting the singleton s, gives k>0. Eventually E(N)=942+6F>942, hence F>0. Since 105Q=bVs, this yields

    0 < F/(105Q) < 1/s,   0 < k/(bV) < 1/(s+1).

The R376 window gives F/(bVs)->0 as the shell scale grows, and bV->infinity, so the exact identity also gives k/(bV)->1/(s+1). Therefore k−19 and F both tend to +infinity; selecting s sufficiently large before the shell makes their indicated relative magnitudes arbitrarily small. These are exact congruence controls, not an equality k=19 or F=0.
