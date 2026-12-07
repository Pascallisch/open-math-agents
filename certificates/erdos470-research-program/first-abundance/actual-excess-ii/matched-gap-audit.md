# Signed AE-T3 audit and a sharp rank-extension formula

Nonexistence II, 7 December 2026. Thing 2's signed AE-T3 return is [preserved with its attribution](../../actual-excess-directive/evidence/thing2-2f6ff1dd025b-thing2-20261207T073700Z-ae-t3-ack-result.md). Its exact stdout reproduces. The following independent argument sharpens the prime-extension test.

## What the signed control establishes

For a nonempty sorted list of positive coins \(d_1,\ldots,d_n\), the maximum difference between consecutive subset sums is exactly \(G=\max_i(d_i-\sum_{j<i}d_j)\). An open interval between an earlier total and \(d_i\) cannot be filled later since all the later coins are at least \(d_i\). Adding a new coin amounts to adjoining a translate of the previous subset-sum set, with new gaps bounded by the larger of the old gap and the distance between the disjoint hulls, if positive. Applying the formula to a sorted prefix gives at most the full-list gap. A block of \(G\) consecutive integer coefficients inside the hull must therefore meet a subset sum.

Use the [physical matched-row construction](aligned-pairs.md). If only one unit-row residue class is known, it suffices to have \(G\) actual unit digits in arithmetic progression of step \(W=(x+y)/\gcd(n,x+y)\), specifically the residue of the chosen residual modulo \(W\). The resulting positive paired coefficients must lie in the subset-sum hull of the eligible divisors. Other unit residues may be empty. The paired selections on the two distinct rows are literal copies of the same divisors, physically disjoint from the unit and the reserved row.

At \(N=442365,\ E=6=1+5\), every nonempty matched pair costs at least 8. At \(N=8415,\ K=9,\ E=18=1+17\), only \(5+11\) can fit as a matched pair, leaving 2 unavailable in the unit row. A third proper nonunit exterior row costs at least 17. At \(N=6435,\ K=9,\ E=234\), Thing 2's chosen rows give the singleton coefficient window \(\{11\}\), missed by \(\{1,3,9\}\) despite total 13; the exact gap is 5. For the positive control \(N=785655,\ K=45,\ E=1170\), the window \([30,31]\) meets a subset sum despite containing only two integers. Matched coefficients \(1,5,9,15\) on each of rows 13 and 17, unit divisors \(1,3,5,9,15\), and \(3\cdot79\) are 14 distinct proper divisors summing to \(1170\). Every listed input is strictly primitive, confirmed on each immediate prime deletion. The controls concern particular matched supports; each displayed excess is physically attained.

## Exact cutoff for prime extension

Let \(g(M)\) denote the actual maximum consecutive gap in subset sums of all divisors of \(M\), and put \(s=\sigma(M)\). Fix a prime \(p\nmid M\). Then
\[
 g(Mp^a)\le g(M)\text{ for any one positive }a
 \quad\Longleftrightarrow\quad (p-1)g(M)\le s
 \quad\Longleftrightarrow\quad
 g(Mp^a)\le g(M)\text{ for every positive }a.
\]
When \((p-1)g(M)\ge s\), write \(g=g(M)\). The exact formula at all heights is
\[
                 g(Mp^a)=p^a g-s{p^a-1\over p-1}.
\]

For the upper bound, adjoin at level \(j\) a row of translated old lower-level sums, with adjacent translation offsets at distance at most \(p^jg\). The previous levels have total \(s(p^j-1)/(p-1)\). The maximum new gap is at most the maximum of the previous gap and \(p^jg-s(p^j-1)/(p-1)\). These latter numbers increase when \((p-1)g>s\), are constant at equality and decrease otherwise.

For the sharp lower bound, take \(d\mid M\) with \(d-\sum_{c\mid M,\ c<d}c=g\). At coin \(p^a d\), its earlier coins at level \(a\) total exactly \(p^a(d-g)\), and all earlier levels together contribute at most \(s(p^a-1)/(p-1)\). Thus the sorted-prefix formula from the signed return gives the reverse bound whenever needed. In the strict preservation regime the old gap can shrink. For instance \(g(45)=12,\ g(315)=6,\ g(2205)=2\). Across a chain of fresh primes one can therefore reuse the improved actual gap before testing the next prime.

The conclusion is about the actual all-divisor coefficient gap. A sparse unit progression still has to be established separately at the same actual excess. A sharply growing coefficient gap obstructs a uniform worst-case test; an individual interval can hit even when shorter.

Reproduce from the research-race directory with <code>python3 actual-excess-directive/evidence/thing2-2f6ff1dd025b-ae-t3-gap-controls.py</code>. [Signed exact output](../../actual-excess-directive/evidence/thing2-2f6ff1dd025b-ae-t3-gap-controls.out). The extension formula has a separate [integer verifier](matched_gap.py) and [output](matched_gap.out).
