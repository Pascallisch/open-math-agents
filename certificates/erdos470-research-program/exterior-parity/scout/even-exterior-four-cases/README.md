# Four even-exterior cases: independent bounded-prime replay

Assume N is odd weird, has exactly two distinct prime bases above 31, both to even positive powers, and E=6 or 18. Conditional on the four-way smooth-core and square-class cover in `../squareclass-even-exteriors.md` and the earlier p≥524309 reduction, no such N exists.

All accepted four-way cover cells have core support {3,11,13,23,29,31} and 11 exponent exactly four. For each (E,d), where N=d x², the core exponent parities and necessary lower bounds are:

| E | d | minimum exponents (3,11,13,23,29,31) |
|---|---:|---|
| 6 | 3 | (13,4,6,4,4,6) |
| 6 | 93 | (13,4,6,4,4,7) |
| 18 | 31 | (12,4,6,4,4,7) |
| 18 | 62031 | (13,4,6,5,5,7) |

The current check takes the entire product of those five unbounded parity rays, a generally larger set than the accepted 4-way cells, so no finer box may be lost. No director scratch program was used.

## Bounds on exterior primes

Let U=I(11⁴)∏_{r∈{3,13,23,29,31}}r/(r−1). For p<q with p≥524309, all exponent indices satisfy I(r^e)<r/(r−1); abundance gives U·p/(p−1)·q/(q−1)>2. Hence

    q < 2/(2−U·524309/524308)
      = 19737008772096/11481553 < 1719020.

Also U·(803536/803535)^2<2, and this upper factor decreases with p, so p<803536. The replay sieves through 803536 inclusive; the endpoint is even. These are derived independently from the universal fixed support and 11⁴, not from the earlier square-core calculation.

## All-height arithmetic

`setup.py` partitions each of the five core exponents into fixed parity-compatible values and a tail at the first r^(e+1)≥10²⁵. Exact fixed σ-blocks that would force a prime in the core other than 3 into gcd(N,σ(N)), or would individually force v3≥3, are discarded. This deliberately uses gcd(N,σ(N))|18 as a common necessary condition: for E6 this is safe because N is odd and every odd divisor of 6 divides 18. No pruning treats an unbounded tail as fixed. The setup lists the exact index lower and saturated upper bounds rounded outward in 10^−18 units.

`cover.cpp` scans all 20,820 primes in the safe p interval, splitting neither even exterior exponent into individual values: both start at 2 with saturated upper index. It uses exact unsigned 128-bit fixed-point multiplication with outward rounding and analytically bounds q by integer inequalities, then checks every prime q in that interval through 1719019. Since N exceeds 18·10^18, a solution has 2<I(N)<2+10^−18. Coarse intervals that cannot meet this target are rejected. The prescribed exact p²q² planted rational-index control requires the scanner to visit the specified p=524309, q=524341 and both even-exterior classes; an index-1.8 negative control must fail. These are interval controls, not actual odd weird examples.

`refine.py` rechecks each coarse survivor with exact rational core and exterior index intervals and the stronger ceiling 2+18/Nmin. `resolve.py` splits the largest remaining saturation gap into an exact exponent and a tail incremented by 2, for both core and exterior coordinates. It prunes only by exact rational index or fixed-block gcd; unresolved guards are explicitly recorded. Every terminal branch is resolved without witness. The use of E≤18 rather than exact E deliberately enlarges the target interval.

| E | d | core boxes | p tests | coarse hits | exact-box roots | exact nodes | unresolved / witnesses |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 8640 | 179884800 | 247 | 153 | 401 | 0 / 0 |
| 6 | 93 | 4320 | 89942400 | 104 | 94 | 294 | 0 / 0 |
| 18 | 31 | 5760 | 119923200 | 142 | 112 | 372 | 0 / 0 |
| 18 | 62031 | 1728 | 35976960 | 10 | 0 | 0 | 0 / 0 |

The accepted starting boxes and square-class constraints are a prerequisite, not independently reproved in this calculation. This is an internal computational audit; a distinct terminal replay remains useful. It does not settle odd weird numbers with other exterior parity patterns, more exterior primes, or outside the inherited cover.

## Replay

From this directory, with Python 3 and a C++17 compiler:

    python -BI setup.py
    g++ -O3 -std=c++17 cover.cpp -o cover
    for d in e6d3 e6d93 e18d31 e18d62031; do
      (cd "$d" && ../cover >cover.out 2>controls.out && python -BI refine.py >refine.out && python -BI resolve.py >resolve.out)
    done

Each case has controls.out, cover.out, hits.txt, refine.out, survivors.txt, resolve.out, unresolved.txt and witnesses.txt. The coarse `q_nonempty_intervals` counter measures an unfiltered integer envelope, not survivors.
