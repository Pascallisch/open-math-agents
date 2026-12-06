# Audit: scaled terminal slabs

Fix a prime ℓ and integers t,s,a with s≠0. For unit variables put

    F(x)=t∏x_i^{e_i}−s∏(1+x_i+⋯+x_i^{e_i})−a,
    b=min_i v_ℓ(e_i), c=v_ℓ(s), d=min(b,c),
    u=1 for odd ℓ, and u=2 for ℓ=2.

On a unit cell x_i=x_{i,0}+ℓ^u z_i, every partial derivative of F is divisible by ℓ^d. The product-power term has

    v_ℓ binom(e_i,k) ≥ v_ℓ(e_i)−v_ℓ(k),
    u(k−1)−v_ℓ(k)≥1  (k≥2).

Mixed higher terms have the same or greater divisibility; the divisor-sum product is multiplied by s and all its degree-at-least-two terms contain ℓ^{c+2u}. Therefore F−F(x₀) is divisible by ℓ^{d+u}, and after this scaling its reduction modulo ℓ is linear with gradient (∂F/∂x_i)(x₀)/ℓ^d. Thus F(x₀)≡0 mod ℓ^{d+u} is necessary for a solution in the cell. If a scaled partial is nonzero, solving the affine equation mod ℓ and applying Hensel gives a unit ℓ-adic solution; if all vanish and F(x₀)/ℓ^{d+u} is a unit, there is no solution one level higher. A finite collection of local unit solutions can be approximated simultaneously by distinct fresh primes to any prescribed finite precision via CRT and Dirichlet; this is not an exact global Diophantine solution.

## High coefficient valuation

Assume ℓ∤ta and c≥b+u. A scaled partial at an index with v_ℓ(e_i)=b is a unit. For odd ℓ, the equation reduces modulo ℓ^{b+1} to the power-image condition

    (a/t)^((ℓ−1)/g)≡1 mod ℓ^{b+1},
    g=gcd(ℓ−1,e_1,…,e_r),

because the image subgroup has order (ℓ−1)/g. For ℓ=2 and b≥1 the even powers are all 1 modulo 2^{b+2}, giving a/t≡1 mod 2^{b+2}; when b=0 an odd exponent makes the power map surjective and there is no obstruction.

## Two-adic borderline cases

Let ℓ=2 and t,a be odd. If c=b+1 and b≥1, all e_i are even, every σ-factor is odd, and the exact criterion is t−a≡s mod 2^{b+2}; an index of minimal exponent valuation gives a unit scaled partial. If c=1,b=0, at least one exponent is odd, so the σ-product is even; choosing the mod-4 sign of the exponent product solves the congruence and a unit partial lifts it.

If b=c=0 and at least two exponents are odd, every mod-4 solution has a unit partial at an odd exponent. With exactly one odd exponent e, the parity of its partial is 1−(e+1)/2: it is a unit when e≡3 mod 4 and zero when e≡1 mod 4; all other partials are then zero. In the latter singular case, a mod-4 solution exists exactly when t−a≡2 mod 4. This is only a necessary first test at higher precision; the singular slab need not lift automatically.

## A singleton and a second free block

Suppose one exponent is 1 and a second is b≥1. Freeze all other inputs as units. With their product factors denoted R₀ and W₀, set A=tR₀ and B=sW₀. The equation in two free unit inputs x,y becomes

    x[Ay^b−B(1+y+⋯+y^b)] = a+B(1+y+⋯+y^b).

For an odd ℓ∤ta with ℓ>2b+1, A,a are units. If B=0 every unit y works. Otherwise the coefficient of x is a nonzero polynomial of degree at most b with nonzero constant −B, and the right side is a nonzero polynomial of degree b with leading coefficient B. They have at most 2b roots in total, leaving at least one unit y for which the resulting x is a unit. The coefficient of x is then a unit, so the solution lifts with all other variables fixed. In particular two singleton blocks eliminate these odd local obstructions for every ℓ≥5 away from ta.

If b is odd, there is a stronger direct construction for every modulus M coprime to ta, including powers of 2: take y≡−1 mod M, so its divisor sum vanishes and y^b≡−1; then take x≡−a/A mod M. Both are units and the x-derivative is −A, a unit. CRT and Dirichlet produce distinct fresh prime inputs satisfying any such fixed finite congruence, not an exact integer solution.

The singular two-adic warning above is real: with t=3,s=1,a=5 and sole exponent e=5, direct evaluation on all odd residues x mod 16 gives F(x)≡−8 mod 16. Thus every odd input passes the mod-8 congruence but none lifts to mod 16.

## Exact dyadic criterion: one singleton, other heights even

Assume t,a,s odd, exactly one singleton input x, at least one other input, and every other exponent even. Let b≥1 be the minimum v₂(e_i) among the other exponents. For arbitrary odd 2-adic choices of those inputs, write R₀ for their power product and W₀ for their divisor-sum product. Since every exponent is divisible by 2^b,

    R₀≡1 mod 2^(b+2),       W₀≡1 mod 2^b.

Indeed σ(y^e)−1=yσ(y^{e−1}) and, for even e, LTE gives v₂[σ(y^e)−1]=v₂(y+1)+v₂(e)−1. Both lifts of W₀ modulo 2^(b+1) are attainable: set all other inputs to −1, except a minimum-b input, which can be set to 1 or −1.

The equation becomes Cx=D with C=tR₀−sW₀ and D=a+sW₀. The minimum attainable valuation of C is

    m=min(v₂(t−s),b),

where v₂(0)=∞. If v₂(t−s)<b every choice attains it; otherwise the two possible W₀ lifts include one attaining b. A unit solution x exists exactly when

    v₂(t+a)>m.

For sufficiency choose a realization of v₂(C)=m; then C+D=tR₀+a has valuation greater than m, so D/C is a 2-adic unit. For necessity, a unit solution requires C,D to have equal valuation, including the simultaneous-zero case; their sum must have strictly larger valuation. Since every possible v₂(C) is at least m and R₀≡1 mod 2^(b+2), this forces v₂(t+a)>m. The criterion is exact for the 2-adic unit problem. Finite-precision prime realizations can then be arranged by CRT and Dirichlet, but no exact prime solution over the integers follows.
