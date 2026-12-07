# No one-prime-power exact completion for either physical seed

Internal existence-lead proof, 2026-12-07; no all-rank exclusion, E942 witness or Dot approval. This extends the prior trap's absolute-descent result to actual equality for both the trap and its adjacent certified square seed, at all exponents.

For either certified prefix h with s=sigma(h), put A=104s, d=105h−A>0, t=floor(A/d), w=A mod d, q0=t+1. If a fresh prime power p^e completes the original equality, its actual defect must equal −157:

    d_e(p)=d p^e−A(1+p+...+p^(e−1)) = −157.

The accompanying exact replay verifies, for both prefixes,

    w>157,  d−w>0,
    4 d_2(q0)<−157 q0²,  d_2(q0+1)>0.

For e=1, every p<=t has d_1(p)<=−w<−157, while every p>=q0 has d_1(p)>=d−w>0. For e>=2 and 2<=p<=q0,

    d_e(p)/p^e = d−A sum_{j=1}^e p^(−j)
               <= d_2(q0)/q0² < −157/4,

so d_e(p)<−157. For p>=q0+1, the normalized square defect increases with p and is positive at q0+1. Thus d_2(p)>0; also d_(e+1)(p)−d_e(p)=p^e[d(p−1)−A]>0. Every such d_e(p) is positive. These inequalities apply to all integer bases p>=2, so no primality or exponent bound is involved.

The replay inputs are the full previously certified divisor sums for the trap and the adjacent prime-square seed, and it verifies their two gcd filters. This proves neither seed can be completed by one additional prime-power block at any height. It does not exclude two or more future blocks, or any other prefix.
