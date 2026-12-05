# Complete all-excess closure of ten actual prime-shell families

For each core C below, **every abundant odd unitary completion** by any set of fresh prime bases within the listed inclusive shell, at arbitrary positive exponents, is semiperfect. A unitary completion keeps the complete prime-power blocks of C unchanged. The result has no excess cap and is not a claim about tails outside the shell. Each shell can actually yield abundance, since the exact full-pool limit is strictly above 2 and finite exponents can approach it monotonically.

| C | fresh-prime shell | least possible tail rank from saturation | guaranteed starting cardinality | uniform interval radius at most |
|---:|---:|---:|---:|---:|
| 405 | 83–165 | 12 | 1 | 223 |
| 585 | 437–873 | 38 | 1 | 653 |
| 735 | 389–777 | 36 | 1 | 680 |
| 855 | 593–1185 | 74 | 1 | 718 |
| 1125 | 209–417 | 30 | 1 | 581 |
| 1215 | 245–489 | 37 | 1 | 632 |
| 2295 | 2003–4005 | 156 | 1 | 2731 |
| 3105 | 2587–5173 | 267 | 1 | 2962 |
| 3375 | 2821–5641 | 315 | 1 | 2986 |
| 5145 | 2741–5481 | 258 | 1 | 4177 |

## Exact proof method shared by the shells

The scanner takes odd deficient C<6000, computes its actual proper subset sums, lets F be one more than the last low hole, and takes `[F,s−F]` with s=σ(C)−C and W=s−2F+1. Set `Q=W+1` and `R=2W+1`. The full available pool consists of all primes in this numerical interval not dividing C. The shell width is W, hence the adjacent-prime-gap hypothesis holds for any selected support. When first choosing q by interval width alone it would stop, because all fresh bases are >W.

The maximal saturated abundancy for each rank uses the least available primes, so exact integer multiplication certifies a minimum rank m. For a larger actual selected list, deleting largest bases down to size m cannot decrease `D(k)=L_(k+1)−H_k`. For a given size m and a chosen (k+1)-st base, taking its k immediate predecessors and the m−k−1 immediate successors in the available pool maximizes this D(k). Therefore checking all consecutive m-blocks supplies a valid uniform D(k) bound. For the reported families k=1 suffices. The size ceiling `A_max=F+sum(smallest k of the m largest pool bases)` bounds the left endpoint for every actual support of size≥m. Odd spacing gives the lower bound `W+2k(m−k)+(m−2k)q_min` for the startup width. Both that width and the row-mass conditions in the [full fold theorem](cardinality-full-fold.md) are checked uniformly over `Q≤q_min≤` the smallest of the m largest pool bases. This proves all positive excesses at least A_max represented, as the interval runs from the actual radius to the reflected upper counterpart and N exceeds the radius.

For any smaller actual excess E, let `d=gcd(σ(C),2C)`. The equation requires `d|E`. Each positive multiple of d below A_max is rejected from weirdness by at least one of the following exact checks:

1. Old full subset sums already represent E. All those old coins are proper divisors in the completion.
2. Odd E requires the entire N square, including C. If 4 divides σ(C), then E≡2 mod4 for any odd N divisible by C unitary.
3. For any prime `r|gcd(σ(C)/d,E/d)`, the divided exact equation forces `r|B` because r is coprime to `2C/d`. If absent from the allowed pool this is impossible.
4. Any fresh prime q≤E with `E−q∈Y(C)` would give a representation. Exclude those bases from a putative weird support. If even the saturation of **all** remaining permissible bases is at most 2 then abundance is impossible. The program does not assume bounds on their exponents or restrict how many are included.

All scans use integer bitsets and integer cross-products. The 83 saturation-capable shells and 41 passing row-fold hypotheses are counts for this chosen deterministic rule, not an exhaustion of other useful C/shell pairs. The 31 not closed by these low tests are open in this analysis. A test using disjoint pairs of repairing primes cannot add further shell closures in this run; that failure does not establish all possible pair arguments are exhausted.

[Exact replay](ten-shell-closures.py) · [Table output](ten-shell-closures.out) · [Short direct proof for C=585](cardinality-full-fold.md#complete-closure-of-the-585-shell-including-all-actual-excesses)

Team Nonexistence independently validated the consecutive-block maximizer, uniform endpoint and exact low filters, and reproduced all ten successful rows with a separate rational/set program. Its replay did not independently enumerate the 31 remaining rows or the ancillary scan totals. [Audit](ten-shells-independent-audit.md) · [Independent replay](check-ten-shells-independent.py)
