# Audit: fixed tame classes and capped block valuations

Fix exponent heights e_i and modulus p^M, with M≥3 at p=2, and require every input base to be a p-unit. For odd p, choose its Teichmüller class and write the base as ω_i(1+p)^{x_i} with x_i∈Z/p^{M−1}. At 2 choose its sign modulo 4 and write it as ±5^{x_i}, x_i∈Z/2^{M−2}. Let m_i=e_i+1 and k_i=v_p(m_i).

For odd p, tame order 1 gives the fixed capped divisor-sum valuation min(M,k_i); tame order not dividing m_i gives zero. If tame order is greater than one and divides m_i, LTE gives the variable capped value min(M,1+k_i+v_p(x_i)). At 2 an even e_i gives zero, while odd e_i gives the fixed value min(M,k_i) in the positive sign class and the same variable expression in the negative sign class. The variable formula includes x_i=0 by the convention v_p(0)=∞.

For an uncapped variable value f_i<M, the permitted x_i form an exact valuation shell v_p(x_i)=f_i−1−k_i, if that level is within the finite exponent ring. The capped value f_i=M gives the ball v_p(x_i)≥max(0,M−1−k_i). Fixed-valuation cases give the full additive exponent ball, or are inconsistent if the prescribed f_i differs. Multiplication by e_i maps each ball or shell to one ball or shell with level shifted by v_p(e_i); if that level reaches I=M−1 for odd p or I=M−2 for 2, it collapses to {0}, the I-ball. This collapse must not be mistaken for an empty preimage.

To combine blocks, factor out the tame product and add the e_i x_i in Z/p^I. The minimal surviving level determines the Minkowski sum. A ball at that level yields the full ball. If only shells occur at that level, at odd p one shell gives a shell and two or more give the full ball; at p=2 an odd number gives the shell and an even number the next-level ball. Higher-level terms do not change the result. This includes level I, where the next ball is {0}. Thus the target product residue and all capped block valuations have an exact finite local membership test.

For any finite set of prime-power moduli and any locally accepted choices, CRT combines the unit residue classes for each base; Dirichlet then supplies arbitrarily large distinct fresh primes in those classes. This realizes the specified product residues and capped valuations only. It does not determine the full residue of σ(R), enforce an exact equation involving it, or prove a global terminal solution.

## Lifting with fixed true block valuations

For the exact local equation F=tR−sσ(R)−c, assume t,c are p-units and fix unit input base values together with their true finite f_j=v_p(σ(q_j^{e_j})). Choose a movable i with λ=v_p(e_i) and α=v_p(s)+∑_{j≠i}f_j>λ. If f_i is fixed by its tame class, take j_i=1 for odd p and 2 at p=2. Otherwise take j_i=f_i−v_p(e_i+1)+1 at odd p and f_i−v₂(e_i+1)+2 at 2. The residue class modulo p^{j_i} preserves f_i.

For two values x,y in that class, LTE gives v_p(x^{e_i}−y^{e_i})=v_p(x−y)+λ; at 2 the chosen class is modulo 4. The difference of the divisor-sum polynomials is divisible by x−y and its coefficient from all other blocks has valuation α>λ. Hence

    v_p(F(x)−F(y))=v_p(x−y)+λ.

Digit lifting is therefore exact: the cell contains a p-adic root if and only if F(base)≡0 mod p^{j_i+λ}. At m=j_i+λ, normally α+f_i≥m and the sσ-product vanishes, reducing existence with the specified profile to the preceding input-product membership test. The only exception is p=2, fixed f_i=0 and α=λ+1; there sσ(R)≡2^{λ+1} mod 2^{λ+2}, so this constant translation must be included. When a true f_j≥m, the capped test at precision m is interpreted together with the consistency of that true finite profile; suitable higher digits realize it. The argument proves local p-adic lifting, not a simultaneous global prime equation.

If t is nonzero but not a p-unit, put τ=v_p(t) and replace λ throughout by τ+v_p(e_i). The same LTE comparison and digit lifting apply. At the resulting precision m, reduce tR≡c+η mod p^m, require p^τ|(c+η), and divide by p^τ before applying the unit-product test; the quotient must be a unit. The sole dyadic constant-translation exception remains η=2^{λ+1}. In the E=2 equation at p=2, τ=1; an odd-height movable index has v₂(e_i)=0, so at least two output valuations from the other blocks make it dominant.

