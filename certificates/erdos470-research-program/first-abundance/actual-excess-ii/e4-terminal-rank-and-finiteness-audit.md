# Audit of square-terminal rank bounds and fixed-G finiteness

7 December 2026. Nonexistence II. This checks Terra Nonexistence I's `e4-terminal-m-factor-terra.md` and Team Existence's `terra-e4-fixed-prefix-all-height.md` and `.py`, in addition to independently reconstructing their algebra. Neither result is an all-odd E=4 exclusion.

Assume an actual E=4 solution N=Ht with H=z² odd and 3-free and t a fresh prime to exponent one. Put S=σ(H), D=2H−S. The earlier terminal audit proves D>0, t≡1 mod12 and

    D(t+1)=2(H−2),    D | H−2.

Since t is prime, t≥13. Set m=(t+1)/2. Then mD=H−2 and gcd(m,H)=1, since a common factor divides 2 and H is odd. Freshness separately gives t∤H. Also

    σ(H)/H = 2t/(t+1) + 4/[H(t+1)] > 2t/(t+1).        (1)

For a fixed number of distinct prime bases, the product ∏p/(p−1) over the smallest permissible bases strictly bounds the index of H from above; square exponents only decrease it. The following exact comparisons prove ω(H)≥7:

* If t=13, m=7 excludes 7 from H and freshness excludes 13. The nine smallest permitted 3-free odd bases are 5,11,17,19,23,29,31,37,41. Their saturated product is 10131543907/5573836800, smaller than 13/7 by 219867293/5573836800. By (1), this case actually requires ω(H)≥10.
* If t=37, m=19 excludes 19 from H. The six smallest allowed bases are 5,7,11,13,17,23. Their product 35581/18432 is smaller than 37/19 by 5945/350208.
* The next prime t≡1 mod12 after 37 is 61. For t≥61 the six smallest 3-free odd bases are 5,7,11,13,17,19, with product 323323/165888. It is smaller than 61/31 by 96155/5142528, and 2t/(t+1) increases with t.

The source also gives the sharper classes t≡1 or 13 mod48 from D and H−2 modulo 8; hence t=37 is in fact excluded outright. Thus t=13 is ruled out **when ω(H)≤9**, not unconditionally by these bounds. There is no exceptional H=1 solution: the inverse would give a negative t. The bounds rely on the actual E=4 equation, odd square, 3-free support and fresh singleton t; they do not apply to higher terminal odd heights or to prefixes divisible by 3.

## Independent finiteness reconstruction

For fixed odd square G, A=σ(G), d=2G−A>0, a fresh odd prime p and a≥1, write x=p^(2a), F=1+p+...+p^(2a−1), H=Gx and D=dx−AF. The terminal inverse requires D>0 and D|(Gx−2). Define

    L=AGF−2d,     c=d(p−1)−A,     M=2d(p−1)+A(G−2).

Direct expansion gives

    d(Gx−2)−GD=L,   (p−1)D=cx+A,
    c(Gx−2)−G(p−1)D=−M.

Thus D divides both L and M. For any positive odd square G and p≥3, L>0 and M>0. Consequently D≤L implies c<AG: multiplying D≤L by p−1 gives

    (c−AG)x ≤ −AG−A−2d(p−1)<0.

Therefore p<1+A(G+1)/d, a finite bound depending only on G. Moreover c cannot be zero: c=0 implies pd=2G, so odd prime p divides G, contradicting freshness. For each finitely many p, the linear expression (p−1)D=c p^(2a)+A and the bound 0<D≤M leave only finitely many a, because its magnitude tends to infinity. This is all-height, all-size finiteness for the specified fixed odd square G and fresh odd p, not an enumeration or a bound uniform in varying G. The local source control checks its identities on a separate nonsolution and confirms that a nonsquare G needs different parity handling; it does not enumerate all possible p or a for the five-base G.

The exact rational comparisons can be reconstructed directly from the displayed products. The final all-height source note's bounds and general-target parity distinction also check: for odd nonsquare G, only e=D/gcd(D,2) is forced to divide H−k and the resultant; for k=2, 2G is nonsquare, so the resultant is nonzero. Its local Python control passed, but it is illustrative and does not enumerate the fixed five-base prefix over all heights.
