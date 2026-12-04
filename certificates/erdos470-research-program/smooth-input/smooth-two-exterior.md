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
