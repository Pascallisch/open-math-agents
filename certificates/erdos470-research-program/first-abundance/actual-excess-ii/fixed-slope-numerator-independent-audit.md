# Audit: reduced numerator in the proportional-offset interior

8 December 2026, Nonexistence II. Independent check of the director's proposed interior obstruction; comparison made with `threehundredsixtyseventh/uniform-cubic-offset.md` and the R367 summary, not an exhaustive literature-priority search. It is conditional on the previously established deficiency-six four-shape, actual-excess, strict-primitivity and terminal-size hypotheses.

Let P be the odd deficiency-six core, E=2P+Δ, ηP≤Δ≤ρP for fixed η>0 and fixed upper ρ, x=P+Δ, and r,q,s=x+c_i where c=(−j,α−j,β−j) for a rigid menu (α,β,j). Let m count the three early heights at least two and define k=3+m−Σc_i. At all heights, uniformly in this interior,

    u=∏ σ((x+c_i)^a_i)/(x+c_i)^a_i
     =1+3/x+k/x²+Oη(P⁻³).

The term 3 comes from the three pairwise first-order products and m from square terms; heights beyond two affect only the uniform remainder. The three-prime index saturation denominator is P−(P−3)u=3Δ/x+Oη(P⁻¹), bounded away from zero. Exact inversion yields

    z=P/[P−(P−3)u]
     = P(P+Δ)/(3Δ) + [P²k−9P(P+Δ)]/(9Δ²) + Oη(P⁻¹).

The sign of both correction terms is as displayed. For terminal height one, the exact actual-excess formula is t=z−1−(P/3+Δ/6)/[H(P/3−(P/3−1)u)]=z−1+Oη(P⁻¹), with H the product of the three early powers. For terminal height at least two the previously audited inequality 0<z−t<3/t, together with t> E≥2P, gives t=z+Oη(P⁻¹). All error constants may depend on η and the fixed shape bound, not on the individual early or terminal heights.

Write P=Bn, Δ=An with positive coprime A,B. Denote by F the displayed two rational terms, omitting the integer −1 in the singleton case. Then

    9A²F = 3AB(A+B)n + B²k − 9B(A+B)
           ≡ B²(k−9) (mod A).

In particular 9A²F is an integer. If A does not divide k−9, the displayed congruence and gcd(A,B)=1 prove F nonintegral; its distance to the nearest integer is at least 1/(9A²). Actual integer t and the uniform error imply A≥cη√P for some positive cη, provided a physical candidate exists. This is a lower bound on the **reduced** numerator A; it gives no exclusion when A divides k−9, and it does not itself produce a candidate.

For the four menus (α,β,j)=(2,6,−2),(4,6,2),(4,10,2),(6,10,2), respectively,

    k−9 = m−20, m−10, m−14, m−16,     m∈{0,1,2,3}.

Thus 7≤|k−9|≤20. Every fixed rational slope Δ/P=A/B with reduced A>20 is eventually excluded in the stated interior, at arbitrary heights, since that fixed A cannot satisfy the growing lower bound. Smaller numerators are not asserted to survive: they must also satisfy all other exact conditions.

R367 derives prior exact inverse/lattice expansions and a square-root lower bound for offsets in a more restrictive two-hole G-core lane; its own text leaves proportional offsets open. This audit did not find the reduced-numerator conclusion there. The director's deduction uses that general style of expansion but the distinct interior normalization and numerator test; broader prior literature and the entire graph have not been exhaustively searched.

## Director's further positive correction

A subsequent director calculation adds the 1/P term and also eliminates fixed slopes in the previously exceptional numerator cases. Write θ=Δ/P, X=1+θ, let I2_i and I3_i indicate early height at least two and three, and

    h=1+2Σ(I2_i−c_i)+Σ(c_i²−2c_i I2_i+I3_i).

Then u=1+3/x+k/x²+h/x³+Oη(P⁻⁴). Direct symbolic expansion gives, after subtracting F and the singleton integer −1, the coefficient

    [(9X−k)²−3θ(3kX−h)−81·1_{e=2} θ⁴] / (27Xθ³)

