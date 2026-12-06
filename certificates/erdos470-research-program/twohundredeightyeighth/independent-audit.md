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
