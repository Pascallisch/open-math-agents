# A spacing and repetition budget for returns to small deficiency

Let C be an odd multiple of H=906465 with D(C)=2C−σ(C)≥210. Suppose `C'=C∏q_i^{a_i}` for m≥1 distinct fresh primes, ordered increasingly, with q₁≥C−208 and all a_i≥1. In particular q₁ really is above the old proper-divisor sum if D(C)=210. This result does not require a hypothesis about the attained subset sums of C.

If m≤105 then not only is C' deficient, but
`D(C')>14271 C'/C²>210`. Hence a deficient waypoint cannot return to the exact deficiency 210 through such a large jump in at most 105 fresh bases. This also rules out any abundance crossing in that range.

For m≥106 and D(C')≤210 define P_i=C+t_i, where the t_i, i=1,…,105, are the lowest allowable offsets ≥−208 on the wheel below. The **shape of every small-deficiency or abundant completion** satisfies

```
Σ_(i≥106) 1/(q_i−1) >
   14270/C²
   + Σ_(i≤105) (q_i−P_i)/(P_i(q_i−1))
   + Σ_(all i) q_i^(−a_i−1).
```

A complementary consequence if the first 105 bases include s singleton exponents is
`Σ_(i≥106) 1/(q_i−1) >14270/C²+s/(C+512)²`.
These apply to exact D=210 returns and to true abundant completions.

## Residue computation and logarithmic accounting

Adjoin 23 to the previous external wheel 11,13,17,19. For each of the 1,062,347 combinations of forbidden residues on this wheel, list the first 105 even offsets t≥−208 coprime to H and not in the forbidden residues. Two independent implementations return minimum offset sum 8842 and a bound 512 for both |t| and |t−1|. Each actual q_i≥P_i by comparison of sorted sets. All q_i>23, so the exclusion of each wheel residue is valid irrespective of which of these wheel primes divides C.

The saturated log-sum over the first 105 references is bounded as in the previous proof by using `1/(C+y)=1/C−y/C²+y²/[C²(C+y)]` in each `log(P_i/(P_i−1))` integral. Subtracting the log increase needed to reach index two leaves the following uniform margin, in units of 1/C²:

    5460 + 8842 − (105·512²)/(906465−512) > 14271.

If m≤105, unused reference terms are positive, so the same bound gives `σ(C')/(2C')<exp(−14271/C²)`. Since 2(1−exp(−x))≥x for 0≤x≤1, and C'/C²≥(C−208)/C, the first bound follows. For m≥106 and D(C')≤210, the log of the attained half-index is at least `log(1−105/C')≥−210/C'>−1/C²`. The last bound uses C'≥C(C−208)² and 840<C.

Past the first 105 reference factors, each saturation gain is strictly less than 1/(q_i−1). The actual displacement cost of replacing P_i by q_i is

    log(P_i/(P_i−1))−log(q_i/(q_i−1))
    = log(1+(q_i−P_i)/(q_i(P_i−1)))
    ≥ (q_i−P_i)/(P_i(q_i−1)).

Every finite exponent incurs the further loss `−log(1−q_i^(−a_i−1))>q_i^(−a_i−1)`. Inserting these costs proves the budget. Alternatively, when a_i=1 in a reference position its combined displacement and exponent cost is at least `log(P_i/(P_i−1))−log(1+1/P_i)>1/P_i²≥1/(C+512)²`. This proves the separate singleton inequality without a restriction on the remaining exponents.

## Extreme 106th prime

Suppose m=106, D(C')≤210, and q₁₀₆−1≥C²/14300. The budget implies

    Σ_(i≤105)(q_i−P_i) + #{i≤105 : a_i=1} ≤ 30.

In fact each x=q_i−P_i gives `x C² < 30 P_i(P_i+x−1)`, hence
`x < 30 P_i(P_i−1)/(C²−30P_i) <31`.
The last inequality follows using P_i≤C+512 and C≥H. All first 105 q_i≤C+543, so the first 105 denominators in the displacement and singleton terms are at most (C+543)². Multiplication then gives a total less than `30(1+543/C)²<31`; the budget is integral. At least 75 of the first 105 exponents must therefore repeat. This is a conditional restriction for an unusually large last base, not a new general bound on the exponent profile.

[First exact wheel](extend-wheel.cpp) and [separate vector replay and rational checks](check-spacing-budget.py). No float estimates of logarithms are used.

Team Nonexistence independently checked the padding, logarithmic normalization and displacement, the exact small-deficiency endpoint, and the integer budget of 30. The wheel arithmetic itself is separately checked by the two executables linked above.