## A conditional E=2 parity consequence

For odd N with E=2, suppose an odd number m≥3 of odd-height bases are negative in the sign decomposition modulo 4. Put d=min(v₂(q+1)−2) over them. Assume all principal-log contributions e_i x_i outside this negative odd-height set have level at least d+1. An odd number of the negative blocks attaining d would make the principal-log sum have valuation d, hence v₂(N+1)=d+2. But every negative odd-height block contributes at least d+2 to v₂σ(N), so σ(N)=2(N+1) would require simultaneously v₂σ(N)≥m(d+2)>d+3 and v₂σ(N)=d+3. Therefore the number attaining d must be even. This conclusion is conditional on the stated higher-level assumption and does not apply to arbitrary E=2 factorizations.

## Two positive-sign odd blocks at E=2

Suppose exactly two exponents a,b are odd, both 1 mod 4, and their bases are 1 mod 4. Fix the signs ε_i=±1 mod 4 of all even-height bases, and write

    x_i=ε_i(1+z_i)/(1−z_i),       z_i=2w_i∈2Z₂.

After clearing the odd denominators in σ(N)=2(N+1) and dividing by 4, the right side is the even-total-degree part of ∏(1+z_i)^{e_i}, with constant 1. The other side is a product of even polynomials: for a positive-sign block use ∑_k binom(e_i+1,2k+1)z_i^{2k}, divided by 2 for each of the two odd-height blocks; for a negative-sign even-height block use ∑_k binom(e_i+1,2k)z_i^{2k}. Its constant is

    C=((a+1)(b+1)/4)∏_{even e_i, ε_i=+1}(e_i+1).

The left-minus-right discrepancy Q is integral and, after z_i=2w_i, satisfies

    Q(2w)≡1−C+4w_a w_b mod 8.

For even e_i the square coefficient on each side is e_i/2 mod 2. For an odd e_i≡1 mod 4 both the even-part square coefficient and binom(e_i+1,3)/2 are even. All other degree-2 cross terms vanish mod 8 except the product of the two odd-height variables. Thus C≡1 mod 4 is necessary. It is also sufficient for a 2-adic unit root with these signs: Q(2w)/4 is integral, its mod-2 reduction is (1−C)/4+w_a w_b, and choosing w_a=1 and w_b=(1−C)/4 makes the derivative in w_b a unit. Hensel lifts with the remaining variables fixed.

The construction can take the first odd-height base 5 mod 8 and the second 1 or 5 mod 8 according as C≡1 or 5 mod 8. Other mod-8 cells may also solve the congruence; these are convenient nonsingular cells, not an exhaustive classification of all cells. The criterion is for the stated dyadic sign/profile problem, not an exact global prime factorization.

The remaining mod-8 cells also have an exact local criterion. Put F=Q(2w)/4 and c=(1−C)/4. Its mod-2 reduction is c+w_a w_b. If the two odd-block coordinates are not both even, every passing cell lifts simply while preserving all coordinate parities. If both are even, necessity gives C≡1 mod 8. Freeze all even-height coordinates exactly. The two-variable gradient has a unique even 2-adic critical point and invertible Hessian. After translation, its mod-2 quadratic part is xy, so the value differences on even displacements are exactly 4Z₂: set the displacement to (2,2v), divide by 4, and use the resulting v mod 2 with unit derivative. A root in this cell exists exactly when the critical value D is 0 mod 4.

The critical coordinates and the linear coefficients at the origin are even, so D≡F(0,0,w_even) mod 4. Setting both odd-block variables to zero, terms of degree at least four vanish modulo 4. Writing n_i=e_i/2 for the even-height blocks, each diagonal coefficient is −2n_i mod 4 and each even-even cross coefficient is 0 mod 4. Hence

    D≡c−2∑_{even blocks}n_i w_i²
      ≡c−2∑_{e_i≡2 (mod 4)}w_i  (mod 4).

This criterion is exact for each fixed choice of even-height 2-adic inputs and depends only on their mod-8 base cells. It remains a local criterion, not an exact integer or prime realization.

