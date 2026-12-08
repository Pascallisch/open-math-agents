# Independent audit: fixed-slope square-root corridor

December 8, 2026. This checks the director's consequence of the previously audited four-block terminal expansion, using the same actual core P, actual excess Δ, and actual prime-power heights. It is conditional on the rigid four-block hypotheses and uniform expansion in `synthesis/four-exterior-reduced-denominator.md` and `first-abundance/actual-excess-ii/fixed-slope-numerator-independent-audit.md`; it is not a general odd-weird theorem. Those sources provide the height masks, the e=2 correction and the expansion; the director derived this corridor.

Fix λ=a/b in (0,1/5], with positive coprime integers a,b, and put s=Δ−λP, θ=Δ/P, X=1+θ. For each of the finitely many early-height masks, define

    f(θ)=(1+1/θ)/3,
    H(θ)=(k−9)/(9θ²)−1/θ,
    C(θ)=[(9X−k)²−3θ(3kX−h)−81·1_{e=2}θ⁴]/(27X),
    U(θ)=C(θ)/θ³.

The audited expansion at fixed λ is t=P f(θ)+H(θ)−1_{e=1}+U(θ)/P+Oλ(P⁻²), uniformly over all masks and θ near λ. Taylor expansion gives the affine center

    Z=P f(λ)+s f'(λ)+H(λ)−1_{e=1}

and, for |s|=Oλ(√P),

    t−Z = Q(s)/(Pλ³) + Oλ((1+|s|³)/P²),
    Q(s)=s²/3 + s[2(9−k)/9+λ] + C(λ).

The coefficients follow from f''(λ)/2=1/(3λ³) and λ³ H'(λ)=2(9−k)/9+λ. The remainder is uniform since λ is fixed positive and the offsets, indicators and resulting coefficients belong to finite sets. Also 9a² Z is an integer: P and Δ are integers, s=Δ−(a/b)P, and direct cancellation gives P f(λ)+s f'(λ)=P(1+2b/a)/3−Δ b²/(3a²); H(λ) has denominator dividing 9a². Thus t−Z, when positive, is at least 1/(9a²).

Completing the square, the minimum of Q over real s equals

    λ[12h−4k²−81λ−81λ²−324·1_{e=2}λ³]/[108(1+λ)].

Direct check of the three height categories 1,2,≥3 for each early block gives the following minima of 3h−k² for offset triples (2,4,8), (−2,2,4), (−2,2,8), (−2,4,8), respectively: 29,26,113,110. Hence the bracket is at least 104−81/5−81/25−324/125>0, uniformly for 0<λ≤1/5 and terminal height. The four minima can be checked by the k,h formulas in the cited sources; the independent exact 4×27 mask calculation produced these values.

For fixed λ, the finitely many quadratics Q(s) therefore satisfy Q(s)≥c₁(1+s²) for a positive constant c₁. When |s|≤c√P, the absolute error divided by (1+s²)/P is Oλ((1+|s|)/P)=o(1); hence t−Z>0 for large P, uniformly in the corridor. An upper bound Q(s)≤c₂(1+s²), with the same error control, gives t−Z≤Cλ(c²+1/P). Choosing c>0 sufficiently small and then P sufficiently large makes this less than 1/(9a²), contradicting the lattice. Therefore there exist cλ>0 and Pλ such that every candidate with P≥Pλ has |Δ−λP|>cλ√P. The constants can depend on λ; the argument does not supply a uniform corridor over λ tending to zero and does not address varying slopes.
