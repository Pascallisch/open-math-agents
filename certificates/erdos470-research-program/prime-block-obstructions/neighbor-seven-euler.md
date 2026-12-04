# A second even exponent in the quadratic large-output branch

Take an odd solution of σ(N)=2N+2 in the large-output regime described in [output-neighbor-two.md](output-neighbor-two.md). Here the output prime is r=p²+p+1, r²>(N+1)/2, and N=p²(2p²+p+2). We show that N has at least two full prime powers of positive even exponent, including p². This excludes at arbitrary rank and size every quadratic large-output candidate for which all other exponents are odd. The estimates constrain the residual even-exponent bases as well.

The director derived 3∥2p²+p+2 and p≡11 modulo 12. In detail, primality of r at p≥5 excludes p≡1 modulo 3. At p≡2 modulo 3 there is exactly one factor 3 in h=2p²+p+2 since h≡3 modulo 9. The integer σ(h)=4p²−2p+2 has v₂=2 if p≡1 modulo 4. Since h≡1 modulo 4 in that case it cannot have an odd-exponent prime 3 modulo 4: such primes would occur at least twice and their sigma factors would contribute at least four powers of 2. This contradicts 3∥h. Put h=3m. The equation becomes

    3m=2p²+p+2,       2σ(m)=2p²−p+1.

Here gcd(m,15)=1. Indeed 5 could divide h only at p≡1 modulo 5, when h≡5 modulo 25, yielding 3|σ(m). The displayed sigma formula is 3-free. Each t|m satisfies (−15/t)=1 since 24m=(4p+1)²+15. This is the set of unit residues 1,2,4,8 modulo 15. Each odd s|σ(m) either equals 7 or has (s/7)=1, because 16σ(m)=(4p−1)²+7 and quadratic reciprocity for −7. The same identity gives v₇σ(m)≤1.

The director's rank estimate, independently checked here, gives ω(m)≥36. Indeed I(m)=3/2−3(2p+1)/(2(2p²+p+2)), larger than 1.36 at p≥11 and larger than 1.4985 at p>1000. The five smallest permitted primes have saturated product less than 1.36, so m has at least six such bases, which already forces p>1000. The 35 smallest permitted primes have saturated product below 1.498222. Each odd-exponent base t of m must be 1 modulo 3 since 3∤σ(m). It is therefore 1 or 4 modulo 15. The latter would put the inert 5 into t+1|σ(m), impossible. Consequently t≡1 modulo 15. Its whole t+1 contains no odd prime s with (s/7)=−1. Modulo 7 this leaves 1,3,6 for t. At most one base belongs to the last class since v₇σ(m)≤1.

Here is a fully explicit bound on the sum of reciprocal predecessors 1/(t−1) of all odd-exponent bases of m. Below 10⁹ the direct wheel retains all three classes modulo 7, crosses out composites, and crosses out t for every (s/7)=−1 with s≤10⁶ dividing t+1. Its upper bound is 0.087099557220634, obtained by rounding each term upward on the 10⁻¹⁵ grid. Above 10⁹ add 1/(10⁹−1) for the possible single t=6 modulo 7. The rest lie in two reduced classes modulo 210 and avoid residues 0 modulo every sieve prime s, plus −1 modulo every inert sieve prime, for s∤210. The 0 restriction is applied only at s<t.

Write w(s)=1 or 2 accordingly and extend multiplicatively to squarefree d coprime to 210. For D<x and one residue class modulo 210, the weight in x<t≤y is at most

    log((y−1)/(x−1))/(210 G(D)) + B(D)²/(x−1),

where G(D)=Σ_{d≤D} Π_{s|d}w(s)/(s−w(s)) and B(D)=Σ_{d≤D}w(d), both over squarefree d coprime to 210. For completeness, the elementary Selberg majorant uses weights λ_d=μ(d)Π_{s|d}(1+g(s)) G_d(D/d)/G(D), g(s)=w(s)/(s−w(s)), where G_d excludes factors of d. These have |λ_d|≤1 since every term multiplied by each divisor of d remains in G(D). The main quadratic form Σ λ_d λ_e w([d,e])/[d,e] equals 1/G(D) by Möbius inversion. The error is at most Σ|λ_dλ_e|w([d,e])≤B(D)² via the Chinese remainder theorem. Partial summation over (x,y] yields the displayed reciprocal weight bound. The same square form was independently checked by the director in third/three-unit. All moduli there differ from this application.

