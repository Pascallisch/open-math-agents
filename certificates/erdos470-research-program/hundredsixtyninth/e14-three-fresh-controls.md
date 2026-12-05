# Three new primes: exact inverse exclusion and abundant controls

Let A = 5² 7⁴ 89² 97⁴ and N = 3A r²s²q^a. Here r < s are the two fresh even-exponent primes, and q is distinct from both. In the audited lane q is the sole odd-exponent prime of H = N/3 and the unique 7 supplier, with q ≥ 7027, q ≡ 19 mod 24, q ≡ 6 mod 7 and a ≡ 1 mod 4. The earlier restrictions are necessary for this lane. The [exact inverse replay](e14-three-fresh-square-pairs.py) bounds and tests every pair of even bases at these *specified* core and outer even heights. There are five first-base values and 48 square prefixes, of which 47 survive the preliminary coprimality conditions. No q^a, singleton or repeated, produces E = σ(N)−2N = 14. The argument does not exclude other even heights, even suppliers or other kernels. See [the underlying proof](e14-three-fresh-square-pairs.md).

The director also checked five actual **abundant** near-misses with r = 71 and a = 1.

| s | q | Actual E |
|---:|---:|---:|
| 2399 | 286243 | 1333729302106508525786058638 |
| 2579 | 16603 | 3973962824244177013238191118 |
| 2687 | 16603 | 1934364647224426230025362206 |
| 2693 | 16603 | 1815856085539993670640996494 |
| 2729 | 16603 | 1093315390291288717844621918 |

All five have gcd(N,σ(N)) = 7, q+1 supplies the only factor 7 in σ(N), and every odd prime p ≠ 7 of the **actual** σ(N) satisfies the necessary E14 character `(-21q/p)=1`. The inputs omit 11 and 13. Nevertheless they are all semiperfect. The [literal certificates](control-omissions.json) give 20, 22, 22, 18 and 16 distinct proper divisors, respectively, summing to the respective actual excess, so the complementary proper divisors sum to N. The [replay](check-control-omissions.py) independently constructs each finite certificate by first finding a covered interval among divisors up to 1000 and then merging it with translates by larger divisors. The final checks only use divisibility, distinctness and exact sums. [Prime-output factorization check](check-abundant-split-controls.py). Team Nonexistence independently checked the first actual factorization and identified that it fails the E14 equality already modulo 5 and 49. None of the five examples is an E14 equality or an odd weird number.

These controls separate three tests: abundance, splitting of every actual prime output, and representation of the actual excess. The first two can occur together in this lane while the third holds as well, so a successful construction still needs the exact equation or an independent obstruction at the actual excess. In the opposite direction, the absence of a simple sign obstruction among split-output models is not evidence that an exact equality occurs.