of 1/P. For e=2 the correction is z−t=1/z+Oη(P⁻²)=3θ/(XP)+Oη(P⁻²), yielding the −81θ⁴ term; for e≥3 it is Oη(P⁻²), and the singleton correction beyond −1 is also Oη(P⁻²). Checking the finitely many height masks gives minimum h values 35,9,41,45 across the four shapes and k≤2. For 0<θ<1/5 the numerator is at least (9X−2)²−18θX−81θ⁴>0. On any fixed compact interval η≤θ≤ρ<1/5 the positive coefficient and Oη(P⁻²) error are uniform over all heights and shapes.

Consequently a fixed rational slope is eventually excluded even when F is integral: in that case t lies strictly between F−1_{e=1} and its successor for large P. If F is nonintegral, its fixed bounded denominator and convergence suffice as before. This is a fixed-ray exclusion with arbitrary prime heights; it does not exclude varying rational slopes or the regime θ→0. The latter requires a separate uniform error analysis.

## R367 transfer and the shrinking-slope extension

Independently checked December 8 against `threehundredsixtythird/four-outer-linear-excess.md`, `threehundredsixtyfourth/first-excess-recovery.md`, `threehundredsixtysixth/two-row-short-translates.md`, `threehundredsixtyseventh/uniform-cubic-offset.md`, and Thing 2's signed four-rigidity return. The latter's exact proper-core bank Y={0,1}∪[3,P−9]∪{P−7,P−6} is precisely [0,P−6] except 2,P−8. The current core has P≥1155, 105|P, deficiency six, four fresh bases at least P−2 and t>E; its four menus are R367's menus. Under the full earlier weird/rigidity hypotheses, the R365–R366 conclusions also provide 180≤Δ<ρP and 12|Δ, with ρ=(√37−5)/6. Hence the R367 conclusions transfer: P+Δ<201Δ³; and, for Δ≥21600, P+Δ<1201Δ². The associated computational coefficient certificate was not rerun for this audit.

R364's terminal comparison uses a different notation: its prefix P0 is the full three-block product P·H, its H0=E/2, and T0=1/[1−(1−3/P)u]=z. The actual excess identity yields t+1=(1−H0/P0)z when e=1 and z−1/z−H0/P0<t<z when e≥2, using t>E=2H0 and a deficient three-block prefix. These are actual physical inequalities, not a rounded terminal-height assumption.

For the director's shrinking-θ expansion, let D=L−(L−1)u, so D=L/z, θ=Δ/P and X=1+θ. The distinction matters: the unscaled denominator 1−(1−3/P)u equals 3D/P. With the previously defined k,h,

    D=(θ/X)[1+b1/Δ+b2/(ΔP)+O(1/(ΔP²))],
    b1=3−k/(3X),  b2=k/X−h/(3X²).

The bounded coefficient masks and fixed θ≤ρ make the error uniform for Δ→∞. Inverting through degree two leaves relative O(Δ⁻³) and absolute z error O(P²/Δ⁴). For e=2, the exact terminal equation gives z−t=1/z+O(1/z²+P⁻³); for e=1 the difference between t+1 and z is O(1/(PΔ)); for e≥3, z−t=O(P⁻²). All are smaller than the positive 1/P coefficient established above, whose magnitude is comparable to P²/Δ³, by a factor tending to zero uniformly as Δ→∞. Thus there are absolute constants c,C>0 such that for sufficiently large Δ,

    0 < t−F+1_{e=1} < C P²/Δ³.

The singleton correction is essential: t−F itself is negative for large Δ in that case. With P=Bn and Δ=An in lowest terms, 9A²F is an integer; therefore 9A²(t−F+1_{e=1}) is a positive integer. Combining its lower bound 1 with the displayed upper bound gives B²≥Δ/(9C), i.e. B≫√Δ. The claim is conditional on the exact physical input and holds uniformly in all allowed heights. It does not rule out the remaining varying rational slopes.