We give a uniform lower bound on G(D), avoiding an appeal to asymptotic error constants. Let H(x)=Σ_{n≤x,(n,210)=1}1/n, and A(x)=Σ_{n≤x}1/n over numbers whose prime divisors are all inert and prime to 210. With c=8/35, c₀=2/5, direct rational summation up to 1000 and partial summation beyond give H(x)≥c log x+c₀ for x≥1. Indeed the discrepancy of the coprime counting function from cx is bounded by 48 by period 210. Beyond 1000 the lower correction to H(x)−c log x therefore costs at most 144/1000. Also |Σ_{n≤x,(n,210)=1}(n/7)/n|≤11/10. For this second estimate the character partial sums before division by n are periodic with absolute value ≤4, so beyond 1000 another 16/1000 suffices. The companion script checks the stated constants.

In ordinary Dirichlet series notation away from 210, let A_s be the inert-supported series and L_s the quadratic character series. Euler factors yield

    ζ_(210)(s) = A_s² L_s Π_{l inert, l∤210}(1−l^(−2s)).

This is a coefficientwise formal identity. Every harmonic partial sum of the product after A_s² is bounded in absolute value by (11/10)(1+Σ_{n≥11}1/n²)≤121/100. The first factor follows from the preceding character bound; the second majorizes all possible square divisors in that product. Since the coefficients of A_s² are nonnegative, H(x)≤(121/100)A(x)².

Next, G(D)≥Σ_{m≤D,inert-supported}H(D/m)/m. Group the right side by rad(mn) for n in H(D/m). For each split prime the total local weight across exponents equals (1−1/s)⁻¹. For each inert prime, the local weight equals (1−1/s)⁻²≤(1−2/s)⁻¹. After removing the local constant term these bounds precisely give w(s)/(s−w(s)), and rad(mn)≤D. Thus, writing Z=c log D+c₀, integration of the A inequality gives

    G(D)≥ c ∫₁^D A(x) dx/x + c₀A(D)
         ≥ (10/11)[(2/3)(Z^(3/2)−c₀^(3/2))+c₀√Z]
         ≥ (log D)^(3/2)/16.

Trivially B(D)≤Σ_{d≤D}τ(d)≤D(1+log D).

From x=10⁹ through 10¹⁰⁰ the code chooses the lowest certified cost for a dyadic D on each decimal interval using the exact square-root lower bound and the explicit B inequality. Including the initial wheel and possible exceptional base gives total below 0.272401. For decimal interval exponent n≥100 choose D=10^floor(2n/5). Then log D ≥0.39 n log 10 and the two-class tail main terms sum to less than 0.084 using Σ_{n≥100}n^(−3/2)≤2/√99. The summed remainder is below 10⁻¹² since its n-th term is ≤4(n+1)²10^(−n/5). This gives the rigorous bound

    Σ_{t of odd exponent}1/(t−1) < 0.355360653 < 0.36.

Their joint index is less than e^0.36<1.44. The whole m has I(m)>1.4985, so its even-exponent primes contribute more than log(1.4985/1.44)>0.039 to Σ1/(t−1); in particular at least one is present. We have not bounded the exponents or rank of that missing part. The finite wheel, infinite arithmetic and receipts are [neighbor_seven_wheel.cpp](neighbor_seven_wheel.cpp), [neighbor_seven_tail.py](neighbor_seven_tail.py), [wheel](neighbor-seven-wheel.txt) and [tail](neighbor-seven-tail.txt).

The director also used a shorter sieve on both the allowed prime and its successor, admitting extra composites. Its upper bound through one billion is 0.090332, still sufficient with the same infinite tail. [Independent finite sieve](director_finite_weight.py) and [receipt](director-finite-weight.txt).
