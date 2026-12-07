# The equality λJ=D² at an ordered cubic and square

Adopt the definitions and positive-shift hypotheses of the [linear bound](linear-shift-two-block.md), with a=3, b=2 and λ>0. In the difficult range T≥16⁶B⁶ and C≤B³, the proof gives 0<H₀<p³ and q²≥p³. If D²≠λJ, the nonzero integral multiple H₀−λU=(D²−λJ)p³ is at most −p³: it is below p³ and λU is positive. Hence λU>p³. From

    Uq²=A(p⁴−1)+C(p−1)(q−1)

one gets C>p²q/(2λ) provided q²>2Aλp. This follows here from q>16B^(3/2), λq<Bp and p<2B. It yields T<2λpq C<2B p² C<8B³C. The remaining equality has gcd(D,λ)=gcd(A,B)=1, so λ=1, J=D² and

    B=Dp−1,     A=Dp−D−1,     q=(Dp−1)(p−1)−D².

Since q is odd, D must be odd and B must be even. In particular equality is impossible at the E942 construction's odd reduced denominator. This sharper bound is asserted only in the stated nonresonant region.

For the equality case take D=3. The quadratic q=3p²−4p−8 gives

    A=3p−4, B=3p−1, J=9, C=72p³−p²−297p−228.

Direct expansion proves the last formula using the geometric factors at p³ and q². For integer p≥37, q>p², A>2p, and 0<C<72p³. Both one-copy deletions are strictly below the level because Aσ(p³)>C and Aσ(q²)>C, interpreted as geometric factors if the bases are composite. At distinct prime bases these are actual rational divisor-sum crossings, and the attached exact check proves six-digit p and larger q examples, as well as the sharp p=29 case by trial division. The limits as an integer parameter p grows are

    T/B⁷ → 1/243,        C/B³ → 8/3,         T/(B⁴C) → 1/648.

Thus the B⁴C term has the right order in this geometric-factor model. Actual prime examples establish finite instances. Infinitely many simultaneous prime values, or realization by the abundancy σ(m)/m of an odd cofactor with the required ratio, have not been shown. For a physical odd cofactor, even B forces g odd, B≡2 modulo 4, σ(m) odd, and hence m square. When g=1, D=3 specifically requires σ(m)=2m−3 and p=(2m+1)/3. This is related to the [earlier deficiency-three square branch](../../../nonexistence/nonexistence-i-20261207/e2-deficiency-three-outputs-terra.md), but its terminal prime formula is different.

## Sharp lower bound for the shift on the equality branch

The numerator of the q-deletion is (D+1)(D²−2)+(2D²+2D−1)p−p². When D=1 the formula for q gives p(p−2), impossible. For odd D≥3 the strict deletion implies p>2D²+2D−1. For D≥5 we have p≥61 and q>p² by (D−1)p²−(D+1)p−D²+1>0. The exact expression for H₀ in the cited true-shift manuscript gives U=H₀>D(D+1)p². Consequently

    C > [D(D+1)p²q²−Ap⁴]/(pq) > D²p³ ≥ 25·61³.

For D=3, p≥29 and the increasing cubic in the previous section attains its minimum at the genuine prime pair p=29, q=2399. The reduced ratio is 83/86. This proves the sharp lower bound C≥1,746,326 for this equality with strict rational crossings.

For an odd physical cofactor m, the true excess is E=gC. The square condition strengthens this to E>5,674,525 for every such resonant (3,2) crossing. For D≥5 the preceding inequality suffices. For D=3 the odd integer h=m/g=(3p−1)/2 gives p≡1 mod 4, and q would be a multiple of 3 if p≡1 mod 3. Thus p≡5 mod 12. At p=29 or 41 the respective h=43 or 61 is prime and must divide g because m=gh is square. Every later eligible p≥53 has C≥10,700,366. Whether any of these crossing ratios is realized physically remains open. See the [independent proof and equality-case qualifications](../../../nonexistence/nonexistence-i-20261207/three-two-resonance-audit-terra.md).

Director derivation from the Terra II cubic identity, cross-checked by Terra II for the nonresonant inequalities. [Independent arithmetic checks](check-cubic-square-resonance.py)
