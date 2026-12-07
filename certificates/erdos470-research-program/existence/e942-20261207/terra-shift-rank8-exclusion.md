# Shifted rank-eight one-repeat exclusion

Internal existence-lead replay, 7 December 2026. The director found the global cutoff and height-reduction method; this is a separately implemented and counted enumeration. Independent director comparison and Dot approval are pending. This closes the specific shifted construction in `terra-shift-rank-eight-open.md`, not the full optional-631 rank-eight family.

There is no T=317^4·631·p^a·t1t2t3t4 satisfying 105T-104 sigma(T)=1, with a>=2 and p,t1,...,t4 distinct primes >942. Therefore the construction s=105T-158 yields no witness of this shape. All placements of p among the other bases are covered.

Write G=317^4·631, B=104 sigma(G), C=105G, U=T/G. The shift forces sigma(U)=(CU-1)/B and sigma(U)=83 mod 105; it also forces U=639 mod 1664, as proved in `terra-shift-2adic.md`. Its mod-3 component forces every ti=1 mod 3, and p=1 mod 3 with a=1 mod 3. Every singleton output ti+1 is a unit modulo 105; the output sigma(p^a) must be too.

Let x be the largest of the five fresh bases. The other four index factors are each strictly below 947/946, while the x factor is strictly below x/(x-1). The shift gives sigma(U)/U=(C-1/U)/B>(C-1)/B. Hence, with P=B·947^4 and D=(C-1)·946^4-P>0,

    x-1 < P/D,  hence x <= 1+floor(P/D)=1666.

This bound applies regardless of the repeated base's position.

For any fixed four singletons let H=G∏ti, b=104 sigma(H), c=105H, a0=c-b. The shift is impossible if a0<=0. Otherwise it is equivalent to

    p^a(c-a0 p)=b+1-p.

The right side is positive, so c-a0p is a positive integer and p^a<=b+1-p. Since b<=B·1667^4 and 947^10>B·1667^4+1, a<10. With a>=2 and a=1 mod 3, only a=4 or 7 survive.

The independent stdlib traversal has 49 candidate repeated bases and 31 candidate singleton bases. It visits all 31,465 singleton quadruples and 2,831,850 distinct-repeat and exponent placements. Of those, 1,478,855 fail repeated-output coprimality with 105; 1,296,417 further fail sigma(U)=83 mod 105; 56,507 further fail U=639 mod 1664; and all 71 remaining placements fail the exact shift equation. There are zero shifted equalities. These counts are a local computation receipt, not a cryptographic signature or external validation.

Replay `python3 -B terra-shift-rank8-enumerate.py` and compare with `terra-shift-rank8-enumerate.out`. The separate director implementation must be reconciled before treating the result as independently checked. The five-singleton-plus-repeat E942 family without the imposed affine relation s=105T-158 is not excluded.
