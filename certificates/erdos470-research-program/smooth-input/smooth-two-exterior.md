# Two unrestricted exterior primes at positive excess at least 123

December 4, 2026. Every odd abundant integer with at most two distinct prime divisors above 31 and \(\sigma(N)-2N\ge123\) is semiperfect. The preceding [one-exterior theorem](smooth-one-exterior.md) holds for every positive excess. This proof concerns two distinct exterior primes, each carrying any positive exponent.

As before the 31-smooth part lies in a deficient box; otherwise its own representation propagates. When two exterior primes are allowed, its upper index \(U\) must satisfy \(U(37/36)(41/40)>2\). The arithmetic refinement of these boxes gives 1659 uniform proper-divisor intervals, and one exceptional singleton \(H=315\). Define \(C\) as the interval fringe, \(\delta\) as the maximum gap between known represented values in \([0,C]\), and \(\beta=(s(H_0)-2C+1)/H_0\) at the lower corner. The finite checks give
\[
              C\le123,\qquad 4\delta/\beta<38 .
\]
The actual maximum is approximately 37.5680313. All numerical decisions use fractions. [Threshold checker](smooth-two-exterior-threshold.py) · [Exact replay output](smooth-two-exterior-threshold.txt)

Write the input as \(Hq^ar^b\) with \(31<q<r\). Add the exterior prime powers in order using the proper-interval transfer. Any nondeficient intervening prefix is already semiperfect by the one-exterior result. The least possible final exterior prime is 37, and abundance implies \(I(H)>2(36/37)(40/41)>1.89\), so the last-coin inequality in the transfer always holds. If both rows fit, the final interval represents every excess at least 123, since \(s(N)-E=N\ge123\). Otherwise let \(K\) be the current deficient prefix and \(p\) the first stalled prime, with \(k\in\{1,2\}\) primes still to add. Then \(p\delta>s(K)-2C+1\ge\beta K\). Abundance and the product bound for the remaining prime factors give \(k/p>(2-I(K))/2\), hence
\[
            1\le 2K-\sigma(K)<2k\delta/\beta\le4\delta/\beta<38.
\]

For a fully 31-smooth prefix, \(H\le37/(2-u)\), where \(u=10882763942400/5441381982751\) is the sharp deficient-core upper index. Exactly 28 31-smooth integers in this finite interval have deficiency 1 through 37. Their largest two are 315 and 1155.

For a prefix \(K=Hq^a\) with exactly one exterior prime, use the signed near-perfect census. If \(|\sigma(Hq^a)-2Hq^a|\le T\), with \(H\) deficient, the box with least core \(H_0\) and upper index \(U\) gives
\[
 {\sigma(H_0)-T\over 2H_0-\sigma(H_0)}\le q <
 {2+T/H_0\over 2-U}.
\]
The lower condition follows by the first-exponent test in the one-exterior proof. For the upper condition use \(I(H)q/(q-1)>2-T/(Hq^a)\). Split until the candidate prime interval is short. For each fixed \(q\), the upper normalized excess bound is \([Uq-2(q-1)]q^a/(q-1)-U/(q-1)\), a monotone function of \(a\) whose direction is given by the sign of its first coefficient. The lower corner gives the corresponding lower bound. Compare to \(\pm T/H_0\), stop when every later exponent is excluded, split any surviving unbounded core axis and use exact equality at fixed cores. The checker establishes the broader inventory at \(T=124\) in 699887 boxes. Of its 47 signed solutions, exactly four have deficiency from 1 through 37.

| Prefix | Deficiency | 31-smooth part |
|---:|---:|---:|
| 37 | 36 | 1 |
| 33705 | 18 | 315 |
| 34335 | 30 | 315 |
| 449295 | 30 | 1155 |

[Signed census checker](smooth-small-signed.py) · [All 47 signed solutions](smooth-small-signed-124.txt)

