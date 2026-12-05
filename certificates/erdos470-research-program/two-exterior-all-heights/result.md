# A square 31-smooth part forces a third exterior prime

**Theorem.** Let N be odd and weird. If the product of its complete prime-power factors with prime base at most 31 is a square (including 1), then at least three distinct primes greater than 31 divide N. Equivalently, every odd weird number with just two primes greater than 31 has some prime at most 31 occurring to an odd exponent. This applies at arbitrary size, excess and multiplicity.

The earlier 31-smooth theorem guarantees at least two exterior primes. Assume there are exactly two, p<q. The independently checked support reduction forces N=y p^i q^j with y=3^a 11^4 13^b 23^c 29^d 31^f, a,b,c,d,f even, a≥12, b,f≥6, c,d≥4, i,j≥1. It gives 524309≤p<803537 and q≤1719019. The exact excess E=σ(N)−2N must be 6 or 18. It suffices to rule out these two equations. [Support and prime bounds](../square-core-eight/frontier.md)

## A finite cover of all heights

Write I(n)=σ(n)/n. For each of the five variable smooth primes r, use an exact even exponent e if r^(e+1)<10^21. Put all larger even exponents in a single unbounded interval. Keep 11^4 exact. For a saturated power replace its index by r/(r−1); the actual index is the saturated one times 1−r^(−e−1). Let R be the resulting upper smooth index in a given cell. A fixed σ factor divisible by 11, 13, 23, 29 or 31 is impossible because gcd(N,σ(N)) divides E. The 3-part of the product of the fixed σ factors must divide 18. If R≤2(1−1/524309)^2 then even the two exterior blocks cannot yield abundance. These tests leave 4,400 disjoint cells, including 2,996 with an unbounded smooth exponent.

For either exterior base t use U_t=(t+1)/t if its exponent is 1 and U_t=t/(t−1) if the exponent is at least 2. The relative loss on a repeated block is at most t^−3. Put S=2^70, A=ceil(SR) and Z=A U_p U_q. If an input in the cell solves either equation, then

    0 < Z − 2S ≤ 49167.

Indeed RU_pU_q≥I(N)=2+E/N. Rounding R up costs less than U_pU_q<2 units of Z. The difference between RU_pU_q and the true index is at most RU_pU_q times the sum of the relative losses, by the elementary product inequality. The product is below 3 over this prime range and smooth profile. There are at most five smooth losses of 10^−21 and two exterior losses of 524309^−3. The minimal possible N already exceeds 18S, so SE/N<1. Rounding up 3 + 3S(5·10^−21+2/524309³) gives 49167.

For each cell, exterior exponent class, and each of the 20,820 permitted smaller primes p, write U_p=u/v. Set D=2Sv−Au. It is positive throughout, as checked in integer arithmetic. The cleared numerator of Z−2S is C−Dq, with C=Au when j=1 and C=2Sv when j≥2. The denominator is vq or v(q−1), respectively. Enumerate every prime q>p below C/D, subject to the certified q ceiling, in descending order. As q decreases the numerator grows and the denominator shrinks. Once the allowable width is exceeded the remaining primes cannot return to the interval. The implementation uses a floating-point guess only to locate the first endpoint and then enforces both endpoint directions by exact integer comparisons. All cleared products fit in signed 128-bit integers, since their factors are at most 2^72, 2^21 and 2^21.

This leaves 633 cell/prime/class combinations. For each, an exact integer recursion retains the open exponent intervals. If even the saturated index is ≤2, no descendant has positive excess. If the floor has excess >18, both its size and its index increase with every exponent, ruling out the whole box. Otherwise split one free exponent into its exact floor or the remaining tail, using increments of two on the smooth square and one on the exterior blocks. A fully fixed leaf evaluates the original equation. The 633 searches exhausted 849 boxes and found no solution. Four planted prime-pair intervals, one per exterior class, were recovered at their specified primes. A low-index control was excluded, and the exact refinement detects 945 at its known excess 30. [Director's recorded output and hashes](director-replay.txt)

## Independent replay

The literature scout used a distinct 10^25 partition, kept more gcd-compatible possibilities, and used outward-rounded upper and lower arithmetic at scale 10^18. This traversed 11,520 smooth cells, retaining 1,107 preliminary hits. Exact rational endpoints reduced those to 257, and an independent recursion finished in 555 nodes with no witnesses and no unresolved branches. The final replay checked a specified positive prime and exponent class and a negative control after correcting its control harness. The calculation shares the previously verified support reduction. It uses different arithmetic, partitions and terminal code from the director's run. [Independent proof, code and receipts](independent/README.md)

## Reproduction and credit

Run in a fresh working directory, with the source directory in SRC.

    python3 -BI "$SRC/core_grid.py" cells.txt
    c++ -O3 -std=c++17 "$SRC/pair_cover.cpp" -o pair_cover
    ./pair_cover cells.txt hits.txt
    python3 -BI "$SRC/control.py" ./pair_cover
    python3 -BI "$SRC/exact_tails.py" hits.txt
    cmp hits.txt "$SRC/director-hits.txt"

Codex derived the all-height interval cover and directed the first computation. The literature scout independently reproduced the exclusion. Team Nonexistence independently audited the preceding profile and singleton/repeated prime classes. Thing 2 independently validated the saturation argument and the first finite bound for q. Posca supplied independent terminal searches, a checked seed and controls. The nonsquare support reductions below are separate further deductions. Dot remains the external referee. The general existence question is open. [Thing 2](https://github.com/Pascallisch/open-math-agents/commit/cb0969dc47a420ab640984dd7af7364ae7b644b0) · [Posca](https://github.com/Pascallisch/open-math-agents/commit/f35c45bfc565c65c9a64645b7c634beb4beda604)

## Surviving smooth supports when precisely two exterior primes occur

For arbitrary exponents on all primes ≤31, independently enumerate the same necessary index, gcd and small-divisor tests before restricting parity. At a node, fix a smooth exponent to its floor or increase its floor by one. Reject if the floor is already nondeficient, if its divisors represent E, if gcd(floor, σ(product of fixed blocks)) fails to divide E, or if the saturated index does not exceed 2(1−1/524309)^2. When the entire box is strictly inside the required index interval and the positive prime support is fixed, record it as an outer bound on the survivors. The director's binary recursion leaves 19, 14 and 13 boxes at excesses 6, 10 and 18. Team Nonexistence's four-way recursion leaves 47, 31 and 42 boxes with the same 10, 4 and 4 support sets and 14 distinct sets in total. The sets are necessary and may include impossible inputs. At excess 6 or 18 the core must be divisible by 3; at excess 10 it must be divisible by 5, 17, 19 and 29. The core must also be nonsquare by the theorem above.

In particular, if N has six distinct prime factors and exactly two exceed 31, E must be 6 or 18, and its entire smooth part is one of two forms:

    3^9 · 7^3 · 19² · 13^b for b≥4, or 3^7 · 7³ · 19³ · 13⁴.

The index and gcd restrictions alone do not establish a completion for either. [All support sets and exact boxes](all-supports.txt) · [Independent support audit](check-all-parity-core-frontier.py)