For exactly two odd-height blocks, the remaining sign patterns are also decided at the mod-8 cell level. Two negative signs give N≡1 mod 4, hence v₂σ(N)=2 from E=2, but their divisor sums contribute at least 4, impossible. With one positive and one negative sign, freeze all except the positive odd-height base. Its power-term valuation is 1, while the other odd block's output valuation is at least 2, so the R288 isometry lifts a prescribed mod-8 cell exactly when the equation holds mod 16. Put A=v₂σ(N). One has A=3 exactly when both odd heights are 1 mod 4 and the negative base is 3 mod 8; otherwise A≥4. Since the even blocks contribute 1 to N mod 8, the two odd bases must have product 3 mod 8 when A=3 and 7 mod 8 otherwise. Together with the both-positive criterion above, this decides all such cells locally.

With m≥3 odd-height blocks and no prescribed finer individual valuations, any one odd-height input is a dominant movable coordinate in its mod-8 cell: the power-side difference has valuation 1+v₂(x−y), while the other m−1 output factors contribute at least two factors of 2 to the σ-side coefficient. Hence the cell has a local root exactly when the E=2 equation holds mod 16, with all other inputs frozen. If A=v₂σ(N)=3, necessarily m=3 and every odd block contributes one, so all three bases are 1 mod 4; then N≡1 mod 4 and cannot meet the required N≡3 mod 8. In all other cases A≥4, and the mod-16 equation is exactly N≡7 mod 8. Conversely that residue forces a negative-sign odd block, making A≥m+1≥4. Thus the E=2 mod-8 unit-base cells with m≥3 are locally soluble exactly at N≡7 mod 8, without claiming preservation of finer valuation profiles.

## One odd height: two nonsingular regimes

Freeze all even-height unit inputs, writing U for their power product and S for their odd divisor-sum product. For the sole odd exponent a, set h=v₂(a+1) and

    F(x)=2Ux^a−S(1+x+⋯+x^a)+2.

If h=1, the divided difference of the geometric polynomial is odd for all odd x,y: modulo 2 it is its derivative at 1, namely (a+1)/2. Thus F is an isometry on the odd class and has a unique root. The mod-8 equation rules out the positive sign and x≡3 mod 8, so the root is 7 mod 8. Since F(−1)=2(1−U),

    v₂(x_root+1)=1+v₂(U−1)=v₂σ(N).

If h≥3, positive sign is impossible because its σ valuation is at least 3 while N≡1 mod 4 requires exactly 2. For x,y≡−1 mod 4, the geometric divided difference is congruent to P′_a(−1)=(a+1)/2≡0 mod 4. The 2Ux^a term therefore makes F an isometry with valuation shift 1 on that negative-sign class. Since U≡1 mod 8, F(−1) is divisible by 8, so there is exactly one root in the class; its mod-16 equation rules out x≡3 mod 8 and places it at 7 mod 8. Moreover

    v₂(x_root+1)=v₂(U−1),
    v₂σ(N)=h−1+v₂(U−1).

When U=1, use v₂(0)=∞: the unique local root is x=−1. These two regimes do not cover h=2 and do not assert that the 2-adic root is a positive prime.

## Frozen square cofactor: an exact finite-precision test

Let U>1 be an odd square, S=σ(U), δ=2U−S>0, and a≥3 odd. Set

    F(X)=2UX^a−S(1+⋯+X^a)+2,
    G=(X−1)F=δX^(a+1)−2UX^a+2X+S−2,
    A=δX−2U, B=2X+S−2,
    J=[((a+1)δX−2Ua)B−2XA], J₀=J/2.

The exact identity is XA G′−(aA+δX)G=−2J₀. Here J₀ is an integer quadratic with odd positive leading coefficient aδ and negative constant −Ua(S−2), so its two roots are real and distinct. Also G(−r)>0 for r≥0: for r≤1 use S≥5, and for r≥1 use 2Ur^a≥2r. Descartes gives at most two positive roots counted with multiplicity; X=1 is simple because F(1)=2U+2−(a+1)S<0, and another root lies above 1. Thus G has no repeated real root, and a repeated nonreal root would force J₀ to have nonreal conjugate roots, impossible. G is squarefree. The possible exceptional common-root locations X=0 and A=0 are not roots of G, since G(0)=S−2>0 and G|_{A=0}=B>0. Hence R=Res(J₀,G) is a nonzero integer.