The prefix 37 stays deficient after adding any one larger prime power. The other three prefixes, and the interval-free singleton, are covered by the following direct finite check over all 28 small-deficiency smooth cores. For each core \(h\) and deficiency \(d\), the smaller exterior prime is at most \(4h/d\). If \(I(h) q/(q-1)<2\), it bounds the last prime \(r\) for every \(q\)-exponent, and an exact two-axis tree handles all overlapping powers. Otherwise list the finitely many exponents at which \(hq^a\) stays deficient, using the one-exterior result at all later exponents. Equality in the limiting index cannot occur because \(q\) is coprime to \(2h\). Each abundance leaf contains a certified nondeficient divisor. The raw 15925 distinct omitted-sum witnesses have SHA-256 `de5eec29bdba95de41871349d2dde7be1faef91c5026c458adf7124ff20b92d9`. The compressed table has SHA-256 `a9c3b4149b0f23181424fd54a1bf89775f72785cfcb03a348689997330a7c551`. A second run read each static entry and checked its sum and divisibility. Across the 28 cores there are 15907 initial prime pair or successor calls and 18673 exponent-tree nodes.

```sh
python smooth-two-exterior-threshold.py
python smooth-small-signed.py 124
python smooth-two-exterior-exceptions.py --table smooth-two-exterior-witnesses.txt.gz
```

[Exception checker](smooth-two-exterior-exceptions.py) · [Static witnesses](smooth-two-exterior-witnesses.txt.gz) · [Replay output](smooth-two-exterior-exceptions.txt)


## Direct checks on the remaining small excesses

Refine a uniform-interval box only when the next free prime power would be at most the largest still missing target. Representations using divisors of the lower corner below this target persist throughout. A fixed unitary block \(M\) supplies \(g=\gcd(H_0,\sigma(M))\), which must divide the excess. Odd excess requires a square input; any fixed odd exponent excludes it. If four divides \(\sigma(M)\), the excess must be 2 modulo 4. After applying these tests and the two-exterior abundance bound, 512 low-divisor cells remain. Their masks collectively omit any excess outside the finite candidate list in the first receipt. In particular, 36 is already represented or impossible in this partition. The independent director partition gives a different superset before checking the actual prime powers.

For a current cell and a possible first prime \(q\), attach \(q\) as a fresh unbounded exponent axis. The final prime \(r>q\) obeys exactly the small-excess interval bound in the one-exterior note, with the largest target in the cell replacing \(T\). At every split reapply the common factor and the two-adic constraint from the fully fixed part. For actual odd \(r\) in a short interval, GMP reports definite compositeness or leaves the value for an exact prime-power test. The calculation treats all values passing the probable-prime screen as possible; the certificate concludes only when none yields the target. At a fixed core all divisibility and excess comparisons use GMP integers.

For the 21 targets \(3,4,9,11,16,17,20,21,22,23,24,25,26,27,28,29,30,34,35,38,45\), the maximum smaller-prime bound across the cells is 6018. Checking the complete set required 4133 starting cell–prime combinations and 2673883 exact exponent nodes. No target survived. This narrows the possible two-exterior odd-weird excesses to \(2,5,6,7,8,10,14,15,18,19\) before additional prime-power audits.

```sh
python smooth-two-fringe-boxes.py /tmp/outer-fringe.txt
g++ -O3 -std=c++17 smooth-two-fringe.cpp -lgmpxx -lgmp -o /tmp/check-outer-fringe
/tmp/check-outer-fringe /tmp/outer-fringe.txt 0 511 37 6018 35512936237592
```

[All cells and equation solver](smooth-two-fringe-boxes.py) · [Prime-power checker](smooth-two-fringe.cpp) · [Target counts and caps](smooth-two-fringe-boxes.txt) · [Frozen 21-target replay](smooth-two-fringe-first.txt)

## Every positive odd excess up to 121

An odd input at odd excess is a square, so both exterior exponents and all smooth-core exponents are even. Enumerate its smooth boxes in steps of two. The two-exterior abundance test leaves 131 boxes. Their largest smaller-prime ceiling is 1039062. The last-prime procedure above tests all odd excesses up to 121 simultaneously: the lower integer bound uses the threshold 121, and the exact value at each singleton is compared to the whole interval. Any divisor common to the core and the divisor sum of the fixed unitary part must divide the excess and is at most 121. Both fresh primes also obey this constraint. The larger of them is retained whenever its primality is uncertain. The run examined 251717 body–prime pairs and 71167372 exponent nodes. There were zero positive excesses up to 121 in the two-exterior square family.

