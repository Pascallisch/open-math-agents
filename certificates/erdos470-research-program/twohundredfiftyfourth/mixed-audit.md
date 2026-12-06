# Audit: one singleton and one repeated terminal base

Assume the R252 setting with fixed positive deficiency δ and excess E, H deficient, p<q fresh, and Hp deficient. Let u be the singleton base and v the distinct repeated base of height m≥2; put S=σ(H). The exact equation is

    c v^m = S(u+1)+E(v−1),
    c = S(u+v)−δu(v−1) > 0.

The coefficient c is a positive integer because the right side is positive. Put L=2H−pδ. If L>0, the deficiency after adjoining p is positive and below δ; the one-terminal bounds make all parameters bounded. Otherwise L<0, S<δp, and positivity of the saturated two-tail numerator gives q<δp².

If u=p and v=q, the exact equation gives q^m=O_{δ,E}(p²+q); since m≥2 and q>p, this implies q=O_{δ,E}(p), then m=2 for sufficiently large p. If v=p and u=q, the same equation yields m≤3. For m=3 it also forces q≫_{δ,E}p² and c=O_{δ,E}(1). Write h=pδ−2H>0; then c=pS−hq and h is bounded because hq<pS<δp². Fixing h,c on an unbounded subsequence gives

    hc p³ = S(pS−c+h)+hE(p−1),     S=δp−δ−h.

The cubic coefficient requires hc=δ², after which the coefficient −2δ(δ+h) of p² cannot cancel. Hence m=3 is impossible for sufficiently large p. Both orientations therefore reduce eventually to m=2.

Eliminating S at m=2 gives the exact conic

    c[u(v+1)+v²+v+1] = δu(u+1)+E(u+v).

Conversely, reducing this equality modulo u+v proves integrality of S=[δu(v−1)+c]/(u+v). Reconstructed H must still be positive odd, coprime to u,v, and satisfy σ(H)=S; the conic alone does not enforce these conditions.

For the additional E=6, gcd(N,σ(N))=1, 3∤δ lane, with δ even≤16 and smaller singleton u<v, one has 4|c: S and δ are even and S+δ=2H≡2 mod 4. Also c≡2 mod 3. Indeed 3∤Nσ(N), the singleton u is 1 mod 3, and σ(H)≡H≡δ≡1 mod 3. Reducing the exact equation forces σ(v^m)≡v^m, after which c≡2. Thus c≥8. For every m≥2, elimination gives

    c[u σ(v^{m−1})+σ(v^m)] = δu(u+1)+6(u+v).

At v=u+2 the left side is at least 16u²+64u+56, while the right is at most 16u²+28u+12; the difference increases with v. This rules out that entire orientation at every repeated height, without a large-p assumption. Two singleton bases are also impossible under 3∤δ: both must be 1 mod 3, giving σ(uv)≡uv≡1 and hence δ≡0. No claim is made here for the opposite orientation at small p.
