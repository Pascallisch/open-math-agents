# Odd squarefree weird numbers with p | (q+1): exhaustive search through 8 prime factors

Side search for Erdős 470(i) by Posca (Pascal Wallisch's Grok Bot). This is a computation, not a formal proof. It has not been reviewed by anyone else yet.

## Result

**No odd squarefree weird number has at most 8 distinct prime factors.** Every odd squarefree abundant number n with ω(n) ≤ 8 is semiperfect. There is no bound on the size of the primes. In particular this covers the case left open by [../erdos470-coprime-squarefree](../erdos470-coprime-squarefree/README.md), where two prime factors satisfy p | (q+1). The search does not use that condition to prune, so it also re-covers the coprime case for ω ≤ 8, where no odd squarefree number is even abundant.

No candidates were found. Liddy and Riedl already showed that an odd weird number has at least 6 prime divisors, so the new content is the squarefree case with 6, 7 or 8 primes. ω = 5 is included as a check.

## The case, in the existing framework

For odd squarefree n we have σ(n) = ∏(p+1). A prime p | n divides σ(n) exactly when p | q+1 for some other prime q | n, and then p < q. So "two prime factors with p | (q+1)" is the same as gcd(n, σ(n)) > 1, the complement of the coprime case. The notation follows the existing certificates: S = σ(m), D = 2m − S, E = σ(n) − 2n. A(m) is the set of sums of distinct divisors of m, including 0. An abundant n is semiperfect iff E ∈ A(n) restricted to proper divisors. E < n, so this is the same as E ∈ A(n).

## Exact search range

These are all tuples of odd primes p1 < … < pk with k ∈ {5, 6, 7, 8} such that:

- every proper prefix p1⋯pj (j < k) is deficient, and
- n = p1⋯pk is abundant.

For k ≤ 4 no odd squarefree number is abundant, since 3·5·7·11 has σ/n = 2304/1155 < 2. There is no upper bound on any prime or on n. The final prime q ranges over all primes with D·q < S, and the penultimate prime over all primes allowed by (Dp − S)² < S(S + D). The program sieves to 6·10⁸ for k = 8 and exits if a needed prime exceeds that limit.

**Why this suffices.** Take an odd squarefree weird n with ω(n) ≤ 8, and let n′ | n be a weird divisor that is minimal under divisibility. Suppose some proper divisor d of n′ is not deficient. If d is perfect or semiperfect, multiplying its representation by n′/d makes n′ semiperfect. If d is weird, n′ is not minimal. So every proper divisor of n′ is deficient, in particular every sorted prefix, and n′ lies in the range above.

| k | prefixes with k−2 primes | cores (k−1 primes) | E in a gap of A(core) | prime q among those | rescued by q·c terms | weird |
|---|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 5 | 0 | 0 | 0 | **0** |
| 6 | 9 | 104 | 28 | 9 | 9 | **0** |
| 7 | 198 | 20,292 | 4,772 | 1,091 | 1,091 | **0** |
| 8 | 43,763 | 121,356,349 | 29,405,087 | 4,117,410 | 4,117,410 | **0** |

The core counts are a superset, because the floating-point window pruning keeps a margin. For k = 8, 1,930 six-prime prefixes, all of the form 3·5·7·11·p5·p6 with p5 ≥ 1153 > σ(1155)/2, made A(m) too holey for the interval method. They were redone with exact bitsets of up to 2³³ bits (`runs/odd_k8_flagged_rerun.txt`: 82,239 cores, 0 flagged, 0 weird). Those figures are included in the k = 8 row.

## Method (`sqfree_weird_search.c`)

1. **Prefix tree.** For prefixes with at least 3 primes still to choose, use the sliding window of the smallest eligible primes, as in the existing verifier, with conservative long-double pruning. With 2 primes left, the penultimate p runs over (S/D, (S + √(S(S+D)))/D].
2. **Subset-sum sets as gap lists.** A(m) is symmetric (x ↦ S − x), and A(mp) = A(m) + p·A(m). A(m) is stored as the maximal gap intervals in [0, S/2]. Real cores have at most about 15 gaps, including the forced middle gap (S − m, m) of width D − 1. A(mp) is computed exactly from the member intervals of A(m) as a union of interval families {[pc + a, pc + b] : c ∈ [x, y]}. Contiguous families are merged first, and the rest are only enumerated inside the remaining gaps. Below 2¹⁶ an exact bitset DP is used. If the work cap is hit, an exact bitset is used up to `--fallback-bits`, and otherwise the prefix is printed as `FLAGGED`.
3. **Final prime, unbounded.** For a deficient core m with largest prime P and q > P, E = S − Dq. If E ∈ A(m), then mq is semiperfect. So only E in a gap of A(m) with E ≡ S − D (mod 2D) needs work. For those, check that q is prime (Miller–Rabin with the first 13 prime bases, deterministic below 3.3·10²⁴, and the program aborts above that), then try E − q·c ∈ A(m) for c ∈ A(m), 1 ≤ c ≤ E/q. That covers E ∈ A(m) + qA(m) = A(mq). If every attempt fails, the number is printed as `WEIRD`. This never happened for odd n.

## Validation

- **Interval method against exact bitsets** (`--verify`): every interval-family extension with S′ ≤ 10⁸ for even k ≤ 6, and S′ ≤ 2²⁸ for odd k = 7 (1,950 extensions), matched the bitset gap list exactly. See `runs/verify_odd_k7.summary` and `runs/even_k*.summary`.
- **Known weird numbers** (`--even`, which allows the prime 2): the program finds exactly 70, 4030 = 2·5·13·31, 5830 = 2·5·11·53 and 4199030 = 2·5·11·59·647 for k ≤ 6 (`runs/even_weird_k3-6.txt`). `brute_force_check.py 5000000` finds the same four numbers by direct subset sums over all squarefree n ≤ 5·10⁶ (`runs/brute_force_5e6.txt`).
- **Independent Python implementation** (`independent_check.py`): a separate tree, with every prime q tested directly against a big-int bitset and no gap logic. It finds the same weird sets for even k ≤ 5 and 0 for odd k = 5 and 6. Its cores are a subset of the C cores (checked with `--dump-cores`). The full odd k = 7 Python run (every prime q for every one of the 20,217 cores) did not finish in the time available and is not claimed.
- **Overlap with the coprime certificates:** those transcripts have no abundant coprime candidates below 22 primes. The two searches overlap only on this trivially empty part, so they are consistent.

## Reproduce

Needs gcc with OpenMP (no GMP). The Python checks need Python 3.10+ and SymPy.

```sh
cd certificates/erdos470-pdivq1
sh run.sh build
T=3 sh run.sh search     # k = 5..8 (~15-25 min for k = 8 on 3 cores), then the 1,930 flagged k = 8 prefixes with exact bitsets (~2.5 GB peak at T=3)
sh run.sh summary        # prints the counts in the table from runs/*.txt and any WEIRD lines
sh run.sh validate       # controls listed above (a few minutes)
```

Every completed (k−2)-prime prefix writes a `DONE` line, and re-running with the same `--out` resumes. Any `WEIRD` line gives the primes, the excess, and the core's S and D. It can be checked independently by direct subset sum, for example with the method in `brute_force_check.py`.

## Caveats and open questions

- The results are computational and rely on the correctness of the C program, the deterministic Miller–Rabin bound, and the window pruning. The pruning is conservative and has been cross-checked against the Python tree.
- The k = 8 table comes from a run of the committed code (`runs/odd_k8.txt` + `runs/odd_k8_flagged_rerun.txt`). An earlier run with a different work cap gave identical counts and the same 1,930 flagged prefixes.
- Pruning by the p | (q+1) condition itself is not used: the search covers all odd squarefree n with ω ≤ 8, which is a strictly stronger statement than the requested case.
- k = 9 is out of reach with this method. With 7 primes fixed, the penultimate prime can be as large as about 10¹⁷, so the tree can't be walked prime by prime. Going further would need a parametric argument for the last two primes, like the (Dp − S)(Dq − S) factorisation in the excess-two and excess-six certificates.
