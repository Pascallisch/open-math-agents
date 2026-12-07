# Audit of the director's all-moduli obstruction to local exclusion

Internal independent audit of the director's Möbius construction, 7 December 2026. The fixed physical seed H and the certified repeated prime t come from the team's earlier work. The director supplied the Möbius formulas and all-moduli idea; this note checks the exceptional primes, the common CRT line, and the stated physical-prime consequence. This does not construct an exact E942 solution.

Use t=1000000000000000079, the certified prime in the earlier CRT control, and put G=Ht², C=104σ(G), D=105G. Direct arithmetic gives D>C, gcd(C,D)=gcd(157,CD)=1, gcd(G,σ(G))=gcd(σ(G),105·157)=1. We study the literal target for two fresh singleton primes,

    C(r+1)(s+1)−D r s=157.                         (1)

Writing X=(r+1)(s+1), Y=rs gives CX−DY=157. Its integer solutions lie on one affine line X=X₀+kD, Y=Y₀+kC. The earlier construction using u modulo AB gives the same line, not an additional independent congruence. Since gcd(157,CD)=1, every point on that line automatically satisfies gcd(X,D)=gcd(Y,C)=1. Thus these two bulk cross-gcd conditions cannot distinguish translations.

For a local parameter r with invertible denominator, (1) gives the director's identities

    s   = [C(r+1)−157] / [(D−C)r−C],
    s+1 = [Dr−157]       / [(D−C)r−C].             (2)

At every prime ℓ≥7, require the following five linear forms to be nonzero modulo ℓ:

    r, r+1, C(r+1)−157, Dr−157, (D−C)r−C.

None is identically zero: gcd(C,D)=gcd(157,CD)=1 also treats ℓ=157 and any vanished linear coefficient. Each excludes at most one residue, so some r remains. For any ℓ-adic precision, fix that r and use (2); denominator, r, s, r+1 and s+1 are all units. At ℓ=5, D≡0 and C is a unit; among r=1,2,3, at most one zeros the numerator C(r+1)−157. At ℓ=3, C≡1, D≡0 and r=1 gives numerator and denominator both 1. At ℓ=2, C is even, D odd, and r=1 yields odd s; r+1 and s+1 are necessarily even, as they should be.

At any ℓ and any precision, the local X,Y from these r,s determine the same affine-line coordinate k: if ℓ∤D take k=(X−X₀)/D; otherwise ℓ∤C and take k=(Y−Y₀)/C. CRT joins the coordinates for any finite set of prime powers. Therefore no congruence or valuation argument using only a fixed modulus can exclude every translation for this physical prefix. This is local compatibility, not a global square or prime-existence certificate.

There is in fact a physical congruence-control consequence. Given any positive modulus m, enlarge it by 2 and every odd prime dividing 105·157·G·σ(G). The local construction supplies unit residue classes for r,s, with r+1,s+1 also units at all those odd primes. Dirichlet gives arbitrarily large prime r in its class. Choose a prime s in its local class and with s≡1 mod r; CRT and Dirichlet apply because r can be chosen fresh from the enlarged modulus. Taking s>r+1 makes s∤r+1, while r∤s+1 because r is odd. Consequently the actual Q=Grs has gcd(Q,σ(Q))=gcd(σ(Q),105·157)=1 and its literal residual F=104σ(Q)−105Q−157 is 0 mod m. Choose r large enough that Gr stays deficient, and then take s sufficiently large: F<0. These are guaranteed genuine prime controls, but no explicit instance for arbitrary m is computed here, and F is not zero.

For a second diagnostic, the repeated prime itself does not furnish a universal square obstruction. On the CRT line, X≡157 A^(−1) mod t, Y(k) ranges over all residues mod t, and

    Δ(Y)=(X−Y−1)²−4Y

has polynomial discriminant 16X≠0. The standard quadratic-character sum equals −1. After excluding Y=0, exactly (t−3+N)/2 values give a square Δ, where N=2 if X is a square mod t and N=0 otherwise. Here X mod t=208859090148017752 is a nonzero square, giving 500000000000000039 locally surviving translation classes.

The companion replay certifies t, verifies the physical prefix and both gcds, and constructs one common k satisfying the Möbius equations and unit conditions modulo the third powers of 38 primes, including every prime dividing 105Gt and 157. It verifies the exact global discriminant of that formal k is nonsquare. This finite check illustrates, rather than replaces, the proof for arbitrary moduli.
