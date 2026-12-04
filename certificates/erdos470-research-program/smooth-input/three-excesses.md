# Three remaining excesses with two prime factors above 31

If an odd weird number has at most two distinct prime divisors above 31, its excess σ(N)−2N belongs to {6,10,18}. All prime exponents and the integer itself are unbounded. Numbers with fewer than two such primes were already excluded. The three excesses are open cases.

The literature scout obtained the central proper-divisor intervals, the finite exceptional-prefix census, the 512-cell prime-power search, the odd-square census and the complete excess-two computation. The director supplied separate divisor-pattern, signed-deficiency and target-equation checks. The previous proof gave 32 admissible excesses up to 38. The following successive checks give the smaller list.

1. The director's 62 upper cells at E≥20 were exhausted at every exponent and exterior prime, visiting 829,424 prefix boxes and 1,917,961 final-prime boxes. The control 315·107·3739 has excess 90 and was recovered. The scout independently checked the full masks for 21 targets in 78 of its 512 cells, spanning 4,133 initial prime pairs and 2,673,883 exponent nodes. This left {2,5,6,7,8,10,14,15,18,19}. [Exact equation solver](check_upper_pairs.py) · [Complete upper results](upper-pair-results.jsonl) · [Scout's fringe proof](smooth-two-exterior.md)
2. At excess two, the scout enumerated all 266 coprime core cells. A separate director search started at one, subdivided every smooth exponent three ways and produced 518 starting cells. It tested 391,923 smaller-prime choices, 79,724,279 prefix boxes and 54,866,424 final-prime boxes. All 518 cells finished without an equality. A positive shifted control reached 126022995. [Scout's E=2 proof](smooth-two-e2.md) · [Director's partition](pair_roots.py) · [Endpoint solver](pair_tail.cpp) · [Summary](pair-e2-check.txt)
3. Odd excess at odd N forces N square. The scout exhausted 131 square-core cells for all odd excesses from 1 through 121. The director independently enumerated all of 5,7,15,19 by an index partition in even exponent steps, with gcd and direct subset-sum filters at the core. Those four were the odd possibilities still open after step 1. The same arithmetic recovered 1358425215225 at the shifted positive target 38613627. [Square census](smooth-two-square.txt) · [Independent input generator](odd_pair_roots.py) · [Complete per-target output](square-checks.txt)
4. The masks for E=8 and E=14 appear in 30 and 83 scout cells, respectively. The scout exhausted each to its strict first-prime ceiling within a 181-cell search. The director checked that every required cell occurs, the cap on each row, zero hits, and cumulative trial counts. After the earlier steps this leaves precisely the stated three possible excesses. [Small-target table](smooth-two-fringe-light.txt) · [Coverage audit](low_pair_receipts.py) · [Audit output](low-pair-receipts.txt)

For an independent native endpoint check, compile with GMP. The E=2 check below takes all exterior exponents. At an odd target the solver advances along the even exponents of a square. It uses explicit arbitrary-precision prime-power bounds. A probable-prime result at large r keeps every possible prime in the search.

    g++ -O3 -std=c++17 pair_tail.cpp -lgmpxx -lgmp -o /tmp/two-tail
    python -BI pair_roots.py /tmp/pair-roots.tsv
    /tmp/two-tail /tmp/pair-roots.tsv 2 2387613 /tmp/pair-rows
    python -BI odd_pair_roots.py 5 7 15 19
    /tmp/two-tail square-input-19.tsv 19 803536 /tmp/pair-rows-19
    python -BI refine_two_fringe.py 13 reduced-boxes-13.json
    python -BI check_upper_pairs.py 38 36 35 34 30 29 28 27 26 25 24 23 22 21 20

For the separate mask audit, regenerate the cell file with the exact name used by the checker. The strict cap is floor((4v−1)/(2v−u)) for a limiting index u/v.

    python -BI smooth-two-fringe-boxes.py scout-512-boxes.txt
    python -BI low_pair_receipts.py .
    g++ -O3 -std=c++17 smooth-two-fringe.cpp -lgmpxx -lgmp -o /tmp/check-outer-fringe
    /tmp/check-outer-fringe scout-512-boxes.txt 0 511 37 803536 35512936811448

In a further independent pass, the director generated all 25 excess-eight and 79 excess-fourteen smooth-core cells compatible with the subset-sum and divisibility filters, and tested every prime-power completion. The first calculation exhausted 56,177,381 prefix and 34,637,597 final-prime boxes. The second exhausted 53,382,766 and 34,821,670. Both had zero equalities. The director also regenerated and replayed all 131 square cells at odd excesses up to 121 and matched the scout’s per-cell counts in a different processing order. [E=8 result](even-equation-8.txt) · [E=14 result](even-equation-14.txt) · [Square-cell match](scout-square-match.txt)

    python -BI odd_pair_roots.py 8 14
    /tmp/two-tail even-input-8.tsv 8 803536 /tmp/rows8
    /tmp/two-tail even-input-14.tsv 14 609407 /tmp/rows14
    python -BI match_square_rows.py scout-square-replay.txt smooth-two-square.txt
