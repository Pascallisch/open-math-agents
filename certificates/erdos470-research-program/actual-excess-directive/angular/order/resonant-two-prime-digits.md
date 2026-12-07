# Exactly two prime pairs support the two-complement identity

The physical hypotheses and notation are those of [the unequal divisor rows](resonant-unequal-rows.md). In the formula with digits A−f₀, A−f₁, f₂, f₃, u, v, suppose all six small integers f₀, f₁, f₂, f₃, u, v are represented using distinct divisors of a single H|h whose support has at most two primes. Since 3∤h and h is odd, these primes are at least five. Then the only possible pairs in this *literal six-digit construction* are {5,7} and {5,11}. For each pair, squares of the primes already suffice. Consequently if h is square (in particular whenever g=1), either 35|h or 55|h guarantees semiperfection of N. Other proofs of semiperfection can use different row selections, including the h-dependent rows in the earlier table.

For both positive certificates take u=6 and v=12. The four other targets are 176,176,26,36. If 175|h take 176=1+175, 26=1+25, 36=1+35, 6=1+5, 12=5+7. If 3025|h take 176=55+121, 26=1+25, 36=11+25, 6=1+5, 12=1+11. The two uses of 176 omit coins in disjoint rows.

For completeness within the stated construction, f₀=224−8u and f₃=72−3v are nonnegative, hence 0≤u≤28 and 0≤v≤24. All six targets are at most 296. A divisor exceeding 296 cannot occur in any such selection. Removing all prime factors exceeding 296 therefore changes none of the tests. For every empty, one-prime and two-prime subset of the primes from 5 through 296, take all positive integers ≤296 supported on those primes. The union of all heights gives exactly that divisor set on this bounded interval, since one can choose heights simultaneously high enough. Starting with the singleton set of sums {0}, adjoin each eligible d once by taking the union with its translate by d and truncating above 296. Check the six target integers for every u,v. The [replay](resonant-two-prime-digits.py) records both the unrestricted and square cases. It uses only integer arithmetic. The cutoff is on a coefficient of the identity, so this exhausts its two-prime inputs at arbitrary height and base size.

The director derived the polynomial identity and the completeness argument. Terra Nonexistence II supplied independent literal positive certificates for both pairs. Terra Nonexistence I independently audited the 175/245 templates. The new finite support classification does not resolve the remaining unequal row choices or classify all possible weird numbers.

## A rank or divisibility alternative for every physical normalization

Suppose a physical resonant D=3 number N=mp³q² is weird. Then either N has at least 17 distinct prime divisors and at least 35 prime factors counted with multiplicity, or some full prime power rᵉ exactly dividing m satisfies r^(e−1)|g. Here g=gcd(σ(m),2m) and m is an odd square. In the second alternative the other prime-power components of m must supply at least vᵣ(g) copies of r in σ(m), since r does not divide σ(rᵉ).

Indeed, failure of that second alternative implies r²|h=m/g for each prime r|m. The same argument applies whenever this last condition holds. It forces 3∤m since 2h=3p−1. Also h≥43 since p≥29, and σ(m)/m=2−3/h>3/2. A single odd prime power cannot have such an index. If 5∤m then h≥(7·11)². The saturated abundancy index using the 14 smallest possible primes is

    ∏ r/(r−1), r=7,11,13,17,19,23,29,31,37,41,43,47,53,59
    = 95993978542907/48157949952000 < 2−3/5929.

If 5|m, either 7|m or 11|m would give 175|h or 3025|h, respectively. The preceding certificates would represent E, contradicting weirdness. Hence h≥(5·13)². The second 14-prime bound is

    ∏ r/(r−1), r=5,13,17,19,23,29,31,37,41,43,47,53,59,61
    = 5855632691117327/2966529717043200 < 2−3/4225.

Since r/(r−1) decreases, in either case at most 14 bases would contradict the actual index. Thus m has at least 15 bases; m is square, and p³q² contributes two more bases and five factors with multiplicity. In particular the rank bound always holds at g=1, with no coprimality condition on N and E. This proof combines the two leads’ complementary saturation estimates with the director’s extension to all g under the stated alternative. These bounds pertain to the resonant D=3 class.