For one exterior prime the exact signed inventory at threshold 124 contained 47 solutions and all had even excess. A nondeficient smooth core followed by a fresh prime yields excess at least the divisor sum of the smooth core, which exceeds 121. For zero exterior primes any abundant square would have a certified primitive abundant divisor \(w\) with cofactor \(k\le121/E(w)\), by the monotonicity of abundancy index. Among the 1479 verified roots, none has a square multiple in that range on the permitted alphabet. Consequently **every odd integer with positive odd excess at most 121 has at least three distinct prime factors exceeding 31**, including every potential quasiperfect number. At larger odd excess, the two-exterior interval proof yields semiperfectness.

```sh
python smooth-two-square-boxes.py /tmp/outer-square.txt
g++ -O3 -std=c++17 smooth-two-square.cpp -lgmpxx -lgmp -o /tmp/check-outer-square
/tmp/check-outer-square /tmp/outer-square.txt 0 130 37 1039062
python smooth-square-small-support.py
```

[Square exponent boxes](smooth-two-square-boxes.py) · [All-power square checker](smooth-two-square.cpp) · [Full square output](smooth-two-square.txt) · [Zero- and one-exterior check](smooth-square-small-support.py)

## Complete check outside excesses 6, 10 and 18

**Every odd weird number with at most two distinct prime divisors greater than 31 must have excess 6, 10 or 18.** This statement combines the proper-divisor interval and exceptional-prefix arguments above with the separate [complete excess-two calculation](smooth-two-e2.md) and the following finite replay. The 27 requested excesses are 3, 4, 5, 7, 8, 9, 11, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 34, 35, 38 and 45. They account for every other bit in the 512-cell input. The earlier 21-target calculation is a subset.

The requested mask is the sum of 2 to each of these 27 powers, or 35512936811448. Select exactly those of the 512 records whose last field has nonzero bitwise intersection with this mask. This selects 181 distinct cells. The two exterior primes are ordered, the smaller is at least 37 and the maximum cell ceiling for this mask is 803536. The larger prime and both positive exponents are unrestricted. The solver checked 256118 cell–first-prime combinations and 124808300 exponent nodes. The arithmetic returned zero hits.

```sh
python smooth-two-fringe-boxes.py /tmp/outer-fringe.txt
cmp /tmp/outer-fringe.txt smooth-two-fringe-rows.txt
g++ -O3 -std=c++17 smooth-two-fringe.cpp -lgmpxx -lgmp -o /tmp/check-outer-fringe
/tmp/check-outer-fringe smooth-two-fringe-rows.txt 0 511 37 803536 35512936811448 > /tmp/light-replay.txt
cmp /tmp/light-replay.txt smooth-two-fringe-light.txt
/tmp/check-outer-fringe smooth-two-fringe-positive.txt 0 0 37 109 1073741824
```

The positive control yields excess 30 at 315·109·2287 = 78524145, with the omission 15+7+5+3. The cell input has SHA-256 `83863bcbc3b5674e57d06852697d0924a552da4c3a41d0f7673b5693e207c18c`, and the full light output has SHA-256 `6fa98c0e6cec5a8a0ce0e307e9141d3911edec6214c728fc026703a67fe2aff2`. [Frozen cell input](smooth-two-fringe-rows.txt) · [Frozen 181-cell output](smooth-two-fringe-light.txt) · [Positive control input](smooth-two-fringe-positive.txt)

Hagis and Cohen proved that a quasiperfect number has at least seven distinct prime factors. Toyohara, Tao and Yao's August 2026 preprint claims eight and uses a multilinear solution for the last exponents in §4.3. Those rank bounds concern excess one. The small odd excess calculation above specifies three input primes exceeding 31 at each odd excess through 121. [Hagis–Cohen (1982)](https://doi.org/10.1017/S1446788700018401) · [Toyohara–Tao–Yao (2026 preprint)](https://arxiv.org/pdf/2608.02066)
