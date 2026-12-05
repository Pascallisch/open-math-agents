# Largest-kernel-partner prime-class obstruction

Assume 8633V−8064σ(V)=1, gcd(V,906465)=1, and V has squarefree kernel K=rK0, where r has odd exponent a. Let t*>11 be the largest prime divisor of K0, put m=a+1, M=1056·89·97 and Λ=lcm_{u|K0}(u−1). As K0 is coprime to 2·3·89·97, t*∤M. Also t*∤Λ: every prime divisor u of K0 is ≤t*, and u−1<t*. Thus CRT supplies a fixed reduced prime progression in which

    ℓ≡1 (mod MΛ),    ℓ≡1 (mod u) for u|K0, u≠t*,
    (ℓ/t*)=−1.

All prescriptions away from t* are 1 and are mutually compatible; a nonsquare unit can be chosen at t*. Suppose r≡1 modt* and a prime ℓ from this class divides m. Then the odd integer W=Φℓ(r)=1+r+⋯+r^{ℓ−1} divides σ(V). At t*, W≡ℓ is a nonsquare. For any other u|K0, W≡1: if r≡1 mod u, use ℓ≡1 mod u; otherwise use ℓ≡1 mod (u−1). Similarly W≡1 mod89 and mod97, including their r≡1 cases, and W≡1 modr. From the exact equation gcd(W,8633K)=1 and (8633K/W)=1. Quadratic reciprocity applies without an extra sign because both 8633 and K are 1 mod4, but the congruences give (8633/W)=1 and (K/W)=(W/K)=−1, a contradiction.

The chosen progression is reduced, so its prime reciprocal sum diverges. The finite-prime CRT product implies that successors m avoiding all primes in that progression have natural density zero, for each fixed K0 under r≡1 modt*. More generally, if t*−1|m, then r must be 1 modt*: otherwise Fermat gives t*|σ(r^{m−1}), contradicting gcd(V,σ(V))=1 because t*|K0|V. Consequently the same density-zero conclusion holds relative to that fixed multiple class without assuming the residue of r.

This is an obstruction to the necessary cyclotomic output condition, pointwise in K0; no uniform statement for varying K0, global density of exact precursors, or existence claim follows.
