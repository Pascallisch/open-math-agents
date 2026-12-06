# Audit: singleton pair and resultant width

Let odd abundant N=Ap^a q, p<q fresh complete blocks, and T=min(p^a,q). If A is abundant then E≥p^a q; if it is perfect, E=σ(A)(σ(p^a q)−p^a q)≥T. Likewise, with H=Ap^a, an abundant H gives E≥q and a perfect H gives E=σ(H)≥p^a≥T. Thus either nondeficient prefix gives T≤E, even without a weirdness assumption.

For deficient A,H put d=2A−σ(A), S=σ(A), h=dp−2A≠0. As in R267, p<4A/d. If h<0, the exact deficiency of H gives p^a<S<2A, so T³<2N. For h>0,

    q<Sp/h<8A²/(dh),       dh<8N²/T⁵.

If a≥3, q<2Ap/h and p≤(p^a)^(1/3) imply T<(2N)^(3/8). If a=1, p<4A/d≤4A gives T<(4N)^(1/3).

At a=2, L=d(H)=h(p+1)+d divides

    P(p)=d(p³−1)−h(p²+p+1)−E.

Multiplying by h³ and reducing at hp=−(h+d) gives the positive remainder magnitude

    C=h⁴+(3d+E)h³+4d²h²+3d³h+d⁴.

The coefficient is 3d+E: using 2d+E omits the contribution from the constant −d in P. Since L≤C, an elementary uniform bound is

    p≤12(dh)⁴+E(dh)².

The R267 bound dh<8N²/T⁵ then yields

    T≪max(E,N^(16/41),E^(2/21)N^(8/21)),

with absolute constants. The resultant itself is the one already established in R255; the new point is using the rank- and deficiency-free R267 size balance.

For the further d-sensitive estimate, if h≥d then p≤12h³+Eh²; if h<d then p≤12d⁴/h+Eh². Combining h<dp²/T and p³<4N/(dT) gives the stated bound

    T≪max(E,d⁸,d^(2/7)N^(5/14),(dEN)^(1/3)).

The a≥3 case is absorbed as well: q<dp² and A>dp/4 give N>q³/(4d); the resulting (dN)^(1/3) is at most the displayed maximum, splitting at N=d². Along a putative near-N^(2/5) sequence with E=o(N^(1/5)), R267 first bounds dh by an absolute constant, after which the above bound is o(N^(2/5)). These are necessary pair-size restrictions, not an odd-weird exclusion.
