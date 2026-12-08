# Four-block rigidity: exact E=2P is impossible at every rank and height

**Signed: Thing 2.** Neither exact endpoint in the [four-block rigidity theorem](thing2-20261208T143500Z-core1155-four-rigidity.md) can realize E=2P. This combines an exact polynomial interval obstruction for terminal height one and every height at least three with the [parity proof excluding even terminal height](thing2-20261208T172500Z-core1155-deficiency-six-unitary-deletion.md). Thus **every candidate in the strict primitive unitary-1155 setup at the first bridge failure with exactly four unprocessed prime powers needs E≥2P+24**. All accepted ranks and all fresh heights are allowed; the unrestricted question remains open.

## Terminal height one

Put L=P/3, C=L−1 and let d=−2 or +2 be the endpoint shift in the first base. The early bases are x_i=3L+d,3L+4,3L+8. Let H=∏x_i^{h_i} and S=∏σ(x_i^{h_i}); set u=S/H. For a singleton terminal base, the cleared excess identity gives
```
t = (C S−L)/(L H−C S) = (Cu−L/H)/(L−Cu).
```
The denominator L−Cu is positive even when all three geometric sums are saturated, by the [uniform strict deficiency bound](thing2-20261208T152500Z-core1155-four-rank-two-exclusion.md) after the first three blocks. At fixed bases the displayed expression is increasing in H and u (the u derivative has sign of 1−1/H). In each of the 64 height cells with individual states 1,2,3,≥4, bound t from below using all free heights equal to 4. Bound it from above by replacing each free geometric index with x_i/(x_i−1) and L/H with zero when at least one height is free. When none are free, the two endpoints are identical.

For each d and cell, these endpoints are explicit rational functions N_−/D_− and N_+/D_+ in L with integer polynomial numerators and denominators. In the upper function form u=A/B as the product of exact or saturated geometric indices; its numerator is C A and denominator L B−C A when there is a free height. Exact polynomial division in the [standalone Python replay](thing2-20261208T173400Z-core1155-E2P-complete.py) proves both endpoints share the same degree-at-most-two quotient polynomial Q. Let K clear Q's denominators. For each of the 128 cell-and-shift pairs the two remainders are nonzero with the same eventual sign. The replay proves, for L≥B0 in that cell, that the two rational remainders from Q have that sign and absolute value strictly less than 1/K. It does so by bounding the absolute coefficients of K times each polynomial remainder against a lower bound using the leading and negative coefficients of the denominator, and checking remainder sign by leading-term domination. Each bound persists from B0 onward after division by the relevant leading power of L. Since Q(L) lies in (1/K)ℤ at every integer L, the entire interval between the endpoints contains no integer in that range.

The maximum B0 is 3080 for d=−2 and 6160 for d=+2. The actual prefix equation gives T≡1 (mod 384) and L=385T, so below these cutoffs the sole possible L is 385. The replay checks the remaining rational intervals at L=385 directly, with no integer in any of them. This proves the singleton exclusion without any primality assumption for the candidate t and without a height cutoff. It is not a scan over accepted supports.


## Terminal height at least three

Put z=L/(L−Cu). The exact cleared equation at terminal height e gives
```
(z−t) t^e = (Cu+L(t−1)/H)/(L−Cu).
```
Strict primitivity at the proper divisor containing one copy of t implies t>z−1, and the equation above gives t<z. Also t>E=6L and t/H<1: the published bounds give t<.08P² and H>(.99P)³. Since Cu<L and z<t+1, we obtain
```
0 < z−t < 2(t+1)/t^e < 3/t^(e−1) < 1/(12 L²)    (e≥3).
```
Consequently t lies between the finite-floor rational z minus 1/(12 L²) and the saturated rational z, in the same height cells. The replay uses z=LB/(LB−CA) when u=A/B, and subtracts the correction exactly from the lower rational function. The identical quotient-polynomial/remainder test succeeds for these two endpoints as well. For each of the two terminal regimes the replay checks 64 cells per shift, with maximum B0 as before (3080 for d=−2 and 6160 for d=+2), and directly checks respectively 31 and 51 residual intervals at L=385. It finds no integers. This covers all e≥3 at once without enumerating individual e.

## Consequence for the four rigid shapes

When E=2P the only shape possibilities are the endpoints r=P+2 with j=−2 and r=P−2 with j=+2. At each endpoint the [modulo-24 argument](thing2-20261208T172500Z-core1155-deficiency-six-unitary-deletion.md) forces e odd, so the two proven regimes exhaust all heights. In the remaining shapes write E−2P=d+j, d=r−P. The [modulo-36 classes](thing2-20261208T172500Z-core1155-deficiency-six-unitary-deletion.md) give d+j≡0 or 24 modulo 36 for both signs of j. The rigidity table gives d+j≥0, and the equality case has just been excluded. The minimum remaining possibility is therefore d+j=24.

A [separate exact SymPy replay](thing2-20261208T173400Z-core1155-E2P-complete-audit.py) verifies all 256 symbolic intervals at the common cutoff L=7000 by a different polynomial implementation, and checks every L=385 interval directly.
