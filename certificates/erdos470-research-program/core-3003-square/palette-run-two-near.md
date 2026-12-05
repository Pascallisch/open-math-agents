# One consecutive run and two extra primes at distance at most 2,000

For the stationary square equation \(22022B-22021\sigma(B)=1\), no support of rank 410 through 818 in the full palette \((9\,018\,009,18\,034\,354]\) consists of one consecutive prime run and two other primes \(p<q\) with \(q-p\le2000\). All positive even exponents are included. The structural reduction to this palette applies to the two-large-exterior-prime branch of the \(3003^2\) family.

The independent replay starts from all 549,830 primes. The 224,630,571 consecutive runs have lengths 408 through 816. There are 66,910,780 pairs of primes at distance at most 2,000 in the full palette, making 15,011,792,363,911,518 labeled placements after requiring both primes to be fresh. The latter count sums the exact pair counts in the prefix and suffix outside each run. Even the shortest possible run spans more than 2,000, so a permissible pair cannot straddle it.

At scale \(L=4\cdot10^{25}\) the code stores \(\sum_{j=1}^3\lfloor L/(jp^j)\rfloor\) per prime. Its error against \(L\log(p/(p-1))\) is positive and smaller than 4, by the geometric bound on the Taylor tail. The six-term weight of \(22022\) similarly has error below 7. For a true support of rank \(k\) and defect \(D\), \(0<D<k/V^3\) gives \(0<-\log(1-D)<k/(V^3-k)\). Thus the sum of all rounded weights is inside the outward interval used in the C++ program. Two-term endpoint bounds select 821,834 possible runs. For each run one monotone comparison bounds \(q\) from below and another bounds \(p\) from above. The gap cap supplies the lower bound on \(p\); binary search in the remaining sorted weights of \(q\) enumerates every permissible pair. The search produced 425 hits, of which 423 use two fresh primes. All 423 distinct supports pass the exact rational saturation inequality.

For each of the four possible square-status choices on \(p,q\), the Python checker varies the number \(n\) of squared run primes. It brackets their total reciprocal cubes by the sum at the \(n\) largest and \(n\) smallest eligible run primes. At scale \(10^{50}\) each reciprocal cube is rounded down by less than one unit, both error bounds on \(D-U\) are rounded outwards, and the defect uses the exact radical and totient products. If \(\ell\mid r^2+r+1\) for a squared input \(r\), the equation forces \(22022B\equiv1\bmod\ell\). Since \(B\) is a square, \(\ell=3,7,13,31\) each obstructs this status when it divides \(r^2+r+1\). Here 7 and 13 divide 22022. At 3 and 31 its quadratic character is negative.

| Restrictions on squared bases | Supports remaining |
|---|---:|
| Exact saturation only | 423 |
| Reciprocal cubes, four choices on the fresh pair | 69 |
| Also test output divisor 3 | 4 |
| Also test 7 | 2 |
| Also test 13 | 1 |
| Also test 31 | 0 |

The four rows after divisor 3 had ranks 430, 548, 690 and 715. Their numbers of squared run primes were forced to 104, 120, 230 and 240, respectively. At the latter two ranks the smaller fresh prime was also forced square. At the first two ranks neither fresh prime could be square. The complete saturation list has SHA-256 \(187e9645c803ab039e71ac1d6dcb8e7974515be75bed0f4c5853b7423e728865\); the independent director's exact-product decoder gives the same set of 423 endpoint/rank/pair records.

From this directory, compile and execute:

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra palette-run-two-near.cpp -o /tmp/erdos470-scout-run-two-near
/tmp/erdos470-scout-run-two-near > palette-run-two-near-log.tsv 2> palette-run-two-near-counts.txt
python palette-run-two-near-check.py > palette-run-two-near-check.txt
~~~

[Fixed-point search](palette-run-two-near.cpp) · [Counts](palette-run-two-near-counts.txt) · [All saturation supports](palette-run-two-near-log.tsv) · [Cube checker](palette-run-two-near-check.py) · [Square-status receipts](palette-run-two-near-check.txt) · [Per-support outcomes](palette-run-two-near-cards.tsv)
