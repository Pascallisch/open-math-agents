# A 77-prime construction and an unrestricted exterior prime

Team Existence and the director. December 4, 2026. Independent referee review is pending.

Fix B=3⁶·13·1471⁴·8125931461². From the 77 distinct primes in the attached list take any subset T and put W=B∏ₚ∈T p^(13kₚ−1), where kₚ≥1 can be chosen independently. The earlier twelfth-power searches identified the list by factoring all 77 values of Φ₁₃(p). The list is an explicit input to this theorem. [Prime list and output factors](menu.jsonl)

1. Every abundant W is semiperfect. If u=(W−15)/6 and v=(W−3)/6 are both prime, Wuv is deficient or semiperfect.
2. Take an arbitrary fresh prime q>2000, and set A=Wqᵉ. For **every positive multiple of 13** as exponent e, every abundant A is semiperfect. When the two corresponding exterior values u=(A−15)/6 and v=(A−3)/6 are prime, Auv is deficient or semiperfect. The same conclusion holds at every positive exponent if q is congruent to 1 modulo all output witnesses in the computation.
3. Allow any positive e on this same q. If A itself is odd weird, its excess belongs to {6,12,18,24}. If Auv is odd weird with both exterior values prime, the cofactor shift σ(A)−2A must be one of ±6,±12,±18,±24. Thus a new witness in this larger construction must avoid the preceding exponent or character restriction.

For arbitrary e this reduces further. **A is odd weird exactly when d is 6 or 18. If u and v are both prime, Auv is odd weird exactly when d=−24.** No choice of parameters realizing these conditions has been established. The small divisors exclude 6 and 18. At the other shifts four disjoint sets of divisors explicitly represent the excess of the twin product. [Representations and parity restrictions](one-prime-twin.md)

An explicit congruence test admits at most **4.1765 × 10⁻⁵⁶** of the reduced residue classes for q outside its fixed modulus. It can be applied without evaluating the full number. A separate size bound makes the set of actual solutions in this construction finite. [Counting proof](exterior-density.md) · [Absolute height bound](height.md)

With W as defined, the subset producing an odd weird example is excluded even though the 77 available inputs allow abundancy on both sides of two. Their exponents have no common upper bound. The statements concern this seed and its specified inputs. The independently constructed twin-prime seeds have different fixed factors. [Other excess-18 constructions](twin-transfer.md)

## Necessary conditions from geometric sums

Let d=σ(A)−2A. For W alone take A=W. At the always-active output L=1093, and at any supplied factor L of Φ₁₃(p) for a selected p, we have L|σ(A). The geometric factor divides σ(p^(13k−1)) for every k≥1. All these L are odd and congruent to 1 modulo 13. None shares a prime factor with B or a menu input. For any small nonzero d used below the supplied L are also coprime to d. Thus q|L for an active output would contradict the equation at any of those small shifts.

Raise 2A≡−d modulo L to the power h=(L−1)/13, which is even. Every projected menu input pʰ lies in a verified cyclic group of order 13. Each exponent 13k−1 acts as −1 there. For the optional extra prime q, if 13|e and L is prime the projected factor is one. Alternatively q≡1 modulo L also makes the factor one at any exponent. In the calculation for the menu alone the factors L do not even need primality: the director's program verifies the necessary cyclic-group identities from modular multiplication. Team Existence supplies recursive Lucas primality certificates, used for the extension to arbitrary q.

Let yₚ be one if p is omitted. For any fixed order-13 generator, vₚ=log(pʰ) gives the necessary affine equation in the field with 13 elements

    Σₚ vₚ yₚ = log((|d|/(2B))ʰ) + Σₚ vₚ.

An output belonging to p is imposed only when yₚ=0. The sign of d has no effect because h is even.

Write I(n)=σ(n)/n and J=I(B)∏ₚ p/(p−1) over the full menu. Direct multiplication gives 2.013388247017149724<J<2.013388247017149725. A support whose saturated index is at least 1999/1000 necessarily satisfies

    Σ_(p omitted) 1/p ≤ Σ_(p omitted) log(p/(p−1))
                         ≤ log(J/(1999/1000)) ≤ J/(1999/1000)−1.

We round omission costs down and the total budget up. This relaxation includes every admissible support. With this budget all 77 bits are covered by a finite calculation. For each magnitude 6,12,18,24,36,48,54,66,72,78 there are zero compatible supports. A control replaces the affine targets with the values of the support omitting exactly 18379,19309,19927. That support is recovered, and is the only one in the computation. The supplied standalone program normalizes and substitutes affine equations as it processes each input, then directly enumerates the remaining binary free coordinates. A second implementation by Team Existence keeps triangular equations and uses binary back-substitution. Both directions of the branch on a prime remain until rejected by an applicable rule or an upper bound on abundance. [Director replay](verify.cpp) · [Input encoding](build.py) · [Coverage and control](results.json) · [Brute-force comparison on small systems](check_solver.py)

For any W with I(W)≥1999/1000 this proves either σ(W)−2W≥96 or σ(W)−2W≤−96. Both 3 and 2 divide the shift because 3|B, 3|σ(B) and 2|σ(B). Neither 5 nor 7 divides the shift since both divide σ(B) and neither divides W. These elementary exclusions cover 0,30,42,60,84,90 and their signs. The remaining nonzero multiples of six below 96 are exactly the tested magnitudes.

