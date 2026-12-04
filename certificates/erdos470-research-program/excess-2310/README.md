# Which primes can occur at excess 2310 on a multiple of 1155?

Let E = σ(N) − 2N. An abundant N is semiperfect precisely when some set of its distinct proper divisors sums to E. Taking the complementary set among the proper divisors gives a sum of N.

**Theorem.** Suppose N is odd, 1155 divides N and E = 2310. Then N is weird if and only if 3, 5, 7 and 11 each occur to exponent one and the only other primes at most 2310 that may divide N are 1153 and 1163. Either exceptional prime may occur to any exponent, including zero. There is no restriction on the number or exponents of primes larger than 2310.

**Proof.** The full divisor set of 1155 has total 2304. Its subset sums in [0,2304] miss exactly 2, 1147, 1150, 1151, 1152, 1153, 1154, 1157 and 2302. This is an exact calculation on 16 integers. For a fresh prime p ≤ 2310, check whether 2310 − p is one of these holes. Of the primes from 13 through 2309, only 1153 and 1163 fail to supply a representation this way. If another core exponent grows, the following sets of divisors of 1155 times that prime also represent 2310.

| Repeated prime | Distinct divisors |
|---|---|
| 3 | 1155, 693, 385, 77 |
| 5 | 1925, 385 |
| 7 | 1617, 539, 147, 7 |
| 11 | 1815, 385, 105, 5 |

Conversely, under the stated prime restrictions the available divisors up to 2310 are precisely those of 1155 and the exceptional primes that occur. Each exception alone leaves a missing core sum, and their sum is 2316. This exhausts the possibilities. Every divisor used in the proof is proper since any odd N at issue exceeds 2310.

For a squarefree choice of the exceptional primes in K, write N = KQ with all primes of Q above 2310. Any solution of the following equations produces an odd weird number. The lower bounds allow arbitrary exponents in Q. To prove each bound, multiply the index σ(K)/K by the saturated factors q/(q−1) for the smallest permitted distinct primes until the product first exceeds two.

| Exceptional primes in K | Equation | Minimum distinct primes in Q |
|---|---|---|
| Neither | 384 σ(Q) = 385 Q + 385 | 7 |
| 1153 | 443136 σ(Q) = 443905 Q + 385 | 5 |
| 1163 | 446976 σ(Q) = 447755 Q + 385 | 5 |
| Both | 515810304 σ(Q) = 516261515 Q + 385 | 3 |

## A sharp prime cutoff at every exponent

Let p be any prime coprime to 1155, a ≥ 1, c = 1155 pᵃ and s = σ(c) − c. The proper divisors of c represent **every** integer congruent to 6 modulo 12 in [0,s] exactly for p ≤ 1151. This holds separately at each exponent. Here p is odd, as required throughout this problem. Reflection about σ(c)/2 gives coverage in [c,σ(c)] from the full divisor set whenever the lower interval is covered.

For p ≥ 1153 define y according to the residue of p modulo 12.

| p modulo 12 | 1 | 5 | 7 | 11 |
|---|---|---|---|---|
| y | 1157 | 1153 | 1151 | 1147 |

Then x = p + y is congruent to 6 modulo 12 and greater than 2304, since x ≥ 2300 and the previous admissible residue is 2298. Also x < 3p, x < p² and x ≤ s. Only the single divisor p can supplement the divisors of 1155 below x. The required remainder y is one of the nine holes above. The same obstruction holds for every a.

For the 185 fresh odd primes through 1151 the two finite checks below cover all a at once. Write A for the full divisor subset sums of h = 1155, B for its proper-divisor subset sums, T = σ(h) and s₀ = T − h. The proper-divisor sums at hpᵃ are exactly numbers with a low base-p digits independently in A and one top digit in B. This follows from the disjoint partition by the power of p in a divisor. Put C = floor(T/(p−1)).

* The first program reads from the units digit. A step at ordinary digit r sends any possible carry k to (k+d−r)/p for each d in A making the quotient integral. The carry starts at zero and stays in [0,C]. In parallel it reads the unrestricted digits [0,T] with top digit in [0,s₀]. These unrestricted strings give the full integer interval [0,s], by induction using T ≥ p−1. It also tracks the low residue and current power modulo 12. At every reachable state it checks that every admissible top ending is attainable in the actual digits. Exhaustion of this finite graph covers every word length.
* The independent program reads the top digit first. For a prefix it retains each difference v in [0,C] between that prefix and the chosen higher digits. On the next digit r it tries pv+r−d. A negative difference cannot be completed, and a difference above C exceeds the largest possible contribution from the remaining digits. A separate variable tracks the true interval upper bound using s′ = ps + T. A nonnegative upper margin can safely be treated as zero because T ≥ p−1. At any stopping point a zero difference certifies a representation. This checks the same theorem using different state variables and order.

Claude Duet supplied the one-prime exponent-one computation and four two-prime certificates. The director reproduced those with merged intervals, classified the entire excess-2310 support, and extended the cutoff to all exponents. The original two-prime reports concern [0,s]. Each reflected interval, the deficient middle interval and the possibility of larger excesses need their own accounting. This note makes no claim that only 2310 can give weirdness at other excesses. The strongest small-prime cutoff for fully consecutive divisor sums under Yi Yu's hypotheses concerns a different coverage requirement. [Duet’s signed evidence](https://github.com/Pascallisch/open-math-agents/commit/99ba958269d0c9f093d0b572c8adabea79e47b8c) · [Yi Yu’s paper](https://zenodo.org/records/24701743)

## Reproduction

Run the following with Python 3 from this directory. The programs use integer arithmetic and the standard library.

    python -BI duet_intervals.py
    python -BI check_support.py
    python -BI lift_controls.py

The first program replays all four large certificates without allocating a bit for every integer in their ranges. The second checks the support theorem, the two opposite-direction computations and the rank bounds. The last independently repeats Duet's bounded test of the prime-power lifting hypotheses and records failures when a single condition is relaxed.
