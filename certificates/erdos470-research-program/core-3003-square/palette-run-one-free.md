# One whole run of consecutive primes and one additional prime

There is no square \(B\) satisfying \(22022B-22021\sigma(B)=1\) whose 410 to 818 prime bases are a consecutive run in the full list of primes in \((9018009,18034354]\) together with one distinct additional prime anywhere in that same interval. Every positive even exponent is included. The run may touch either end of the prime interval, and the extra prime may adjoin the run. Only the stated support shape was enumerated.

The prime sieve has 549830 entries, beginning at 9018011 and ending at 18034351. Run lengths 409 through 817 give 224630162 consecutive runs. Before filtering, the exact number of labeled placements is 123370709384614: a run of length \(j\) has \(549830-j\) choices of a fresh prime, for each of its \(549830-j+1\) starting positions. The wider logarithmic filter produced five placements, all with different supports.

## Certified enumeration

Put \(X=22022,\ K=22021,\ V=9018009,\ d_*=818/V^3\). For a candidate support \(S\) let \(R=\prod_{p\in S}p,\ F=\prod_{p\in S}(p-1)\). The fixed-support argument proves
\[
                  0<D=1-XF/(KR)<d_*.
\]
The upper bound also follows directly from \(1-\prod_p(1-p^{-e_p-1})<\sum_p p^{-3}\), with the positive stationary correction subtracted. [Fixed-support inversion](finite-palette.md) · [Independent audit](fixed-palette-audit.md).

Write \(f(t)=-\log(1-1/t)\). For the old run \(J\) put \(L=f(X)-\sum_{p\in J}f(p)\), using \(K=X-1\). At the extra prime \(r\), \(f(r)-L=-\log(1-D)\), so necessarily
\[
                         0<f(r)-L<2d_*.
\]
With \(H=10^{45}\), the implementation assigns to \(p\) the integer \(w_p=\sum_{i=1}^6\lfloor H/(i p^i)\rfloor\). Then \(w_p\le Hf(p)<w_p+7\). The six floor errors are each less than one, and the remaining series is bounded above by \(H/[7p^6(p-1)]<1\). The corresponding ten-term weight for \(X\) has error less than 11. All comparisons use integers.

Let \(Z\) be the sum of the \(j\) integer weights in a run. Thus \(H L\) lies between \(w_X-Z-7j\) and \(w_X-Z+11\). For each starting position, binary search on the increasing prefix sums finds all lengths whose widened \(L\)-interval could fall between \(f(18034351)-2d_*\) and \(f(9018011)\). There were 410704. Binary search on the strictly decreasing individual weights finds every possible extra prime for those intervals. Integer ceilings were rounded outward, and primes already in the run were excluded. The exact scheme needs no assumption about floating-point precision.

The following five wider-filter survivors all fail \(D<d_*\) by exact integer arithmetic.

| First run prime | Last run prime | Run length | Extra prime | \(\lfloor10^9 D/d_*\rfloor\) |
|---:|---:|---:|---:|---:|
| 10345957 | 10353533 | 469 | 10490213 | 1368225532 |
| 15064037 | 15075457 | 683 | 11434529 | 1509009272 |
| 15582563 | 15593803 | 707 | 18029303 | 1357230178 |
| 15678167 | 15689911 | 711 | 12864407 | 1202871369 |
| 15805409 | 15817337 | 717 | 15904069 | 1830939284 |

Consequently the narrower cubic subset-count screen has zero actual supports to test. Its implementation compares the exact sum of the smallest and largest possible \(j\) cube reciprocals with the two one-sided errors. Two positive controls plant genuine unit-shift solutions at different rational levels. At rank 410, the first run in the palette and the largest possible extra prime were recovered, as was the unique possible count of 164 squared primes. At rank 818, the last run and the smallest possible extra prime were recovered; its actual count 328 lies in the permitted range 328 through 335. Neither planted example asserts the stationary coefficient 22021.

Reproduce from this directory with the following command. [Verifier](palette-run-one-free.py) · [Exact receipt](palette-run-one-free.txt).

    python -B palette-run-one-free.py

## Deleting one prime from a consecutive run

The corresponding exhaustive computation also gives zero stationary supports when the actual support consists of a whole consecutive run with one of its own primes removed. The pre-deletion lengths were 411 through 819, yielding final ranks 410 through 818. All 224629344 full runs and 138141345100 labeled choices of their removed member were included. Removing an endpoint was allowed. The two enumerated families may overlap at complete consecutive supports, so adding their placement counts does not count distinct supports.

For the full run set \(G=(X/K)\prod(1-1/p)\). After removing \(h\), \(G=(1-D)(1-1/h)\), so \(\tau=1/(1-G)\) satisfies
\[
         0<h-\tau=\frac{h(h-1)D}{1+(h-1)D}<Y^2d_*<0.000363.
\]
The computation uses the outward logarithmic equivalent. Let \(z=\sum_{\rm run} f(p)-f(X)\). At a solution \(0<z-f(h)=-\log(1-D)<2d_*\). For a run of length \(j\) and integer weight sum \(Z\), the earlier floor bounds give
\[
                  Z-w_X-11<Hz<Z+7j-w_X.
\]
The same two binary searches, with these signs and bounds, retained 409934 run intervals and seven possible primes from the entire palette. All seven lie outside their respective runs. The [complete output](palette-run-one-hole.txt) gives each of the seven tuples.

Two planted rational levels recover genuine solutions of the unit-shift equation. One removes the internal prime 9021137 from the lowest rank-410 support construction, while the other removes the final prime 18034351 from the highest rank-818 construction. Both controls recover their unique possible square counts, 164 and 328 respectively. [Deletion verifier](palette-run-one-hole.py) · [Shared integer logarithm and planted-level functions](palette-run-one-free.py).

    python -B palette-run-one-hole.py
