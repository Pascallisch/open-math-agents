# General fixed-mark separability and a physical control

Independent audit, 2026-12-07; the general simplification is the director's. No Dot approval or E942 witness is claimed. The published inputs are Theorems 2.1(i) and 2.2 of Bugeaud–Evertse–Győry, https://doi.org/10.4064/aa170828-7-3, author preprint https://arxiv.org/pdf/1708.08290.

Assume an exact solution a sigma(Q)=bQ+c, with fixed a,b,c>0, Q=Hs, a prime s exactly to height one, κ=bH−a sigma(H)>0 fixed, and distinct fixed prime-power marks p_i^e_i exactly dividing H. For every mark let u_i=p_i^e_i, K_i=p_i a sigma(Q/u_i)−b(p_i−1)Q/u_i. Then

    u_i sigma(u_i) K_i = bQ+c p_i^(e_i+1)
                          = f_i(s),
    f_i(X)=κX²+(κ+c)X+c p_i^(e_i+1).

The discriminant is never zero for κ,c>0 and integer x=p_i^(e_i+1)>1. Otherwise r=κ/c is rational and r²+(2−4x)r+1=0, requiring sqrt(x(x−1)) rational. That quantity is an integer when rational, but lies strictly between x−1 and x. Distinct prime bases give distinct x_i, and f_i−f_j=c(x_i−x_j) is a nonzero constant. Hence the product f=product f_i has degree 2m and no repeated root.

For each fixed finite prime set S and ε>0, BEG Theorem 2.1(i) gives [f(s)]_S ≪ |f(s)|^(1/(2m)+δ). Since f(s) is asymptotic to κ^m s^(2m), and all u_i sigma(u_i) are fixed,

    [product K_i]_(S-complement) ≫_{κ,S,ε} s^(2m−1−ε).

Also gcd(K_i,K_j) divides c|x_i−x_j|. Consequently removing any or all factors shared between two or more K_i costs only a constant depending on the fixed marks and c, and preserves the same lower exponent. Each individual gap has outside part ≫s^(1−ε). The implied constants are ineffective and depend on fixed κ; no uniformity in varying κ is claimed.

The genuine optional-631 E942 branch with 317⁴∥H, 631∥H and 953²∥H has m=3 and bound s^(5−ε), including after all shared-factor cancellation. The 631 mark has e=1 only under the stated exact-exponent assumption; if the 631 exponent varies, treating it as a fixed mark in this polynomial application needs an additional fixed-height assumption.

An effective but weaker next step is available from BEG Theorem 2.2: for this fixed f and finite S it provides effectively computable θ,C>0 with [f(s)]_S <= C |f(s)|^(1−θ), hence [product K_i]_(S-complement) ≫ s^(2mθ) effectively, again with bounded loss for gcd removal. The splitting field is a compositum of m quadratic fields and has degree at most 2^m, constraining the degree parameter of that theorem. This note does not evaluate the constants numerically, and such growth alone is not an absolute E942 exclusion.

The accompanying terra-mmark-physical-control.py and .out give a direct finite positive-c test of all three identities on H=317⁴·631·953², s=947, and actual multiplicative divisor sums. It chooses planted coefficients a=3040368846564132817, b=3058032694050986367 with κ=1 and c=17696783328899124499446106810240286805. All four prime bases are proven prime by trial division. The exact identities pass for each mark. The coefficients are deliberately not 104,105,157, so this is an algebraic positive control, not a solution of E942.