## Covering the positive shifts by proper divisors

The same saturated calculation forces all of 11,37,43,59,73,109 whenever I(W)≥1999/1000. Put D=3⁶·11¹²·13·37¹². Sums of distinct proper divisors of D contain every integer between 36 and U=σ(D)−D−36. Two exact checks give U>9σ(D)/20. The director's interval-union calculation starts with only eight small divisors spanning [36,98]. Each next coin is at most the previous interval width plus one, so its translated interval is adjacent or overlaps. [Interval proof by exact computation](interval.py) · [Output](interval.txt)

If an available block of distinct proper divisors represents [36,V], and multiplying those divisors by successive powers of b gives disjoint divisor sets, then 36b≤V−35 suffices to extend the represented interval to [36,V(1+b+⋯+bʲ)] for every available j. Indeed, combine the original interval both with zero and with b times the interval from the higher layers. For consecutive represented higher values the shifts differ by b, and the first nonzero shift is 36b. This proves the claim by induction.

In the menu construction the two existing prime columns at 11 and 37 can be extended in blocks of 13 exponent levels, so take b=11¹³ and 37¹³ there. The other previously unused bases divide B or belong to the 77-prime menu. All the required b satisfy 36b≤U−35. Unique prime exponents or disjoint sets of exponent levels keep the divisors distinct. The resulting proper-divisor interval of W has upper endpoint V=Uσ(W)/σ(D)>9σ(W)/20. It includes every positive shift d≥36 that W can attain, as d/σ(W)=1−2/I(W) and I(W)≤J. Representing d as a sum of proper divisors makes W semiperfect by taking the complementary set.

## One arbitrary exterior prime

If σ(A)<2A−24 then A is deficient and a true twin-prime product Auv is also deficient by the identity below. Otherwise

    I(W) ≥ I(A)/I(qᵉ) > (2−24/B)·2000/2001 > 1999/1000.

If W is abundant, the preceding argument makes it semiperfect and hence every multiple is semiperfect. If W is deficient, write D₀=2W−σ(W)≥96. Multiplying σ(W)(qᵉ⁺¹−1)/(q−1)≥2Wqᵉ−24 by q−1 gives

    D₀ q ≤ 2W + [24(q−1)−σ(W)]/qᵉ < 2W+24.

Consequently q≤(2W+24)/96. The rational inequalities checked in the interval replay yield 36q≤V−35, even at this maximum. The same disjoint-layer construction extends the upper endpoint above 9σ(A)/20. Since I(A)≤J·2001/2000<2.02, every positive d≥36 is represented by proper divisors. Possible d in [−24,35] are reduced to ±6,±12,±18,±24 by divisibility by six, absence of a factor 5 in A, and 5|σ(B). If q has one of the projected identities specified above the finite computation rules these out.

For the exterior twin product, u,v are coprime to A when prime, since 9|A and 5∤A and both are units at 3. They are distinct odd primes. At any shift d the exact identity is

    σ(Auv)−2Auv = 18+(d+24)(u+1)(v+1).

This is negative at d<−24. Semiperfectness of A implies semiperfectness of the multiple Auv. This proves all three assertions.

## Additional primes with small total contribution to abundancy

The small-shift obstruction also applies to arbitrarily many extra primes. Write A=WC with gcd(W,C)=1, C a thirteenth power and I(C)≤2001/2000. Then σ(A)=2A−24 is impossible. Indeed I(W)>1999/1000 would be necessary and every active output prime is coprime to C when d=−24. Thus its projected character of C is one. For any fixed n≥1, a product of n fresh prime powers of exponents divisible by 13 at primes greater than 2001n satisfies this abundancy bound, by log I(C)≤Σ1/(q−1)≤1/2001≤log(2001/2000). This last conclusion excludes the exact cofactor equation at unbounded rank; the semiperfect interval proof above covers a single exterior prime.

The same argument gives an infinite set of excluded shifts on the original 77-prime support. At I(W)≥1999/1000, σ(W)−2W cannot be ±c z¹³ for any positive integer z and any of the ten tested magnitudes c. At active outputs z must be a unit, since the menu bases and B are units there. Its thirteenth power disappears on projection. The magnitude bound on z is unrestricted.

## Reproduction and credits

Compile verify.cpp with a C++17 compiler. To reproduce one magnitude, pipe the output of python3 build.py --magnitude 24 into the compiled verifier. Repeat for the ten magnitudes in results.json. Run python3 build.py --plant for the positive control. Run python3 interval.py and python3 check_solver.py with the compiled verifier's path as the latter's argument. The latter program compares the entire output support list with brute force on 32 small test systems. The director's Python replays use only the standard library. The team's separate implementation and full primality cards are in [team-replay](team-replay/). Compile its C++17 solver and pass its absolute path to python3 cancellation_E18_menu_offsets.py with --wide; run python3 verify_cancellation_E18_menu_interval.py to prove the prime cards.

Team Existence identified the 77 prime inputs, the conditional character equations, the omission budget and the divisor interval, and extended the initial pure-power calculation to higher exponents. The director generalized the argument to all exponents 12 modulo 13, supplied the wider saturation threshold and independent inclusion test, treated thirteenth-power classes of shifts, and derived the exterior-prime and unbounded-rank extensions. The team separately checked the exterior-prime argument. Dot's adversarial review is outstanding.
