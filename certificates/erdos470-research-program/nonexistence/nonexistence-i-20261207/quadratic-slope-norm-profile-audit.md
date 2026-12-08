# Quadratic-slope corrected-norm test: one profile

December 8, 2026. The director proposed correcting the quadratic slope norm by rational affine terms and examining its next limit. This note tests one profile within the previously established same-core, actual-excess rigid four-block framework. It excludes an asymptotic subfamily, not all slopes or odd weird numbers.

Take early offsets (−2,2,4), all three early heights 1, terminal height e=1, and fixed quantization integer j=26. The early-index coefficients are k=−1, h=17 and 3h−k²=50. The director's limiting equation gives

    234 λ(1+λ)=50,    λ=(√2821−39)/78 ∈ (0,1/5).

This j passes the elementary parity and mod-3 restrictions: it is even and j≡2 (mod 3), compatible with t≡2 and L≡1 (mod 3). No claim is made that an actual candidate exists.

Set P=3L, Δ=E−2P, θ=Δ/P, W=(2P+Δ)/6, and let H and V=σ(H) be the product and divisor sum of the three early singleton primes:

    H=∏_{c∈{−2,2,4}}(P+Δ+c),
    V=∏_{c∈{−2,2,4}}(P+Δ+c+1).

The exact actual-excess equation yields t+1=(LH−W)/(LH−(L−1)V). Therefore the same integer j is the rational function

    j=[(LH−W)/(LH−(L−1)V)−L](3Δ+10)−9L(L−1).

Expanding this *exact* function at fixed θ gives, uniformly near λ,

    j=J₀(θ)+J₁(θ)/P+J₂(θ)/P²+O(P⁻³),
    J₀=50/[9θ(1+θ)],
    J₁=−(27θ³+954θ²+2130θ+1000)/[54θ²(1+θ)²],
    J₂=(297θ⁴+11664θ³+39600θ²+36300θ+10000)/[162θ³(1+θ)³].

Since J₀'(λ)≠0, the director's bounded-distance conclusion and expansion imply

    Δ=λP+s+u/P+O(P⁻²),
    s=−3(200668λ+289775)/282100,
    u=3(599590558027λ+97305680475)/153039250000.

Equivalently s=−J₁/J₀' and u=−(J₀''s²/2+J₁'s+J₂)/J₀', evaluated at λ. The displayed forms result from reducing powers of λ modulo 234λ²+234λ−50.

Let Q=234Δ(P+Δ)−50P², an integer. Reducing the coefficient of P in Q modulo that same polynomial gives

    234(1+2λ)s=−(47142λ+46725)/50.

Consequently the exact integer

    I=50Q+47142Δ+46725P

has the limit

    I → −3(77402637λ−48587150)/2500.

The limit is irrational because λ is irrational and its coefficient is nonzero. An integer sequence cannot converge to an irrational number. Thus no sequence of candidates in this specified profile with j=26 and P→∞ exists. The proof uses an actual rational terminal equation, not a fixed Pell norm inferred from an O(1) displacement. It does not give a numerical P cutoff; its Taylor constants are local to the fixed λ and profile.

## All positive fixed j for this profile

The same exact rational calculation works symbolically for every positive integer j. Let λ be the positive root of 9jλ(1+λ)=50 and Q=9jΔ(P+Δ)−50P². In the quadratic field, the coefficient of P in Q is αλ+β, where

    α=−(3609j+450)/100,    β=−30j−309/2.

Consequently I=100(Q−αΔ−βP) is an integer. Its limit is 100v, where

    v=−3[(456273j²+45000j)λ−7484850j+257500]/500000.

If λ is irrational, v is irrational for every positive j: the coefficient j(456273j+45000) is strictly positive. Thus there are **no exceptional positive j** in this irrational-limit argument for this profile. If λ is rational, the independently audited fixed-rational-slope square-root corridor excludes bounded displacement, as already supplied by the director's quantization theorem. For any compact positive slope band, that theorem bounds integer j, so taking a subsequence fixes j; hence this particular all-four-singleton height profile has no unbounded candidate sequence in the band. This does not settle slopes tending to zero or other height profiles.

The exact SymPy checker `check-quadratic-norm-profile.py` independently expands the physical rational equation, performs reductions modulo 9jλ²+9jλ−50, and asserts the displayed α, β and v formulas. Its calculation is symbolic, not a search over j. Existing prior all-singleton scopes have not been exhaustively reviewed; no novelty claim is made.
