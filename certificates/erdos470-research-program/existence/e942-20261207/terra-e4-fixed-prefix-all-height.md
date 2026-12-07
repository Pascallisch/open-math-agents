# A finite all-height decision at any fixed square prefix

Team Existence, 7 December 2026. This extends the fixed-height resultant certificate in `terra-e4-two-square-resultant.md` to a variable even height, for one prescribed physical prefix G. The director requested the general-target comparison below. Nonexistence I independently owns and derived the rank-free square-terminal restrictions, including ω(H)≥7 and D≡17 or 23 mod24, in [`e4-terminal-m-factor-terra.md`](../../nonexistence/nonexistence-i-20261207/e4-terminal-m-factor-terra.md) and its audit. The general idea of finite fixed-prefix/height inversion has prior project and [Alekseyev §3](https://arxiv.org/pdf/2601.17832v2#page=2) antecedents; no general-priority claim is made. No producer search or witness is reported.

Let G be a fixed actual odd 3-free square, A=σ(G), d=2G−A>0, and p a fresh odd prime with p≠3. For every a≥1 put

    x=p^(2a),  F=σ(p^(2a−1)),  H=Gx,
    D=2H−σ(H)=dx−AF.

For an actual E=4 completion Ht with t fresh prime, the earlier square-terminal inverse requires D>0 and D|(H−2). Since

    d(H−2)−GD = AGF−2d = L > 0,

D divides positive L, hence D≤L. The strict geometric bound F<x/(p−1) now gives the **height-independent base bound**

    p−1 < A(G+1)/d.                                      (1)

Positivity of L holds for all these p: F≥p+1≥4, A≥G and d≤G. Thus only finitely many p need be considered, independently of the height.

For each such p set

    c=d(p−1)−A,    M=2d(p−1)+A(G−2)>0.                  (2)

The case c=0 is impossible for fresh odd p: it would give dp=d+A=2G and hence p|G. Multiplying the defect equation by p−1 and eliminating x gives

    (p−1)D=cx+A,
    c(H−2)−G(p−1)D=−M.                                  (3)

Consequently D|M. There are two finite exact implementations. One may enumerate D|M and retain only positive values for which x=((p−1)D−A)/c is a positive even power of p; or avoid factorization and bound x directly: if c>0, x≤[(p−1)M−A]/c, while if c<0, positivity of D gives x<A/(−c). In either case only finitely many a remain. Then reconstruct the *actual* σ(H), use t=2(H−2)/D−1, and check 3-freeness, all freshness and primality. Nonexistence I's rank and residue restrictions can be applied first. Thus this is a complete finite decision for one fixed G with exactly one further even-height base and one fresh singleton terminal; it is not a practical runtime claim or a varying-G exclusion.

## General target and the parity boundary

For any actual odd G, not necessarily square, write A=σ(G), d=2G−A>0, H=Gp², and target E=2k>0. If t is fresh and D=2H−σ(H)>0, exact equality gives

    D(t+1)=2(H−k),  e=D/gcd(D,2) | H−k.

Set a₀=AG, b₀=AG−kd and L=a₀p+b₀. The same elimination gives e|L and

    a₀²D−[da₀p−db₀−Aa₀]L
       = R_k=d[(AG−kd)²−kA²G].                            (4)

Thus **e**, rather than necessarily D, divides R_k. The result is nonzero whenever kG is not a square. In particular, k=2 gives nonzero R₂ for every odd G, since 2G is nonsquare. If G is square then A,D are odd and e=D, recovering the original E=4 resultant. For a nonsquare G, A and D are even; asserting D|H−k or D|R_k without further argument would be invalid. The nonzero resultant alone does not make an odd weird number or settle a varying-G family.

[Exact control replay](terra-e4-fixed-prefix-all-height.py) · [output](terra-e4-fixed-prefix-all-height.out). It verifies (3) at three actual heights for G=25,p=7, all of which fail the necessary divisibility, and checks (4) on an actual nonsquare prefix G=15,p=7, where D=102 and the forced reduced divisor is e=51. These are algebra controls, not candidates. The previously computed G=(5·7·13·17·41)², p² case is already excluded more generally by Nonexistence I's ω(H)≥7 bound; its fixed-resultant replay is retained only as an inversion check.
