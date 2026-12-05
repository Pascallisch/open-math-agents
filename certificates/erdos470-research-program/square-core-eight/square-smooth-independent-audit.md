# Independent square 31-smooth core audit

Assume N is odd weird, its complete 31-smooth part y is a square, its only two distinct exterior prime bases are p<q, p≥524309, and E=σ(N)−2N is 6 or 18. All exponents of the exterior primes are arbitrary. Conditional on the earlier [one-exterior/31-smooth semiperfect theorem](smooth-one-exterior.md), the following necessary shape holds:

    y = 3^a 11^4 13^b 23^c 29^d 31^f,
    a≥12, b≥6, c,d≥4, f≥6,

with a,b,c,d,f even. This reproduces the requested support and lower bounds, and strengthens f≥4 to f≥6. It does not prove there is a compatible exterior-prime completion.

## Scope and input

The old smooth-core theorem makes y deficient: a nondeficient 31-smooth y is semiperfect, and a multiple of a semiperfect integer is semiperfect. Its exact derivation and earlier coverage are dependencies, not re-proved here. Since p,q≥524309 and I(r^e)<r/(r−1),

    2(524308/524309)^2 < I(y) < 2.

For any t|gcd(y,σ(y)), t divides both N and σ(N), hence divides E; therefore gcd(y,σ(y))|E. Also E cannot be a sum of distinct divisors of y: each is a proper divisor of N, and complementing the representation among all divisors yields a representation of N by proper divisors. None of these arguments assumes N itself square or fixes exterior exponents.

## Independent finite cover

Run `python -BI square_smooth_independent.py` in this directory; full output is `square_smooth_independent.out`. This program was written from the statement and arithmetic, without the director's scratch script. It enumerates all 2^10 supports from odd primes ≤31. Every positive exponent starts at two and is even. Each free coordinate is split into the current exact exponent and its disjoint tail ≥ current+2; fixed coordinates contribute the exact rational index and free coordinates contribute their strict saturation bounds.

A cell is rejected if its minimum index is ≥2, its saturated index is at most the strict lower cutoff, the minimum-exponent core already represents E, or the exact σ(p^e) of a fixed block is divisible by a supported prime not dividing E. The last test uses only a necessary gcd condition; it deliberately does not require full prime-power gcd information. Remaining cells are accepted only when the support equals (3,11,13,23,29,31), the 11 exponent is fixed at 4, and all displayed lower bounds hold. A recursion cutoff at exponent 20 on free coordinates is guarded by an `UNEXPLAINED` terminal: the receipt contains none, so no tail is silently discarded.

| E | All nodes | Low-index | Represented | GCD | High-index | Covered final cells | Unexplained |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 | 4226 | 895 | 512 | 484 | 653 | 81 | 0 |
| 18 | 3878 | 638 | 784 | 465 | 483 | 81 | 0 |

A simple check of the new f≥6, after obtaining the rest of the support and exponent-11=4: if f=2, saturate 3,13,23,29 to obtain the upper bound (11⁵−1)/(10·11⁴)·(993/961)·∏_{r∈{3,13,23,29}}r/(r−1), which is below the stated lower cutoff by

    1229095067998217569/19060726630459840386368.

If f=4, σ(31⁴)=954305=5·11·17351, so 11 divides gcd(y,σ(y)), impossible for E=6 or 18. Thus f≥6.

## Positive core control and sharpness

Take exponents (12,4,6,4,4,6). Exact values are

    y       = 6597196346312570092411689298095784329,
    σ(y)    = 13194348671959937679296923276705570855,
    2y−σ(y) = 44020665202505526455319485997803,
    gcd(y,σ(y)) = 1.

The core satisfies the strict interval and has no distinct-divisor representation of either 6 or 18. Thus all the exponent lower bounds, including f≥6, are simultaneously attained among cores satisfying the precise *necessary core conditions*. This is not an N, is not a claimed odd weird integer, and does not establish sharpness among actual completions. `square_smooth_controls.py` finds 270 cores in its small finite exponent box satisfying the interval and gcd condition for 18; the displayed control itself has gcd 1, so covers both E values.

The earlier square-core result in `../synthesis/combined.md` and `../nonexistence/two-exterior-half-threshold-audit.md` concerns exterior-prime cutoffs, exclusion of E10, and the strict-primitive exceptional half-threshold branches. This audit adds an independent necessary smooth support and an extremal core control; it does not replace those independent conclusions or imply strict primitivity.
