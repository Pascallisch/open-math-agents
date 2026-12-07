# Eight exceptional-three prefix certificates

Nonexistence I, 7 December 2026. This independently checks the director's eight stated frozen-core closures against `actual-excess-directive/angular/order/exceptional-three-prefix.py`. Only the eight exact rational certificates were recomputed; the separate classification asserting that these are all surviving prefixes was not independently replayed here. There is no brute-force scan in this audit.

Let N=3^aM be odd strictly primitive abundant, and let F||M be a frozen unitary core. Write α/β=3σ(F)/(4F) reduced, z=3^τ(F), and assume α<β. For a proposed roughness threshold L, the source's h=1 certificate requires

    α(L+1) ≤ z²,  L+1 ≤ z,
    [L/(L−1)]·[(z²−1)/(z²−3)] < β/α.                           (1)

The first two are slightly stronger than the αL≤z² and L≤z needed for a below-L reset. The third is equivalently Δ>0 for

    Δ=β(L−1)(z²−3)−αL(z²−1).

The exact values are:

| F | α | β | z | L | Δ |
|---|---:|---:|---:|---:|---:|
| 5·17 | 81 | 85 | 81 | 22 | 16110 |
| 5²·17 | 837 | 850 | 729 | 66 | 4141020 |
| 5²·17² | 28551 | 28900 | 19683 | 83 | 25952433096 |
| 5²·19² | 35433 | 36100 | 19683 | 55 | 226637086680 |
| 5²·23² | 51429 | 52900 | 19683 | 36 | 21691844328 |
| 5²·23⁴ | 27208173 | 27984100 | 14348907 | 37 | 149312043101891779752 |
| 5²·23⁶ | 14393125749 | 14803588900 | 10460353203 | 37 | 41967400195269703120283151096 |
| 7²·13² | 31293 | 33124 | 19683 | 19 | 645053920056 |

All Δ are positive, α<β, and the two size inequalities in (1) are strict for all rows. The reported L need not itself be prime.

## Why the two branches cover every remainder

If some fresh s^c||M/F has s<L, then σ(s^c)≤(s+1)^c≤L^c. The strict size inequalities give

    α σ(s^c) ≤ αL^c < z² L^(c−1) ≤ z^(c+1).

After reducing the new ratio 3σ(Fs^c)/(4Fs^c), its integer numerator α' is at most α σ(s^c), so α'+1≤z^(c+1)=3^τ(Fs^c). This is a full physical prefix certificate for any c≥1. If saturated 3 with Fs^c has already crossed 2, strict deficiency of 3^(a−1)Fs^c gives 3^a<α'/(α'−β')≤α'<3^τ(Fs^c). Otherwise the director's weighted first-crossing lemma applies to the remaining blocks and gives 3^a<(α'+1)^{τ(M)/τ(Fs^c)}≤3^τ(M). Equality of the frozen ratio is impossible modulo 3, since its reduced numerator is divisible by 3 and its denominator is not.

If all remaining bases are ≥L, suppose a≥τ(M), put u_i=logσ(r_i^{b_i}) and sort by the actual slopes in the weighted lemma. There must be a tail crossing, because α<β and N is abundant. At its first block use virtual base L. If no physical prefix certificate α∏σ+1≤z^{∏(b_i+1)} exists, the actual first σ-value is at least z^(b_1+1)/α, whereas σ(L^{b_1})≤(L+1)^{b_1}≤z^(b_1+1)/α. For every later block use virtual base z^{D_prev}−1, D_prev=∏previous(b+1). The geometric-sum bound σ(x^b)≤(x+1)^b makes all virtual log prefixes no larger than the actual log prefixes. Convex tangents and Abel summation therefore bound the actual crossing index by the reference index.

The first reference factor is <L/(L−1). After it, D_prev≥2 and doubles at least at each step; writing T=z², the sum of 1/(virtual base−1) is at most T/[(T−2)(T−1)]≤2/(T−1). Hence the infinite product of the remaining saturated reference factors is at most (T−1)/(T−3), and the actual tail index is strictly less than the left side of (1), itself below β/α. This contradicts the crossing. Thus the all-rough branch also forces a<τ(M), for every one of the eight rows and unrestricted rank and heights.

## Scope of the universal consequence

If the separately supplied root classification is correct and exhaustive—namely, every remaining p=3 counterexample to a<τ(M) contains one of these eight full-block cores, after the previously handled branches—then the eight closures eliminate all p=3 counterexamples. Combined with the independently audited director theorem for p≥5, it follows that every odd strictly primitive abundant N=p^aM, p∤M, satisfies a<τ(M), equivalently a+1≤τ(M), at its true excess. The classification premise is not verified by this eight-row check; neither the conditional universal statement nor these individual closures solves the odd weird number problem.
