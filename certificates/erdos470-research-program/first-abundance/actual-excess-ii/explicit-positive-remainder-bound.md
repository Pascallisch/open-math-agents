# Elementary explicit bound for the positive terminal remainder

8 December 2026, Nonexistence II. This is an explicit-constant continuation of the director's scaled-inverse argument, independently checked in `fixed-slope-numerator-independent-audit.md`. It uses only geometric-series majorants and the four fixed offset triples; no finite sweep or symbolic coefficient certificate is needed. The result is conditional on the established rigid four-block inputs: odd deficiency-six P, actual E=2P+Δ, first-three bases x+c_i with x=P+Δ and c among (2,4,8), (−2,2,4), (−2,2,8), (−2,4,8), terminal prime t>E, and the exact excess equation. In particular all bases are genuine primes and heights are positive. Assume Δ≥10^8 and 0<Δ≤P/5. Put θ=Δ/P, X=1+θ, and

    k=3+Σ 1_{a_i≥2}−Σc_i,
    F=P(P+Δ)/(3Δ)+[P²k−9P(P+Δ)]/(9Δ²).

Then, uniformly in all heights,

    (1/2) P²/Δ³ < t−F+1_{e=1} < 50 P²/Δ³.                 (1)

If P=Bn and Δ=An in lowest terms, 9A²F is an integer. The positive integer 9A²(t−F+1_{e=1}) and the right side of (1) therefore give B>√(Δ/450). This conclusion is conditional; it does not produce a candidate.

## Bounds on the early index

Write u=∏σ((x+c_i)^a_i)/(x+c_i)^a_i. With

    h=1+2Σ(1_{a_i≥2}−c_i)
       +Σ(c_i²−2c_i 1_{a_i≥2}+1_{a_i≥3}),

we have u=1+3/x+k/x²+h/x³+R4. Uniformly |k|≤11, 0≤h≤298 and |c_i|≤8. To see h≥0 without a mask computation, each c contributes at least c²−2c+min(0,2−2c), and adding 1 gives at least 9 for each of the four displayed triples.

For x≥1000, |R4|≤200000/x⁴. Indeed each positive-height index is bounded coefficientwise in the absolute power series by

    1 + y + y² + ··· = (1−8z)/(1−9z) ≤_coeff (1−9z)⁻¹,
    y=z/(1−8z), z=1/x.

The product is bounded by (1−9z)⁻³. Its tail from degree four, multiplied by x⁴, is below 200000 for x≥1000: its degree-four coefficient is 98415, and the remaining positive tail is less than 2000 at x=1000, decreasing thereafter. These inequalities concern coefficient majorants; actual height-dependent coefficients may have either sign.

Set L=P/3 and D=L−(L−1)u. Direct substitution gives

    D=(θ/X)[1+b1/Δ+b2/(ΔP)+r],
    b1=3−k/(3X),   b2=k/X−h/(3X²),
    |b1|≤7, |b2|≤111, |r|≤80000/(ΔP²)≤3200/Δ³.

Because P≥5Δ and Δ≥10^8, the absolute value of v=b1/Δ+b2/(ΔP)+r is at most 8/Δ. The geometric inverse identity, with |v|<1/2, yields

    1/(1+v)=1−b1/Δ−b2/(ΔP)+b1²/Δ²+R,
    |R|≤10000/Δ³.

For example, the omitted r costs at most 3200/Δ³, the mixed square costs at most 2·7·111/(5Δ³), and the inverse tail costs at most 2·8³/Δ³; the smaller squares and r cross terms fit in the remaining margin. Hence D>0 and z=L/D satisfies

    z=F+ G/P + err,   |err|≤4000 P²/Δ⁴,
    G=[(9X−k)²−3θ(3kX−h)]/(27Xθ³).

The coefficient F and G follow by algebraic multiplication, not an asymptotic limit. Since 0≤h≤298, |k|≤11, k≤2, 0<θ≤1/5 and 1≤X≤6/5,

    1 < G θ³ < 26.

The lower bound follows from ((9X−2)²−18θX)/(27X)>1; the upper follows from ((9X+11)²+3θ(33X+298))/(27X)<26. The denominator estimate also gives D≥θ/(2X).

## Terminal comparison and explicit margins

For e=1, t=z−1−(L+Δ/6)/(HD), with H the first-three prime-power product. All three bases exceed P and hence H>P³. As L+Δ/6≤(11/30)P and D≥θ/(2X), its positive final correction is at most 1/(PΔ), which is less than (1/25)P²/Δ³. For e≥2, the prior strict-deficiency and exact-excess comparison gives 0<z−t<3/t<3/(2P), which is at most (3/250)P²/Δ³ because θ≤1/5.

Thus, in both cases the terminal subtraction is less than (1/25)P²/Δ³, while the inverse error has relative size at most 4000/Δ≤0.00004. Combining these with 1<Gθ³<26 gives the safely rounded bounds (1). No claim is made that 10^8 or 450 is optimal. The arithmetic proof requires Δ≤P/5; the previously derived R365 low band lies inside that range, under its own stated G-core hypotheses.
