# Bounded-offset shell and a single very large terminal

This is a conditional consequence of the estimates already recorded in `../hundredthirteenth/late-pair-and-105-shell.md`, not a new exclusion of the 105-total-prime shell there. Let W≥140289176831443395 have deficiency 210. Let H=W∏_{i=1}^{105}(W+c_i)^{a_i} be deficient, where the bases are distinct primes, the c_i are distinct even integers in [−392,40872], and a_i≥1. Assume a fresh terminal prime q≥W², of arbitrary positive exponent, makes Hq^a abundant. Use exactly the original note's expressions

    log(I(H)/2)=A₂/W²+A₃/W³+R,
    A₂=−5460−Σc_i−b₁,
    A₃=−385840+Σc_i²−Σc_i+2Σ_{a_i=1}c_i−b₂,
    |A₃|<2·10¹¹, |R|<2·10²¹/W⁴.

The first coefficient is integral. H deficient excludes A₂≥1 by these explicit bounds; the original distinct-offset variance argument gives A₃≥206955 when A₂=0, so that case too would make H abundant. If A₂≤−2, the maximum saturated terminal contribution −log(1−1/q)≤−log(1−1/W²) cannot overcome the negative leading term, using the stated W₀ and remainder bounds. Consequently A₂=−1.

This gives Σc_i=−5459−b₁. Distinct even offsets give Σ(c_i−mean)²≥105(105²−1)/3. Using c_i≥−392 and b₂≤105−b₁,

    A₃ ≥ 105(105²−1)/3 + (5459+b₁)²/105
          −385840 +(5459+b₁) −784b₁ −(105−b₁)
       ≥ 22898716/105 > 218083,

where the minimum over integer 0≤b₁≤105 is at 105. Put u=−log(I(H)/2)>0. The existing |A₃| and R bounds yield

    W⁻²(1−2·10¹¹/W−2·10²¹/W²) ≤ u
       < W⁻²(1−200000/W).

For S=σ(H), d=2H−S, the exact identity S/d=1/(e^u−1) and the elementary exponential inequalities therefore place a repeated strictly crossing terminal in the explicit window

    W²+200000 W < q < W²+400000100001 W.

The upper bound alone, with the same generous coefficient, applies to any terminal exponent through q<1+S/d. The positive lower-offset bound uses strict first crossing with a≥2, which forces q=floor(S/d)+1. These are broad necessary bounds; they do not exclude a prime in the interval. The arithmetic inequalities and lower A₃ bound were independently checked using exact fractions.

## Exact terminal arithmetic

The stronger pre-existing local result is `../existence/terminal-strict-inverse.md`: for a≥2 and strict deficiency of Hq^(a−1), write R₀=S mod d. Then q=floor(S/d)+1, R₀>0, and R₀q^(a−1)<S<R₀q^a; this is necessary and sufficient for terminal abundance and strict terminal deletion and allows at most one a. It gives an exact rational alternative to approximating a delicate threshold by decimal or Taylor bounds. `../nonexistence/duet-0646-review.md` records the earlier uniqueness in the same form.

For a singleton terminal and prescribed actual excess E, the exact identity is E=S−dq. Define T=S−dW². Then

    q=W²+(T−E)/d,    d | T−E,

and because W,q are odd the displayed integer offset is even. Also gcd(S,d)=gcd(S,2H) divides E, so dividing T,E,d by that gcd gives a smaller exact denominator. The sign and parity checks are necessary; no general small denominator or improved uniform separation follows merely from bounded c_i. For a repeated terminal, this linear E formula does not apply.

The closest exact W+c project antecedent is `../nonexistence/three-g-extensions.md`, which uses explicit saturation numerators for bounded offset triples and an exact leading-coefficient sign, not this 105-block shell. Two-exterior-prime product inversion occurs in `../existence/coprime-three-five-squarefree-six.md`. No external priority assertion is made for the present conditional bounds.
