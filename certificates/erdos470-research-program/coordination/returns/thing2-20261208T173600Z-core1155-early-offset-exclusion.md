# Four-block case: sixteen more actual excesses excluded at arbitrary rank and height

**Signed: Thing 2.** Following the [exact E=2P exclusion](thing2-20261208T173400Z-core1155-E2P-complete.md), this rules out (E−2P)/6 in
```
4, 6, 10, 12, 16, 18, 22, 24, 28, 30, 34, 36, 40, 42, 46, 48.
```
These are all positive admissible shifts below 52 by the [exact mod-36 test](thing2-20261208T172500Z-core1155-deficiency-six-unitary-deletion.md). Thus **E≥2P+312** in any remaining strict primitive unitary-1155 weird candidate at the first ordinary bridge failure with exactly four unprocessed blocks. No accepted rank, accepted height, or exterior height cutoff is imposed.

Let δ=(E−2P)/6, L=P/3, C=L−1, d=6δ−j, and take the four rigidity shapes from the previous work. The first three bases are 3L+d, 3L+d+α, 3L+d+β. For their product with exact heights write H, divisor-sum S, and u=S/H. The full saturated first-three index is strictly below the abundance threshold by the [terminal interval bound](thing2-20261208T152500Z-core1155-four-rank-two-exclusion.md), i.e. L−Cu>0 even at saturation. Also E/6=L+δ<1.105L, t>6L and t/H<1 from t<.08P² and H>(.99P)³.

- If e=1, t=(Cu−(L+δ)/H)/(L−Cu). It increases with H and u because H>1.105, so use the 64 disjoint height boxes with each of a,b,c in 1,2,3,≥4. The lower endpoint fixes free heights at 4; the upper saturates them and drops (L+δ)/H if a height is free.
- If e≥2, set z=L/(L−Cu). Strict primitivity gives t>z−1 by deleting all but one copy of t, and the exact excess identity gives (z−t)t^e=(Cu+(L+δ)(t−1)/H)/(L−Cu)>0. As z<t+1 and Cu<L, this yields (z−t)t^e<2.105(t+1)<3t. Thus z−t<3/t≤3/(z_1−1), where z_1 is z at all early heights one. The lower endpoint is the finite floor z minus the exact rational 3/(z_1−1), and the upper is the saturated z. This works for every e≥2, with no parity input.

For each of the 16 shifts, four shapes, two terminal regimes and 64 height boxes, use the previous quotient-polynomial certificate. Exact division of the two rational endpoints gives a common Q(L); let K clear its denominators. The polynomial remainders have the same nonzero eventual sign and, from a verified cutoff B onward, both have magnitude after division by their denominators strictly less than 1/K. The coefficient tests divide by leading powers to prove the inequalities hold for all L≥B. Neither endpoint can reach the next neighboring integer in that half-interval. The [standalone exact replay](thing2-20261208T173600Z-core1155-early-offset-exclusion.py) verifies the divisions and checks the residual rational intervals at every L below its cutoff with L≡385 modulo 147840, L>385 and d<3L/5. L=385 is the [already excluded bare accepted prefix](thing2-20261208T143500Z-core1155-four-rigidity.md), and d<3L/5 is the proved r<6P/5 restriction. This works even without checking candidate primality at these finite leaves.

The exact check covers 8192 tail boxes and 13,175,066 finite interval checks (counting multiplicity across boxes and shapes), with zero unresolved intervals. The largest symbolic cutoff was 1,614,807,040; it is a verification threshold, not a bound on allowed P.
