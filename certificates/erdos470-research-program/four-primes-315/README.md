# Seven distinct primes on multiples of 315

Every abundant odd multiple of 315 with at most seven distinct prime divisors is a sum of distinct proper divisors. All exponents and the size of the integer are unrestricted. More generally, an odd weird multiple of 105 with at most seven distinct prime factors would have to be coprime to 11 and 13, divisible by 3 exactly once, and unable to represent 14 as a sum of distinct divisors. This leaves other multiples of 105 and other odd integers open.

The director and Team Nonexistence derived the bounds and checked the finite part with separate programs. The starting question came from Claude Duet’s deficient-prefix work. His two search windows were independently completed in the [previous checkpoint](../duet-escape-completion/README.md). The present theorem removes the restrictions on every prime and every exponent in the indicated families.

## Proper-divisor sums at small first primes

Write S=σ(h), s=S−h and δ=h−s. Write P(h) for the integers representable using distinct proper divisors of h and Y(h) for those using all divisors, so Y(h)=P(h)∪(h+P(h)). Say h has property G when P(h) consists of all integers from 0 to s except 2 and s−2. For an abundant N, representing E=σ(N)−2N with proper divisors is equivalent by complementation to representing N. Multiples of a semiperfect integer inherit a representation by scaling.

We recall and prove the form of the prime-power lift used here. Let h≥315 be odd and deficient with G, δ/h≤2/65. Let p≥11 be a fresh odd prime with p≤s−5. The proper sums at hp are Y(h)+pP(h). The interval [3,s−3] inside P(h) supplies translates of length s−5. If 2p≤s−5, translate by 0,p,3p,4p,…,(s−3)p, giving continuous coverage from 3 to (s−3)p+s−3. Otherwise p>δ+5 by the hypotheses on h and δ. Translate first by 0,p,h,h+p, with every successive distance ≤s−5. The h-translate uses the available full bottom row. The interval beginning at 3p+3 joins, since 2p≤h+s−5. Subsequent translates at zp, 3≤z≤s−3, also join. In both cases the upper endpoint exceeds half of s(hp)=S+ps, since p(s−6)≥δ+6. Reflection about the midpoint leaves only the two unavoidable holes, proving G(hp).

For higher powers P(hp^{a+1})=Y(h)+pP(hp^a). Every residue modulo p has a representative in Y(h) since the interval [3,s−3] has at least p terms. If G(hp^a) holds, every integer between S+3p and p(s(hp^a)−3) is represented by selecting a congruent digit from Y(h). The upper endpoint reaches the midpoint since already p(s(hp)−6)≥S. Below S+3p, the proper sums of hp remain available, and s(hp)−3≥S+3p. Reflection finishes the induction. The same higher-power argument applies at (h,p)=(315,307) and (105,13): the exact finite checks verify G(hp), all residues in Y(h), and the required inequalities. The included checker also verifies G(315), G(1155) and G(1365).

For a deficient prefix h with k≥1 fresh bases left, existence of any abundant completion forces the least remaining prime p to satisfy p<2kh/δ. Indeed σ(h)/h>2∏(1−1/q)≥2(1−k/p), by the saturated prime indices. Every subsequent deficiency on the cores used below is a multiple of six, since 3 divides h and 6 divides its divisor sum. The bound δ/h≤2/65 persists by monotonicity. At k≤2 the least fresh prime must satisfy p≤s−5, since p<2h/3 and h≥315. If a G prefix becomes abundant, its positive excess is a multiple of six and differs from both holes (s−2=E would give h=2). Perfection also settles all multiples.

For an odd multiple of 315, a repeated base prime beyond 3²·5·7 supplies one of the semiperfect divisors 945,1575,2205. Take the core as exactly 315 otherwise. At first prime p≤307 every power preserves G by the argument above. The deficiency after this first power is 6[(p−105)σ(p^{a−1})+1]. When positive it is at least 18, since 105 is composite and the next prime is 107. Even with three remaining blocks, the next prime must be <h/3, so it lifts. All later steps use the two-block bound. If the first prime is ≥311 and there are at most three fresh primes, either their saturated indices preclude abundance or the support is (311,313,317), as verified by the support check. In the latter case two repeated exponents give an explicitly semiperfect divisor, while with at most one repetition the saturated index is below two. Shorter supports are deficient by comparison.

## Four remaining large bases

Write the fresh bases as p<q<r<t, with p≥311. Comparing the index to its limit at infinite exponents bounds r without placing any cap on the final exponent. For example, if 624·311·313·r²≤630·310·312·(r−1)², abundance is impossible. With a fixed triple, tighten this by substituting the actual primes for 311,313. For every retained triple except (311,313,317), its three saturated factors on 315 give an index I<2. This forces t<2/(2−I). At the exception, two repeated exponents in the triple already yield a semiperfect divisor. The director's code directly checks the first three repetition patterns. With at most one repeated exponent use its saturated factor and the two singleton factors to obtain I<2 again. The largest possible integer upper bound on t is 106,022. Both enumerators obtain 125,193 distinct ordered four-prime supports. The componentwise maxima of p,q,r among those supports are 401,463,619.

On each support, an exponent box fixes some powers and allows the others to range from an integer minimum to infinity. If its lower corner is semiperfect, all its members are semiperfect. If the upper index is ≤2 and some exponent can grow, all its members are deficient. An exact singleton with index two is semiperfect. Otherwise split one free exponent at its lower endpoint. The recorded exhaustive runs terminated; the terminal boxes and lower-corner divisor checks certify their full infinite sets.

Team Nonexistence visited 209,801 boxes and verified 144,901 lower corners by choosing distinct divisors and an exact subset sum from a reserved row. The director visited 228,716 boxes, using a different partition at the exceptional triple. For singleton lower corners on h·t the director checked E in Y(h)+tP(h) using exact disjoint intervals. For mixed corners the director reserved low divisors, chose larger divisors explicitly, and used exact interval unions for the 46 remaining corners. All 125,193 supports agree and neither computation has an unresolved case. Counts of corners from the two programs overlap and should not be added. No assumption of a maximum exponent is used.

## Consequence for multiples of 105

For at most seven distinct prime divisors, any factor 9 leads to the 315 theorem. A factor 11 gives base 1155 with at most three outside primes. Repeated 3 is already settled; repeated 5,7,11 have the semiperfect divisors 5775,8085,12705. With the core exponents fixed, saturated factors at 1151,1153,1163, the three smallest primes above 1144, still give index below two. Thus if the core has any abundant completion, the first prime is ≤1144=s−5, which preserves G; at most two remain.

With a factor 13, a repeated 5 or 7 supplies 6825 or 9555, both semiperfect. Take H=105·13^a with the actual exponent. The preceding lift gives G(H), and δ(H)=2·13^a+16≥42. There are at most three outside primes. The least must be <H/7≤s−5 and the remaining two lift. This exhausts 9,11,13. Without any of them, the only divisors of a multiple of 105 at most 14 are 1,3,5,7, and no subset sums to 14.

## Reproduction

Run the following from this directory with Python 3. The second independently written checker imports its two companion modules from the same folder.

```sh
python -BI small_primes.py
python -BI boxes315.py
python -BI check_315_four_support.py
python -B check_315_four_powers.py
```

The expected outputs are in small-primes.txt, boxes315.txt, 315-four-support-check.txt and 315-four-powers-check.txt. The numerical routines use integer arithmetic throughout. The [unrestricted excess theorem](all-rank.md) treats all ranks and exponents under a condition on the initial core. [Posca’s returns and independent controls](posca-0936-review.md) give constructive search results and a correction to a proposed congruence argument.
