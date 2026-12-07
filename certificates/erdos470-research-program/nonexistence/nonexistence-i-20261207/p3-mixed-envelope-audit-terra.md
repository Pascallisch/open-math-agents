# Mixed-height 3-block envelopes

Nonexistence I, 7 December 2026. The director supplied the three-11 mixed-height envelope; the four-101 frozen-core extension below is an independent application. Both use the director's weighted convex first-crossing lemma, independently audited in `convex-block-crossing-audit-terra.md`. No finite search was run. The statements concern actual odd strictly primitive abundant inputs at arbitrary positive excess, not only weird numbers.

Let N=3^a M, 3∤M. In either theorem below, assume a≥τ(M), select the first crossing of 2 under a saturated 3-block in the slope order of the weighted lemma, and write a selected tail block as r_i^{b_i}, D_i=∏_{h≤i}(b_h+1). A prefix certificate α∏_{h≤i}σ(r_h^{b_h})+1≤3^{τ(F)D_i}, where F is a frozen unitary core and α/β is 3σ(F)/(4F) in lowest terms, contradicts a≥τ(M). Indeed freeze that prefix and apply the weighted lemma to the suffix if the prefix occurs before the actual crossing; if it is the crossing use strict deficiency of the proper divisor 3^(a−1)FR. In both cases the physical reduced deficit gives

    3^a < α∏σ(r_h^{b_h})/[α∏σ(r_h^{b_h})−β∏r_h^{b_h}],

with a positive integer denominator, and the suffix lemma lifts the certificate to 3^a<3^τ(M). Consequently every prefix before and including the first crossing must fail the certificate. This is the exact shared-excess arithmetic; the choice of blocks need not follow increasing prime bases.

For any such tail, set u_i=log σ(r_i^{b_i}) and f_{b_i}(u_i)=log I(r_i^{b_i}). Sort by their actual slopes f'_{b_i}(u_i), as in the weighted lemma. These are negative and nondecreasing. For a reference list with logs v_i, if all actual prefix sums dominate all reference prefix sums, convex tangents and Abel summation give ∑ f_{b_i}(u_i)≤∑f_{b_i}(v_i). The proof of the block lemma establishes f_b''≥0 and this sign convention. All reference bases below are integers ≥2.

For the tails, if reference bases obey z_i≥3^{8·2^h}−1 at successive tail indices h=0,1,…, then

    ∑ 1/(z_i−1) ≤ [1/6559]·[6561/6560] < 1/3000,
    ∏ I(z_i^{b_i}) < 3000/2999.                                 (1)

The first bound uses 2^h≥h+1 and the second uses I(z^b)<1+1/(z−1) and ∏(1+x_i)≤1/(1−∑x_i).

## No 5 or 7 in M

Suppose every input r|M is at least 11. Then a<τ(M). F=1 gives α=3, β=4. Failure of all certificates implies ∏_{h≤i}σ(r_h^{b_h})≥3^{D_i−1}. For the first three virtual bases take z_i=11. Their actual factors dominate them separately. If fewer than four blocks cross, the whole index is <(11/10)^3<4/3, impossible. Moreover

    D_3−1 ≥ (7/3)∑_{i≤3}b_i,  and  12³<3⁷,
    ∏_{i≤3}σ(11^{b_i}) ≤ 12^{∑b_i} < 3^{D_3−1}.

The first inequality follows because D_3−1−(7/3)∑b_i is nondecreasing in each positive integer b_i and is zero at (1,1,1). For i≥4 set z_i=3^{D_(i−1)}−1. Since σ(z^b)≤(z+1)^b, each reference factor is at most 3^{D_i−D_(i−1)}. Thus every actual prefix sum dominates its reference counterpart, including prefixes after the first three. The reference index is strictly below

    (11/10)^3·3000/2999 = 3993/2999 < 4/3,

by (1), contradicting the physical first crossing. This independently confirms the director's mixed-height extension.

## A 5- or 7-block and a 101-rough remainder

Suppose M=q^b T, q∈{5,7}, b≥1, q∤T, and every prime of T is at least 101. Then a<τ(M), with no restriction on any exponent in T. Freeze F=q^b. Since I(q^b)<q/(q−1), β/α>16/15; also

    α ≤ 3σ(q^b) ≤ 3·8^b < 3^{2b+1}.                            (2)

The frozen core alone cannot saturate above 2. If the tail crossing occurs in at most four blocks, its index is <(101/100)^4<16/15, impossible. At the first four positions use virtual base 101; actual factors dominate term by term. Write D_4=∏_{i≤4}(b_i+1). For four positive heights,

    D_4−1 ≥ (15/4)∑_{i≤4}b_i,
    102<3⁵.

Together with (2), these imply α∏_{i≤4}σ(101^{b_i})<3^{(b+1)D_4}. Indeed 5∑b_i≤(4/3)(D_4−1), and

    (b+1)D_4 − [2b+1+(4/3)(D_4−1)]
      = (b−1/3)D_4−2b+1/3 ≥14b−5>0.

For i≥5 take z_i=3^{(b+1)D_(i−1)}−1. The absence of a certificate implies α∏_{h≤i}σ(r_h^{b_h})≥3^{(b+1)D_i}, and the virtual product is at most this same power by the first-four estimate and σ(z^b)≤(z+1)^b. Thus all actual log prefixes dominate the reference log prefixes. The reference index is less than

    (101/100)^4·3000/2999 = 312181203/299900000 < 16/15,

contradicting the crossing. This covers arbitrary b and arbitrary heights in T, including T=1 vacuously because then no abundance crossing occurs. It does not cover a cofactor containing both 5 and 7, or another prime below 101.
