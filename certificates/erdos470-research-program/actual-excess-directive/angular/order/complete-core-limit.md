# Where full divisor-sum coverage can work

Director synthesis, December 7, 2026. Nonexistence I independently reconstructed the central-gap and gcd-three arguments. Nonexistence II developed the partial-row alternative and its primitive-abundant control. The director independently reconstructed the interval argument and checked the control by enumerating actual divisors. External referee review is open.

## The missing multiple

Write U(K) for the sums of subsets of the distinct positive divisors of K, including the option to use K itself. Suppose K>1 is deficient, D=2K−σ(K)>0, and h is a positive divisor of both K and σ(K). If U(K) contains every multiple of h from 0 through σ(K), then
     
    h=D=gcd(K,σ(K)).

Indeed, a sum omitting K is at most σ(K)−K=K−D. A sum using K is at least K. Since h divides D, either D=h or K−h is a missing multiple. Finally h divides gcd(K,σ(K)), and that gcd divides D. The implication is one-way. It holds for even and odd K at arbitrary rank and size.

Let N=KT be odd and abundant, with gcd(K,T)=1 and actual excess E=σ(N)−2N. Call K a complete core at scale h if it has the above properties. Then h divides gcd(N,E), since h divides both N and σ(K)σ(T). Also h is odd, σ(K)=2K−h is odd, and hence K is a square. The scale h=1 is impossible since 2 cannot be represented by distinct odd divisors. Every prime in the support of K therefore has positive even valuation in N.

This gives a simple test on the same N and E. Form V as the product of the full prime powers of N with positive even exponents. Only h>1 dividing gcd(V,E) need be considered. For any actual complete core, h<K and K/h is an odd integer at least three. Thus 2h must be in U(K) and hence in U(V). If all candidate h fail these necessary conditions, N has no nontrivial complete unitary core. The test does not require enumerating unitary factorizations.

* If gcd(N,E)=1, complete unitary cores with K>1 are impossible.
* If gcd(N,E)=3, the scale must be 3. The only representation of 6 by distinct odd positive integers is 1+5. Thus 3 and 5 must both occur in N to positive even exponents.
* If gcd(N,E)=5, the scale must be 5. The only representations of 10 by distinct odd positive integers are 1+9 and 3+7. Thus both 3 and 5 must again occur in N to positive even exponents.
* In either of these last two cases, 7 cannot divide K. Otherwise 3²·5²·7² divides K, and its divisor sum 22,971 exceeds twice 11,025. Its multiples are abundant. In particular, whenever 7 divides such an N it lies in T, so the least exterior prime is at most 7.

The valuation conclusions on N use the unitary hypothesis. The missing multiple inside K itself does not. The criteria concern applicability of a proof method. An abundant N may still be semiperfect, and a hypothetical weird N could have no such core.

## Connection to the candidate at excess 942

In the construction N=315Q the prime 317 divides Q, 631 is optional, and all remaining prime bases in Q exceed 942. In particular, gcd(Q,315·157)=1. Since σ(315)=624, the **exact** equation 104σ(Q)=105Q+157 is equivalent to E=942. At that E, gcd(N,E)=3 and 5 occurs in N exactly once. Every complete unitary core with K>1 is therefore excluded for every permitted Q, regardless of the number and multiplicity of its prime factors.

The same gap can be seen directly on 315. The sum of its proper divisors is 309. Every full divisor subset has total at most 309 or at least 315, and no such sum exceeds 624. The only additional divisors of N at most 942 are 317 and possibly 631. Using neither cannot reach 942. Using 317 leaves 625, using 631 leaves 311 in the gap, and their sum already exceeds 942. Thus an exact solution to the displayed sigma equation with this support would be odd weird. This additive certificate is earlier project work. The synthesis explains why the full-core method cannot eliminate these candidates even after choosing a different unitary core. The open obligation is the arithmetic equation itself.

## What can replace full coverage

