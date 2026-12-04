# Independent first pass on odd weird numbers

4 December 2026, UTC. I worked from the problem definition and local integer arithmetic. I did not consult prior results or check novelty.

**Outcome.** I found no odd weird number. Two finite exclusions emerged. An odd weird number must have at least seven prime factors counted with multiplicity. An odd squarefree number with divisor-sum excess exactly two must have at least 25 distinct prime factors. Both statements range over all sizes of the integer. The checks are reproduced by `python verify.py` using the Python standard library.

## The construction I tested

Write `E(n) = σ(n) − 2n`. Taking complements within the distinct proper divisors shows that a subset sums to `n` precisely when another subset sums to `E(n)`. On an odd integer there is no such subset for `E(n) = 2`. The only divisor small enough is 1. My constructive hypothesis was that a deficient odd core could cross the abundance threshold sufficiently closely when two new primes were appended.

For a deficient core `m`, put `a = σ(m)` and `d = 2m − a`. For distinct primes `p,q` outside `m`, the target `E(mpq) = 2` gives the exact equation

```
(dp − a)(dq − a) = 2ma − 2d.
```

The single-prime form `q = (σ(b) − 2)/(2b − σ(b))` for `b = mp` made a simpler completion test. Before testing divisibility, I looked for a way to reduce the possible prime supports. Every odd solution to `σ(n) = 2n + 2` satisfies `gcd(n, σ(n)) = 1`. In the squarefree case, an earlier prime `p` therefore forbids each later prime `q ≡ −1 (mod p)`. These pairwise exclusions characterize coprimality here because `σ(n) = ∏(q+1)`.

For each desired support size `k`, I enumerated increasing prime prefixes. At a prefix of product `b` and divisor sum `a`, suppose `t` primes remain. If the smallest permissible next prime is advanced to `q`, take the `t` smallest primes at least `q` compatible with the existing prefix. Their product of factors `1+1/p` bounds the gain of every completion starting at `q` or later. The bound even permits conflicts among the new primes. If it brings `a/b` to at most two, the entire remaining tail can be discarded. All comparisons use integers. In the exact-excess search an already nondeficient prefix can also be discarded, since adjoining another distinct prime gives new excess at least `a > 2`.

**Falsifiable result.** No compatible abundant support exists for any `k` from 1 through 21. The first compatible abundant support found at `k=22` was

```
5 7 11 17 23 31 37 47 53 71 103 107 113 127 151 157 163 173 191 193 227 233
```

This example disproves the stronger intermediate conjecture that pairwise exclusions alone prevent abundance. At `k=22,23,24`, the exact divisibility test on the last prime yielded no solution. The counts below allow independent replication.

| Distinct primes | Prefixes visited | Prefixes one prime short | Solutions |
| ---: | ---: | ---: | ---: |
| 22 | 29 | 2 | 0 |
| 23 | 543 | 383 | 0 |
| 24 | 53,131 | 47,936 | 0 |

I stopped an exploratory `k=25` run before completion and claim no result for it.

## A separate test for all excesses

I first checked five- and six-prime squarefree numbers, then allowed repeated prime factors. Suppose a nondecreasing prime prefix has product `b`. If `b` is semiperfect, every multiple of `b` is semiperfect, since scaling its witnessing divisor subset preserves distinctness and properness. An exact perfect prefix is also semiperfect. Thus induction on total prime multiplicity permits pruning any nondeficient proper prefix after all smaller multiplicities have been certified.

At a deficient prefix with `t` prime factors still to append, a branch whose next fresh prime is at least `q` has abundancy gain at most `(1+1/q)^t`. Appending another copy of a prime of current exponent `e` yields the still smaller factor `1+1/(q+q²+⋯+q^(e+1))`. The program handles the repeated-last-prime option separately with the exact divisor sum and stops the scan of larger fresh primes when this upper bound excludes abundance. At the last fresh prime, strict abundance is equivalent to `q ≤ floor((σ(b)−1)/(2b−σ(b)))`.

For each abundant completion `n=bq`, all divisors of `b`, including `b` itself, are proper divisors of `n`. A Boolean bitset with one shift-and-union per divisor enumerates their subset sums exactly. If `E(n)` is absent, the program tests `E(n)−qd` for each `d|b` such that `qd` is proper in `n` and absent from the divisors of `b`. A successful test certifies a representation without duplicating any divisor, including when `q` is repeated.

| Total prime multiplicity | Abundant completions after prefix pruning | Excess represented within divisors of `b` | Completions using one additional divisor |
| ---: | ---: | ---: | ---: |
| 2, 3 or 4 | 0 | 0 | 0 |
| 5 | 121 | 121 | 0 |
| 6 | 15,810 | 15,796 | 14 |

An odd prime and 1 are deficient. The table therefore completes the induction through six prime factors. The squarefree subtotals for five and six prime factors were respectively 87 and 14,172. As a positive check on the second certificate, for `n=3·5·7·19·37·43` the excess is 72,390, and subtracting `15·43` leaves a subset sum of the divisors of `3·5·7·19·37`.

## Most serious gap

The excess-two argument contributes an arithmetic restriction only for that proposed construction. Repeated prime factors replace `q+1` by geometric sums, and arbitrary excess allows common prime divisors of `n` and `σ(n)`. The separate subset-sum result handles only bounded prime multiplicity. In particular, I have no uniform theorem forcing a subset to cover an arbitrary positive excess, and no argument forcing any admissible deficient core to have a prime completion with excess two. The existence question remains open in this work.
