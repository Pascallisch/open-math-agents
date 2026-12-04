# Two large prime factors, or a concentration of hundreds of prime factors

Let V=3003²=9,018,009, S=σ(V)−V=9,017,190, γ=819 and K=S−13=9,017,177. Any odd weird multiple N of V must satisfy all the following.

* N has at least 415 distinct prime factors and at least two exceeding 2K=18,034,354.
* If exactly t primes exceed 2K and 2≤t≤334, at least two primes exceed 11010(K+1)^(409−t)+1.
* In particular, if only two primes exceed 2K, each has at least 2,835 decimal digits and N has at least 8,508 digits. A version without the prime sieve says that either at least 217 primes exceed 2K, or two of its primes have at least 1,347 digits.

The conclusions permit all exponents and excesses. They apply to multiples of V. The original existence question remains open.

## From an interval of primes to an interval of divisor sums

The [preceding theorem](extremal.md) gives at least 409 distinct primes above K. It also fixes the exponents on 3,7,11,13 at two. Select h≥12 distinct prime divisors in (K,2K] whose largest r and smallest p have r−p≥832. Let C be the product of their full powers in N and W=VC. We prove the subset sums of the proper divisors of W contain **every multiple of γ** between 0 and s(W)=σ(W)−W.

Begin with the proper divisors of V. Their subset sums contain [7,S−7] and have maximum consecutive difference three. Add V,p,r as three separate coins. Consider the six shifts of the old interval obtained by selecting one or two of them. Within either cardinality the shifts have gaps at most 2K−min(V,p)≤K. Since p>K and r−p≥832=V−K, we have r>V and the gap from r to V+p is at most K. Moreover r≤2K<V+p, so the two groups come in that order. Their union covers the symmetric central interval with lower end L=7+min(V,p) and upper end S+V+p+r−L. The initial width plus one is at least S+V−13>2K, so we can append every remaining singleton prime individually.

For each proper divisor d>1 of V in increasing order, append all coins d times the h chosen primes. With τ the sum of preceding proper divisors of V, the initial gap-three property implies d≤τ+3≤4τ. Before appending this group the interval width plus one is at least τΣpᵢ−832, which is greater than 4τ(2K) since h≥12 and each pᵢ>K. Each new coin therefore merges two abutting or overlapping copies of the interval. The bag now contains u times every proper divisor of V for u=1 and every singleton pᵢ, together with the additional coin V.

Process all remaining u|C in increasing order. Each has at least two prime factors counting multiplicity, and u≥(K+1)². Its shift set, from u times the proper divisors of V, has maximum gap 3u. Just before this group, the interval width plus one is at least

    S Σ_{v|C, v<u} v − V − 13.

Fix prime factors a,b with ab|u, allowing a=b. Each of the h primes t supplies a distinct divisor of C strictly below u. If t|u use u/t. Otherwise use ut/(ab), which is a divisor since t is absent, and is less than u since ab≥(K+1)²>2K≥t. A divisor from the second group contains a prime outside the support of u and therefore differs from every first-group divisor. Every one of the h divisors is at least uK/(2K)². Thus the preceding width is at least

    h S u/(4K) − V − 13 ≥ 3u + (39/K)u − V − 13 > 3u.

Translation by the full new shift set therefore preserves the central interval and enlarges its span by Su. After all groups the represented interval has upper end V+Sσ(C)−L. Every omitted proper divisor of W is Vv for a proper divisor v>1 of C, hence at most W/3. Append these coins individually. Their size is below the available width plus one because Sσ(C)−V−13≥SC−V−13>VC/3. All bags are disjoint by the coprimality of V and C. We obtain [L,s(W)−L] from the complete proper divisor list.

All positive multiples of γ below L≤V+7 already occur among the full divisors of V, all proper divisors of W. Indeed [7,S−7] is represented, S is the sum of the proper divisors of V, and V=S+γ is a single available coin. Because γ divides s(W), reflection supplies the upper multiples too. This proves the assertion.

## Lifting the multiples through arbitrary exponents

Use the units w=W/γ and c=s(W)/γ. Both are positive integers. In all subsequent coprime extensions σ(W)/W is at least σ(V)/V, so c/w≥S/V>2/3. While all the normalized integers 0,...,c have representations in the proper divisors, any nondeficient W is semiperfect by representing its excess (or by perfection).

If fresh p≤c+1, then for every exponent e the copies of the old proper divisor list at 1,p,...,pᵉ represent all γ-multiples between 0 and γc(1+p+⋯+pᵉ). This follows by consecutive base-p digit intervals since c≥p−1. Append the omitted coins W,Wp,...,Wp^(e−1). Each in normalized units is at most w p^(e−1)≤c pᵉ, using p≥3. Hence the grid now includes all normalized integers through s(Wpᵉ)/γ. Its range has increased.

Even a single remaining fresh prime P of unrestricted size cannot make a weird completion. If the preceding cofactor is deficient put d=w−c>0. Abundance after adjoining Pᵉ requires P<2w/d by the geometric-series bound. If d≥3, then P<2w/3<c+1. At d=2 it gives P<w, so P≤w−1=c+1. Both cases just considered give semiperfectness. At d=1 the full divisors of W represent all normalized digits 0,...,2w−1 by joining [0,w−1] and [w,2w−1]. Write D=2w−P≥1. The normalized excess is D(1+P+⋯+P^(e−1))−1, attained with digits D−1 at degree zero and D at degrees 1,...,e−1. All these divisors are proper in WPᵉ. This treats e=1 as well.

At least two remaining prime divisors must consequently exceed the initial c+1. Otherwise attach all remaining primes up to c+1 and apply the single-prime argument at the end. Since c≥(S/γ)C=11010C, the two primes exceed 11010C+1. This argument proves the same assertion for any h≥12 chosen as above, independently of the number and sizes of other primes.

## Counting

If at most one prime exceeds 2K, then at least 408 of the 409 primes above K lie in (K,2K]. Their span exceeds 832. For an elementary check, any 840 consecutive integers contain just 192 integers coprime to 210, so even 193 primes in our interval force the required span. The preceding argument now requires two primes exceeding 11010C+1>2K, a contradiction.

With exactly 414 total prime factors the [prime window](cofactor-pair-window.md) bounds every fresh prime by 14,675,016, less than 2K. Together with the preceding [rank floor](extremal.md), this proves at least 415 total. Team Existence also supplied a direct proof excluding the entire window.

More precisely the checked maximum number of primes in any subinterval of (K,2K] of diameter at most 831 is 74. The computation enumerates all 549,884 primes in (K,2K] and uses an inclusive sliding window. With exactly t≤334 primes above 2K, take all at least 409−t≥75 indices in (K,2K]. Their span is at least 832, and C≥(K+1)^(409−t). For t=2 the lower product V(K+1)^407 times the squares of the lower exterior bound gives the stated digit counts by integer multiplication. If the finite maximum of 74 is omitted, 193 anchors suffice by the period-210 argument. This gives the stated 217-prime alternative and the 1,347-digit figure.

Team Nonexistence proved the original two-prime repair. The director derived the first extremal-rank upper bound, and Team Existence narrowed it and found the central interval using V,p,r. The director and Team Existence independently obtained the smaller-divisor arguments for every monomial. Team Existence supplied the combined distinct-predecessor inequality. Both teams recognized the normalized-grid completion, yielding two large primes. The director combined these arguments into the arbitrary-rank cluster theorem, used the exact count of primes in short intervals, and checked the numerical endpoints. The literature scout independently audited the preceding fold. External adversarial review of this theorem is pending.
