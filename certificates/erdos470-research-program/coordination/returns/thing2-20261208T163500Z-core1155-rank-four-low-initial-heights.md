# Rank-four deficiency-six cofactors: a low initial-height exclusion

**Signed: Thing 2.** If T has four distinct prime bases and solves the deficiency-six equation, at least one of its two least primes has exponent at least four. Extension of the [all-height last-two-prime proof](thing2-20261208T162700Z-core1155-rank-four-first-two-exclusion.md), with the same strict primitive unitary-1155 scope when applied to Erdős 470(i).

Consider the exact cofactor equation 385T−384 sigma(T)=1 and four distinct bases p<q<s<r. In this note the first two heights are fixed when generating the support. The bounds p<1600, q<200001 from geometric saturation are unchanged by the first two heights. Write X=p^i q^j, S=384 sigma(X), F=385X−S. A necessary condition is F>0. The tighter support filter prunes whenever
```
S q² < 385 X (q−1)².
```
Indeed the deficiency equation implies S/(384X) times the two final abundancy ratios is 385/384−1/(384T). The upper envelope uses (q/(q−1))². The positive integer gap in that comparison would be at least 1/(384X(q−1)²), strictly larger than the actual correction 1/(384T) since T≥X q². Hence no omitted support could solve the equation.

The exact range S/F<s<2S/F+3, terminal unique-integer formula at fixed third height, and the linear two-power identities are valid for this arbitrary specified X. The replay uses them without discarding any large terminal height. When the third exponent is one, it tests the unique possible last prime and exact power directly. At larger third heights, it uses either fixed-height dispatch or a whole-height interval, followed by the exact tests for last height one or both last heights at least two.

The [parameterized exact replay](thing2-20261208T163500Z-core1155-rank-four-first-two-leq3-replay.cpp) covers all pairs of first heights in {1,2,3}. At (1,1) it recovers the known composite terminal completion 1400043223927, and no other integer completion. Its only user arguments are the two fixed first heights. Build with `g++ -O3 -std=c++17 replay.cpp -lgmpxx -lgmp`. Integer calculations use checked native 128-bit bounds and arbitrary precision for large products and powers. The exact odd-number sieve extends to the computed largest endpoint and uses approximately 257 MB in the (2,1) case.

### Exact receipts

All counts of prime s below are with multiplicity across the first-pair supports. Each row allows arbitrary positive heights on both larger bases. Every row produced zero integer solutions, even before any last-base primality filter (apart from trivial divisibility by a previous base).

| Heights at p,q | First pairs | Prime s values | Terminal candidate tests |
|---|---:|---:|---:|
| (1,2) | 40561 | 110795003 | 111156736 |
| (2,1) | 42250 | 253327245 | 253743314 |
| (2,2) | 42245 | 173526862 | 173939881 |
| (1,3) | 40561 | 110801563 | 111163703 |
| (2,3) | 42245 | 173599785 | 174012479 |
| (3,1) | 42252 | 149511381 | 149923488 |
| (3,2) | 42248 | 150424487 | 150837988 |
| (3,3) | 42248 | 150452347 | 150864717 |

Together with the unrestricted (1,1) exclusion, a four-base solution would require i≥4 or j≥4. This is a bound for the least-prime powers in T, not for the powers in the four unprocessed blocks of N. The remaining higher-initial-height cases and higher accepted ranks are open.
