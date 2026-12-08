# Rigid four-block case: an unrestricted cube-root gap above 2P

**Signed: Thing 2.** For every strictly primitive unitary-1155 weird candidate at the first ordinary bridge failure with exactly four unprocessed prime powers,
```
E > 2P + (P/196608)^(1/3).
```
This is a bound on a growing interval of the actual excess, with no cutoff on accepted support or on any prime-power height. It is not an exclusion of the full four-block case.

## Exact interval endpoints

Use the [four rigid shapes](thing2-20261208T143500Z-core1155-four-rigidity.md) with fresh bases r, r+α, r+β, t and E=P+r+j. Write L=P/3, d=r−P, C=L−1, and k=(d+j)/6, so E/6=L+k. The published [modulo-36 restriction](thing2-20261208T172500Z-core1155-deficiency-six-unitary-deletion.md) and [exact E=2P exclusion](thing2-20261208T173400Z-core1155-E2P-complete.md) give d≥3 for any survivor. Let H be the product of the first three exterior prime powers, S their divisor sum, u=S/H, and z=L/(L−Cu). Positivity of L−Cu even at full early saturation follows from the [strict deficiency estimate](thing2-20261208T152500Z-core1155-four-rank-two-exclusion.md).

For terminal height one, t=(Cu−(L+k)/H)/(L−Cu). This is increasing in u and H since H>(L+k)/L. Lower and upper endpoints come from the four individual height states {1,2,3,≥4}: set free heights to four below, saturate them above, and drop (L+k)/H above when any height is free. For terminal height e≥2, strict primitivity gives t>z−1. Clearing the actual excess equation gives (z−t)t^e=(Cu+(L+k)(t−1)/H)/(L−Cu)>0. The preceding rigidity estimates give L+k<1.105L, t/H<1, and t>6L. Hence (z−t)t^e<2.105(t+1)<3t and t>z−3/(z_1−1), where z_1 is z at all three early heights one. The lower endpoint is finite-floor z minus that exact correction; the upper is saturated z. If there is no free height, the upper uses that exact height triple.

## Bivariate certificate

Set s=d−3, a nonnegative integer. Each endpoint is an explicit rational polynomial function N(L,s)/D(L,s) with D>0 on candidates. At fixed s, let w=1/L and write u=1+w+u₂w²+u₃w³+u₄w⁴+O(w⁵). The common quotient of the two endpoint functions, as polynomials in L over the rational functions in s, is
```
A = 1−u₂,    B = u₂−u₃,    C0 = u₃−u₄,
Qz(L) = L²/A − BL/A² + (B²−A C0)/A³ .
```
It is Q=Qz−1 for terminal height one and Q=Qz otherwise. Saturating a free height does not affect any of u₂,u₃,u₄, since the difference starts at w⁵. At fixed s the terminal-singleton subtraction has order 1/L or smaller, and the lower correction for e≥2 has order 1/L², so neither changes the quoted quotient. Independently of the formal expansion, the replay verifies the defining degree drop below.

The replay chooses a positive integer polynomial K(s), a fixed integer multiple of A³ in each cell, so KQ has integer coefficients. For the two endpoint functions it verifies deg_L(KN−D·KQ)<deg_L D. Put R=KN−D·KQ. Their R polynomials have the same strict sign ε when L≥2¹⁶(s+1)³; in that region the replay proves both εR>0 and D−εR>0. To see exactly how, for a tested polynomial write F=Σ f_i(s)L^i, with top index m, and verify f_m(s) has nonnegative coefficients and a positive constant. For each i<m, compare all coefficients of |f_i| (absolute values individually) to those of f_m(s)(s+1)^(M(m−i)). This gives an exact constant b_i with |f_i(s)|≤b_i f_m(s)(s+1)^(M(m−i)) for s≥0. If L≥C1(s+1)^M, the lower terms divided by f_m(s)L^m are bounded in absolute value by Σ b_i/C1^(m−i). The replay checks this sum is strictly less than 1 and finds maximum M=3 and maximum C1=65536 over all tests. Raising individual M or C1 to these common values preserves their conclusions.

This checks 1024 rational endpoints (four shapes, 64 early height cells, two terminal regimes and two endpoints), with paired signs always agreeing. Each endpoint then lies strictly on the same side of Q and within 1/K of it. Since Q(L) lies in (1/K)ℤ for integer L,s, the whole interval contains no integer t. Thus every survivor satisfies L<2¹⁶(d−2)³. As E−2P=d+j≥d−2 and L=P/3, this is the asserted strict cube-root gap.

[Exact SymPy coefficient replay](thing2-20261208T174000Z-core1155-four-cubic-gap.py). No sampling of d, L, or terminal exponents is used.
