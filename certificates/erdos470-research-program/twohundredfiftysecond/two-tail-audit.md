# Audit: two repeated terminal blocks

Let H be odd deficient with δ=2H−σ(H)>0, put S=σ(H), and let p<q be fresh odd primes. Suppose HP is deficient for P=p^a, Q=q^b, with a,b≥2, and that N=HPQ has exact positive excess E. Set L=2H−pδ; L≡2H mod p, so L≠0. The exact formula

    d(HP)=δ−L σ(p^{a−1})

has two cases. If L>0, the positive integer d(HP) is less than δ and (p+1)L<δ; this bounds p and a in terms of δ. The repeated-one-block identity then bounds q,b and HP, hence H, in terms of δ,E.

If L<0, S=δ(p−1)+L<δp. The saturated tail index is strictly above 2, so

    D=Spq−2H(p−1)(q−1)=Lq+2H(p−1)>0.

Because L≤−1 and 2H=pδ+L, this already gives q<(δp−1)(p−1). Multiplying the exact excess equation by (p−1)(q−1) gives

    DPQ = SpP+SqQ−S+E(p−1)(q−1).

Since D is a positive integer and S<δp, setting C=2δ+E shows min(P,Q)≤Cpq: assuming both exceed Cpq makes the right side divided by PQ strictly less than 1.

For fixed δ,E and sufficiently large p, if b≥3 then Q>Cpq, because q>p; thus P≤Cpq and q<δp² imply a≤3. If a=3, P≤Cpq forces q≥p²/C and Q≥p⁶/C³, but

    (DP−Sq)Q = S(pP−1)+E(p−1)(q−1)=O_{δ,E}(p⁵).

The coefficient on the left is a positive integer, a contradiction. Thus a=2; the same identity is O_{δ,E}(p⁴), so b≤4. If b=2 and P≤Cpq, then a≤3. Otherwise Q≤Cpq gives q≤Cp and the exchanged residual bounds P by O_{δ,E}(p⁴), hence a≤4. Therefore the only asymptotic repeated-block height pairs are

    (2,2), (2,3), (2,4), (3,2), (4,2).

For E=6, gcd(N,σ(N))=1, and 3∤δ, both p and q are 3-units and σ(N) is a 3-unit. A height-three block must have base 1 mod 3 and has both value and divisor sum 1 mod 3; a height-two block must have base −1 mod 3 and likewise has both 1 mod 3. Thus (2,2), (2,3), and (3,2) would make σ(PQ)≡PQ≡1, and the exact E=6 equation would force δ≡0 mod 3. Only (2,4),(4,2) survive this screen. These conclusions are about two distinct repeated terminal blocks under the stated deficient-prefix and fixed-parameter hypotheses, not arbitrary complements.
