# Independent local replay: larger squared exterior base

7 December 2026. The director supplied the two-arm strategy and his `actual-excess-directive/angular/order/check-square-and-singleton.py`. This independently replays only the orientation N=Vx^b z y² with fresh primes z<y. The earlier H_b proper-center/prime bounds and E∈{630,942} for a weird two-exterior-base input are inherited from Nonexistence I and the director, not reproved by the finite sieve below. No claim is made here about the smaller-square orientation or other exponent profiles.

Put H_b=Vx^b, A=σ(H_b), d=2H_b−A and T=2H_b/d. The earlier audit gives 1/2<frac(T)<3/5 and T<U=100088415978312721. Saturation of the two fresh prime blocks implies z<2U and

    y<T(z−1)/(z−T),      z−T>2/5.

Thus y<5U² and L=zy²<50U⁵. Let G_b=σ(x^b). Because G_b divides σ(H_b) and x^(b+1)−1, any exact target E gives G_b|2VL+xE. Exact arithmetic checks G_10>2V·50U⁵+942x. As G_b is increasing, no b≥10 can satisfy either target. For b=1,…,9 reduce 2H_b L≡−E mod A by g=gcd(2H_b,A), when g|E, to L=C+kM with M=A/g, 0≤C<M and k≥0. The cap leaves precisely (b,E)=(1,630),(1,942),(2,630); the b=2,E=942 case already fails g|E. A possible C=0 would only make the checked k=0 value an overcount.

For each live pair split at z≤floor(T)+Z. Beyond this near interval, z−T>Z, so y<2U²/Z and L<8U⁵/Z². The independent checker uses Z=2,000,000,000 for b=1 and Z=200,000 for b=2, distinct from the director's split. All endpoints are inclusive, and its exact integer far caps use (8U⁵−1)//Z².

For each prime ℓ≤317, the checker independently enumerates local y units and solves for z units in

    [d y²−A(y+1)]z ≡ A(y²+y+1)−E (mod ℓ).                 (1)

The local sets are necessary: the actual fresh primes y,z are >T>317. For a near z, its residue must be in the resulting set. For far indices k the checker also enforces y²z≡C+kM mod ℓ. When ℓ∤M this gives a k residue; when ℓ|M the code tests y²z≡C directly, never inverting M. Slope-zero cases in (1) are handled as either no z or every z. A small exact NumPy wheel and further residue masks enumerate the finite ranges; no local solvability condition is treated as sufficient for a prime or actual solution.

The independent output is:

    b=1 E=630: 2,000,000,000 near integers, 0 modular survivors;
                 8,207,309 far indices, 0 modular survivors.
    b=1 E=942: 2,000,000,000 near integers, 0 modular survivors;
                 8,207,309 far indices, 0 modular survivors.
    b=2 E=630: 200,000 near integers, 0 modular survivors;
                 195 far indices, 0 modular survivors.

The checker also plants a formal pair of integers congruent to 1 modulo every sieve prime, constructs its own exact target and cofactor index, and verifies that every near and far local filter retains it in all three height settings. This is a filter-completeness control, not a physical prime-pair construction. Because all necessary-filter survivor sets are empty, no discriminant or primality check of individual near survivors is needed in this replay.

Consequently, conditional on the inherited weird-input reductions, no odd weird multiple of this fixed H has exactly two exterior prime bases in the orientation z¹y² with z<y. The result is a finite exact exclusion for this fixed prefix, not a general Erdős 470 solution. `large-square-modular-independent.py` and its `.out` preserve the independent replay.