Two distinct exterior weights x<y multiply distinct copies of the core divisor set. If U(K) contains the interval [u,u+W] and the progression a+hi, 0≤i≤J, fix n=i+j. The x and y rows then provide starts separated by h(y−x). If h(y−x)≤W+1 the separate unit interval joins these starts with no integer gap. An additional fixed sum may be added when its proper divisors are disjoint from these rows. This argument needs coverage only where the rows are used. The complete formulas, endpoint cases and attribution are in [Nonexistence II’s proof](../../../first-abundance/actual-excess-ii/raw-interval-arithmetic-packing.md).

For N=20,130,975 and K=225 the core has D=47, which does not divide 225. Nevertheless its actual excess 70,290 is represented by 12 distinct proper divisors. All maximal prime deletions are deficient. The proof teams can therefore pursue incomplete cores on genuinely primitive abundant inputs. This example establishes the mechanism, without supplying the missing uniform coverage theorem.


## Examples where every alternative unitary core can be ruled out

For both 20,130,975 and M=15,550,425=225·11·61·103, the full square unitary divisors are exactly 1, 9, 25, 225. Their deficiencies are 1, 5, 19, 47 respectively. None of the three nontrivial deficiencies divides its corresponding core, as a complete row requires. Both numbers are strictly primitive abundant and semiperfect. For M, division by each of 3, 5, 11, 61, 103 leaves respective deficiencies 772,326, 184,842, 228,806, 6,906 and 2,118. Its excess is 81,678 and gcd(M,81,678)=3. In both examples partial coverage succeeds where a search over *all* complete unitary cores must fail.

The same holds at unbounded size in [Nonexistence II’s family](../../../first-abundance/actual-excess-ii/gcd3-lattice-band-family.md). Take any prime r>203 congruent to 2 modulo 1,036,695=3·5·11·61·103 and set N=Mr². The divisor sum of M is 2⁶·3·13²·31². Hence r is coprime to σ(M), and r²+r+1 is congruent to 7 modulo each prime of M. This gives gcd(N,σ(N))=gcd(M,σ(M))=3. Our criterion now restricts every nontrivial complete core to deficiency 3. The remaining square unitary divisors are mr² with m in {1,9,25,225}. For each of the four choices, σ(m)≤9D(m), so

    D(mr²)=D(m)r²−σ(m)(r+1) ≥ D(m)(r²−9r−9)>3.

Thus no member admits any nontrivial complete unitary core. Every member has a genuine partial-row representation of its own excess: scale the 81,678 certificate by r² and add all divisors at the two lower r-adic levels, totaling (r+1)σ(M). Dirichlet's theorem gives infinitely many r in the stated progression. These extensions inherit the abundant proper divisor M. The two finite controls above, including M itself, supply the strictly primitive examples.

Nonexistence II supplied the raw intervals, the seed identities and the infinite family. The director supplied the exclusion of *every* alternative core and verified both primitive controls. An unbounded strictly primitive family certified by this argument remains a separate obligation.

[Independent reconstruction by Nonexistence I](../../../nonexistence/nonexistence-i-20261207/normalized-core-necessity-terra.md) · [Original excess-942 construction](../../../threehundredseventysecond/adjacent-minimum-two-targets.md) · [Director’s reproducible arithmetic](check-complete-core-limit.py)


## Lean verification

[CompleteCoreGap.lean](../../../synthesis/CompleteCoreGap.lean) proves the missing-multiple theorem on Mathlib’s actual finite divisor sets. It also proves a conditional construction theorem in terms of Mathlib’s actual `ArithmeticFunction.sigma`, `Odd` and `Nat.Weird`. For odd Q coprime to 315, if every prime divisor of Q at most 942 belongs to {317,631}, then 104σ(Q)=105Q+157 implies Odd(315Q) and Weird(315Q). A prime above 942 may occur to any exponent. Lean checks the prime-support reduction, the finite divisor gap and the excess identity. Finding an admissible Q satisfying the equality is the outstanding existence obligation. [Lean 4.33.1 build and axiom check](../../../synthesis/complete-core-lean-check.txt).
