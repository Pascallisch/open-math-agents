# Audit: the cube–square residual

Retain the positive-h R269 branch: N=Ap^a q^b, p<q, A and Ap^a deficient, d=2A−σ(A)>0, h=dp−2A>0, Q=p^a, and Aq/Q≥1/15. Saturated abundance gives hq<2A(p−1), while dp/4<A<dp/2. Hence

    Q<30A²(p−1)/h < (15/2)d²p³/h.

For a≥4 this bounds p and Q in terms of d; for a=3 it gives 1≤h<8d².

When a=3,b=2, write

    W=σ(Ap³)=d(p⁴−1)−h(p³+p²+p+1),
    L=d(Ap³)=d+h(p²+p+1).

The exact excess equation is Lq²−Wq+(E−W)=0, so its discriminant

    Δ=(W+2L)²−4L(L+E)

is a square. For p sufficiently large depending on d and E≤p², the positive integer k=W+2L−√Δ satisfies

    1≤k≤4L(L+E)/W=O_d(1).

The exact identity is

    4LE=F_k(p)=2k(W+2L)−k²−4L².

Its p⁴ coefficient is 2kd−4h². If this is negative, F_k is eventually negative; if zero, its p³ coefficient −2kh−8h² is negative. Otherwise its leading coefficient is positive, and F_k(p)≫_d p⁴ uniformly over the finite h,k set. Since L=O_d(p²), E≫_d p². The alternative E>p² is already explicit. Thus p=O_d(1+√E), with an effective ceiling once d is fixed. This proves that the only potentially worst fixed-d branch of R269 cannot persist with fixed E.

Combining the prior pair bounds gives, for fixed d,E, T=O_{d,E}(N^(1/3)) whenever b≥2, and T=O_{d,E}(N^(5/14)) across all heights. If d≡E≡2 mod 4, R255 improves the only a=2,b=1 case to q≪_{d,E}p^(7/5), and the total bound is O_{d,E}(N^(1/3)). No rank bound or nonexistence result is asserted.

## Near-balanced cofactor deficiency

Suppose E=o(N^(1/5)) and T≳N^(2/5). R267–268 force b=2, a≥2, A≍N^(1/5), both blocks ≍N^(2/5), and h>0. If a≥3, p≤Q^(1/3) and d>2A/p give d≳N^(1/15). If a=2, the symmetric square–square bound forces either d≳N^(1/10) or d≳N^(1/10)/√E. Hence

    d ≳ min(N^(1/15), N^(1/10)/√E).

In particular fixed E gives d≳_E N^(1/15). This is a necessary condition for the specified near-balanced sequence, not a construction.
