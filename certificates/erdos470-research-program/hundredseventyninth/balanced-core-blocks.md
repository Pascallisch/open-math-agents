# Opposite-sigma balance for the unprotected near-triple core

Let M be a residual core after the minimum-deficiency tail reduction: M is odd, M≡17 mod20, all prime factors are at least 23, and 2σ(M)=3(M−1). Write M=Tp^a with p prime, a≥1 and p∤T. Notation Q=σ(p^a). The following is conditional on the core equation, not an existence or nonexistence claim for every possible M.

## Both sides of a full block

The standard opposite-sigma descent (Team Nonexistence, for other fixed shifts) gives Q|3(T−p) and

    2σ(T) = 3(p−1) + p^a · 3(T−p)/Q.

Indeed multiplying the defining equality by p−1 gives
`p^a[2pσ(T)−3(p−1)T]=2σ(T)−3(p−1)`, and the displayed form follows upon multiplying the original equality by p and using p^(a+1)−1=(p−1)Q. Because 2σ(T) and 3(p−1) are even and p is odd, the quotient 3(T−p)/Q is even. Thus for an integer j,

    T = p+2jQ/3,    σ(T) = j p^a+3(p−1)/2.

The quotient cannot vanish since p∤T. If T<p and a≥2, then 0<3(p−T)<Q, impossible. If T<p and a=1, then putting d=3T−2σ(T)>0 yields d(p+1)=3(T+1), hence d is odd and strictly below 3. So d=1, p=3T+2, and Tp∈{0,1,3} mod5, contrary to M≡2. This also covers T=1 directly through the formula. Thus j≥1 for every block. The linear equations, together with p∤T, are also sufficient for the core equation itself by direct substitution.

Three consequences at any rank and size follow.

1. Each p^a satisfies p^a<sqrt(3M/2). If 3∤Q then 3|j and p^a<sqrt(M/2). For a singleton block p<(3/5)T, since T≥p+2(p+1)/3.
2. For every partial deletion b with 0≤b<a the normalized deficit is exactly
   `3Tp^b−2σ(Tp^b)=3+2j p^b σ(p^(a−b−1))`.
   This follows from the two linear equations and
   `p^b σ(p^a)−p^a σ(p^b)=p^b σ(p^(a−b−1))`.
   In particular every deletion within one full block has deficit at least 5, and at least 51 if a≥2.
3. A dominant block means p^a>T. Such a block can only have a≥2. It is equivalent to j=1 when a≥2: j≥2 gives T>p^a, whereas at j=1, T/p^a < 1/p+2p/(3(p−1))<1 for p≥23. There is at most one dominant block, and it must supply a factor of three in σ(M).

## Residues of the remaining dominant block

In the dominant case T=p+2Q/3. Reducing modulo five gives T=p−Q and p^a(p−Q)=2 mod5. The only possibilities are

- p≡1 mod5 with a≡3 mod5.
- p≡3 mod5 with a≡0 or 1 mod4.

For example, on p=2,3 mod5, Q takes respectively 1, 1+p, p, 0 at heights a=0,1,2,3 mod4. For even a, Q is odd, and 3|Q forces p≡1 mod3 and 3|a+1. For p≡1 mod3, Q/3≡(a+1)/3 mod3, by grouping terms into triples and using p²+p+1≡3 mod9. Therefore T not divisible by three rules out a≡2 mod9. Since T≡M≡1 mod4 and Q/3 is odd, p≡3 mod4. In particular every even dominant exponent is a≡8 or 14 mod18, with p≡7 mod12. This excludes every dominant square and other even exponents outside the two progressions. There is no assertion that either progression is attained.

## The unique odd-exponent lane

The core is nonsquare, since odd square M has odd σ(M) but 3(M−1)/2 even. The following separates its two possible dyadic classes.

- If M≡5 mod8 then v₂(σ(M))=1. Precisely one prime has odd exponent because each odd exponent contributes at least one factor of two, whereas even exponents contribute none.
- Conversely if M=p^a L² with p∤L and a odd, reduction modulo five forces p≡2 or 3 mod5 because M is a quadratic nonresidue. Since 5∤σ(M), the order-four test gives a≡1 mod4. From M≡1 mod4, p≡1 mod4. The valuation formula v₂(σ(p^a))=v₂(p+1)+v₂(a+1)−1 now yields v₂(σ(M))=1 and M≡p≡5 mod8. Hence M≡1 mod8 requires at least two odd exponent blocks.

More specifically, in the unique lane every odd prime ℓ other than three dividing p+1 has ℓ≡1 mod4. Indeed ℓ|σ(M) and ℓ≠3 give M≡1 modℓ. Then p^a≡−1 modℓ, so L²≡−1 modℓ. Since (p+1)/2≡3 mod4, an odd power of three must divide p+1 and p≡2 mod3. Thus M≡2 mod3, so v₃(σ(M))=1 by the exact core equation. Consequently v₃(p+1)=1 and 3∤a+1. In particular p≡5 mod24. If this same odd-exponent block dominates, the preceding mod-5 analysis further gives p≡53 mod120. This does not rule out a dominant even block somewhere else in the unique lane.

The reusable gain is the exact deletion formula and factorization-wide balance, not a rank-one census. The still unexcluded cases include balanced supports, dominant odd powers subject to these restrictions, and dominant even powers at exponents 8 or 14 mod18.

Independent Team Nonexistence audit checked the opposite-sigma balance, all deletion positions algebraically, the dominant characterization and the mod-5 and 3-adic/dyadic restrictions. Its scope control M=33 satisfies the shifted equation but yields j=−1 at p=11; the director also checked M=261 at p=29 and at p²=9. These actual shift controls are deliberately outside the residual hypotheses. The [arithmetic replay](check-balanced-core.py) checks 24,404 formal deletion positions and the finite residue tables.