Let r=v₂(R). Bézout implies min(v₂J₀(x),v₂G(x))≤r for every integer x. If x is odd and v₂F(x)>r+1, then v₂G(x)>r+1, so v₂J₀(x)≤r. Since xA(x) is odd, the divided identity gives v₂G′(x)≤r+1. From G′=(x−1)F′+F it follows that v₂F′(x)≤r; x=1 cannot satisfy the assumed F-valuation. Therefore an exact 2-adic root in a specified mod-8 cell exists if and only if some representative of that cell solves

    F(x)≡0 mod 2^M,       M=max(2r+1,r+3).

Strong Hensel applies because M>2v₂F′ and the correction is divisible by 2^(M−v₂F′), at least 8. The test is finite and effective for this frozen U,a. Since the leading coefficient of J₀ is odd, r can be obtained by making J₀ monic over Z/2^k, computing the norm of G in the quadratic quotient, and increasing k until the norm is nonzero. This is not a uniform bound for varying U or a global prime solution.

## One positive-sign odd block

If the sole odd height a is 3 mod 8 and its base is 1 mod 4, define C=(a+1)/4 times the factors e_i+1 of positive-sign even blocks. The same cleared Cayley identity gives Q(2w)≡1−C mod 8. Under C≡1 mod 8, the reduction of Q(2w)/8 mod 2 is

    (1−C)/8 + w_a² + ∑_{e_j≡2 (mod 4)}w_j²
                  + w_a∑_{e_j≡2 (mod 4)}w_j.

For a positive-sign block, the divisor-sum quadratic coefficient divided by its constant is binom(e,2)/3; for a negative-sign even block, the difference of the two quadratic coefficients divided by 2 is e/2 mod 2. If at least one even height is 2 mod 4 and C≡9 mod 16, choosing w_a=1 and all other active variables 0 gives a simple root in any such even variable. If C≡1 mod 16, the mod-2 equation forces w_a=0 and the sum of the active even variables to be 0; every derivative then vanishes, so deeper precision is needed. Individual active even variables need not all vanish. If no even height is 2 mod 4, C≡1 mod 8 implies a≡3 mod 16 regardless of their signs.

When the active set J={j:e_j≡2 mod 4} is nonempty, its two active coordinates can be eliminated exactly. Put F=Q(2w)/8, x=w_a, y=∑_{j∈J}w_j, and hold the remaining coordinates z fixed. This is an invertible Z₂-coordinate change after choosing one j∈J. Modulo 2,

    F(x,y,z)=d+x²+xy+y²,

and its gradient has the unique zero (0,0), with invertible Hessian. Multivariable Hensel gives a unique critical point (x*(z),y*(z)) in Z₂². After translation, the quadratic reduction is anisotropic x²+xy+y² and every higher coefficient is even. Hence for a nonzero displacement with minimum coordinate valuation m, the value difference has exact valuation 2m. Conversely, every odd unit times 2^(2m) is attained: take the first displacement coordinate 2^m and solve in the second, where the normalized equation has reduction 1+v+v² and derivative 1.

Therefore, for each fixed z, a solution exists exactly when Fcrit(z)=0 or v₂(Fcrit(z)) is even. At z=0, total-degree parity makes (0,0) the critical point and Fcrit=(1−C)/8. In that two-coordinate subfamily the exact criterion is C=1 or v₂(C−1) odd. It is not an overall criterion for unrestricted remaining z; those critical values must still be considered.

## One negative-sign odd block

For the E=2 equation, suppose the sole odd-height block is q^a with q≡−1 mod 4. Put A=v₂σ(N)≥3 and b=min v₂(e_i) over the even heights, with b=∞ if there are none. If b≥A−2, the even-height input product is 1 mod 2^A. Therefore v₂(q^a+1)=v₂(N+1)=A−1, and LTE in the exact σ(q^a) factor forces v₂(a+1)=2.

For k≤min(A−1,b+3−A), normalize σ(N)=2(N+1) by 2(q+1). The even σ-product is 1 mod 2^k; q²≡1 mod 2^(k+1), so the normalized odd σ-factor is (a+1)/4. On the other side, −q≡1 mod 2^k and the correction from the even input product has valuation at least b+3−A, so it is a. Consequently

    3a≡1 mod 2^(k+2).

In particular b≥A−1 permits k=2 and forces a≡11 mod 16. This is a conditional local restriction; the case b<A−2 is not covered.
