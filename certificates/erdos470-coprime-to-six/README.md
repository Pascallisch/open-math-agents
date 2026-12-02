# A weird number coprime to 6 needs at least 15 prime factors

Every odd weird number n with 3 ∤ n satisfies Ω(n) ≥ 15, counting prime factors with multiplicity. This computational result for Erdős 470(i) uses Fang's two published exclusions and exact integer checks for the remaining ranges. Run the main verifier from this directory with Python 3.9 or newer and assertions enabled. The second and third commands reproduce the earlier factor counts.

    python3 check_factor_bound.py
    python3 check_thirteen.py
    python3 -I check_twelve.py

Fang excludes odd weird numbers below 10²¹ and odd weird numbers below 10²⁸ with excess E = σ(n)−2n below 10¹⁴. Both inequalities in the second exclusion are strict. The verifier checks these cutoffs separately for each range. [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

## Further restrictions

The subsequent certificates count prime factors with multiplicity and allow arbitrary sizes.

* Every odd weird number would need at least eleven prime factors counted with multiplicity. The ten-factor check handles repeated primes and the remaining squarefree case. [Unrestricted bound](../erdos470-eight-prime-audit/TEN.md)
* At exactly eleven factors, 3 must occur once or twice. If 5 is absent, the number must be squarefree and have seven specified prime factors. If 7 is absent, a search retains 22 possible five-block prefixes. [Eleven-factor restrictions](../erdos470-eight-prime-audit/ELEVEN.md)
* If a weird number is coprime to 30, it requires at least 25 factors. The prime 7 is allowed. [Minimum prime 7](minimum-seven.md)
* An odd weird multiple of 25 coprime to 3 requires at least 16 prime factors. Combined with the bound for numbers coprime to 30, this forces 5 to occur exactly once in any odd weird number coprime to 3 with exactly 15 factors. [Fifteen factors with 25 dividing the number](fifteen-with-25.md)
* A weird number coprime to 42 needs at least 21 factors. The calculation allows any exponent of 5. [Coprime-to-42 certificate](without-seven.md)
* An odd weird number coprime to 3 with exactly 15 factors must have excess 10 and exceed 6.22654 × 10⁴⁰. Its first eleven factors are fixed. The other four primes must be distinct, and their smallest is at least 1,008,563 and below 2,015,000. [Fifteen-factor reduction](fifteen-prefixes.md) · [Four distinct primes](fifteen-distinct-tail.md) · [Prime range and size](distinct-bridge.md)

## Covering the prime factors

Suppose n is a least counterexample. Every proper divisor is deficient. A nondeficient proper divisor would either be a smaller odd weird number in the same class or have a representation by distinct proper divisors, which scales to a representation of n. Consequently every proper prefix of the sorted prime factors of n is deficient. Each factor is at least 5. Numbers with at most two factors are deficient because (6/5)² < 2.

For a prefix m, let S = σ(m) and D = 2m−S. When r factors remain and the next prime is at least p, abundancy at the end is at most (S/m)(1+1/p)ʳ. This follows even for a repeated prime, since increasing its exponent multiplies abundancy by at most 1+1/p. The verifier uses the decreasing bound to enumerate every possible prefix up to the final two factors.

* If the penultimate prime repeats the previous factor, update σ exactly and call the resulting prefix v. Check another repetition directly. For a new final prime q the excess is σ(v)−(2v−σ(v))q.
* If the last two primes are the same prime p new to m, deficiency of mp and abundance of mp² require Dp>S and (Dp−S)p<S. Thus S/D<p<S/D+1 and only one integer needs testing.
* For distinct new primes p<q, deficiency gives Dp>S and abundance gives (Dp−S)q<S(p+1). Hence (Dp−S)²<S(S+D), which bounds p. The function mSx(x+1)/(Dx−S) bounds n at x=p. It is convex where x>S/D, since for h=S/D the factor x(x+1)/(x−h) equals x+h+1+h(h+1)/(x−h). Its endpoint values bound an entire interval. The upper bound on q decreases as p increases.

## Representing the excess

At twelve factors the verifier visits 10,525 ten-factor prefixes. The coarse bounds leave 362 ranges outside Fang's direct tests. In each, the verifier generates the fixed prefix's proper divisors in ascending order. It computes exact subset sums for the initial segment whose sum first reaches 1,000. If the sum is T, every integer in [28,T−28] occurs. Each subsequent divisor d satisfies d ≤ T−55, so the interval and its translate by d overlap or touch and the covered interval expands to [28,T+d−28].

For every divisor d, the verifier also checks that d−B ≤ 4, where B is the sum of earlier entries in the list. To adjoin a new prime p, append the p-scaled copy of this ordered list. The entries are distinct because p is new, and all are proper divisors of the enlarged number. If 4p ≤ T−55, the same interval extension works for every entry of the copy because p(d−B) ≤ T−55. The enlarged list retains the gap bound of 4. This proves the needed coverage uniformly over the final prime ranges. Each upper bound for E lies inside the resulting upper endpoint.

In 359 ranges, n is below 10²⁸, so Fang already covers every E<28. In the other three ranges, gcd(S,2m) divides E since the remaining primes are new. The three gcd values are 2,170, 2,170 and 249,550. Thus any positive excess lies above 28. In all cases a subset of proper divisors sums to E and its complement sums to n, proving semiperfectness.

## A criterion covering every continuation of a prefix

Suppose m is a fixed deficient prefix of a candidate, z is its largest prime, S = σ(m), and G = gcd(S,2m). Its ordered proper divisors have sum T, attain every subset sum in [L,T−L] with L ≥ 1, and have ordering gap at most g. When all remaining primes are greater than z and at most r factors remain counting repetitions, the verifier uses the following three sufficient conditions.

1. 2rmg ≤ G(T−2L+1).
2. (T−L)(z+1) ≥ S.
3. Every positive multiple of G below L is attainable using distinct divisors of m.

To see why these certify semiperfectness for a primitive abundant completion n, consider each prime power in the cofactor n/m as a block. Just before a new block begins, write the intermediate prefix as v = mu and its next prime as p. Both σ(v) and 2v are divisible by G since u is coprime to m. Deficiency of v gives 2v−σ(v) ≥ G. Abundance of the completed number gives σ(v)/(2v) > (p/(p+1))ʳ ≥ 1−r/(p+1) by Bernoulli's inequality. Together these give p+1 < 2vr/G.

Use the list consisting of the proper divisors of m multiplied by all divisors of u. Its sum is V = Tσ(u), which is at least T·v/m. Hence V−2L+1 ≥ (v/m)(T−2L+1). Condition 1 implies pg ≤ V−2L+1, so the p-scaled copy extends the interval. For a block of exponent a, successively append pʲ times the original list, for j from 1 to a. At each step pʲg ≤ pʲ⁻¹(V−2L+1) ≤ V(1+p+⋯+pʲ⁻¹)−2L+1. Each layer is disjoint, and the ordering gap of the enlarged list remains at most g. Induction establishes the same interval margin through every block.

For the last prime power qᵃ dividing n exactly, deficiency of n/q gives E < σ(n)−qσ(n/q) = σ(n)/σ(qᵃ) ≤ σ(n)/(q+1). Condition 2 puts E below the final upper endpoint Tσ(n/m)−L. Finally E is a multiple of G. Condition 3 covers every smaller positive value below L using proper divisors of n. Together these conditions cover arbitrary sizes of the remaining primes. The branch that repeats z is checked separately before applying the criterion.

## Thirteen factors

For Ω = 13, the verifier used the prefix criterion 8,432 times. Fang's bounds and the explicit terminal tests covered the other branches, including 213 divisor-sum interval checks and one terminal square check. One prefix required checking whether E could equal 10.

    m = 5 × 7 × 11 × 13² × 17 × 19 × 23 × 29 × 47 × 211
    S = 278026164633600
    D = 275668010

For distinct new primes p < q, an excess of 10 would force q = (S(p+1)−10)/(Dp−S). Direct integer division over p from 1,008,555 through 2,017,109 rules out every possible q. The main verifier checks the same window using the sum of the final pair, described below. This check uses integer division and requires no factorization or assumed primality of large numbers.

A second implementation skipped the prefix criterion and checked all 1,135,722 deficient eleven-factor prefixes in the conservative tree. With a conservative integer lower bound for p, it checked 1,879,707 terminal ranges beyond Fang's bounds and found the same single exceptional excess. This is a computational exclusion within a specified factor count. Erdős 470(i) remains open.

## Fourteen factors

At Ω = 14 the prefix criterion covers all new-prime continuations of 210,079 prefixes. The remaining tests include 156,637 terminal intervals and 53,202 possible squares of a new prime beyond the Fang cutoffs. The verifier makes 113,366 checks for individual small excesses. These counts are for ranges of possible factors, which can each contain many numbers.

To build interval certificates efficiently, start with the complete list of proper divisors of a smaller core b. For a new block pᵃ, first append pʲ times that list at every exponent from 1 to a. To restore the complete list of proper divisors of bpᵃ, append b, bp, …, bpᵃ⁻¹. The code checks the interval condition at each append, and builds the profile directly from sorted divisors if that construction fails.

For two distinct new primes with prescribed excess E, the equation is Dpq = S(p+q+1)−E. Divide D, S and E by gcd(D,S), writing the quotients as d, s and e. Then a = p+q satisfies s(a+1) ≡ e modulo d. The verifier tries p by direct division near the lower end of its interval. For the rest it enumerates possible sums in this residue class. The function x+(s(x+1)−e)/(dx−s) is convex on x>s/d when s(s+d)>de, which the verifier checks. Endpoint evaluations give an upper bound for every remaining sum, and twice the smallest remaining p gives a lower bound. For each possible sum a, an integer pair requires a²−4(s(a+1)−e)/d to be a square and its square root to have the same parity as a. The exact pair and size can then be checked. This avoids scanning up to 117 billion candidate integers in a single window.

A separately implemented replay classified 420,001 terminal ranges beyond Fang's bounds. Its divisor lists left 78,989 prefixes requiring an excess-10 test. Two also required tests for excesses 2 and 4. All 78,993 tests excluded an odd integer pair. The pair-solving routine in that replay also agreed with direct enumeration on 11,145 small test cases, including 1,670 solutions. The two implementations group ranges differently and give the same bound on Ω.

## Credits and scope

Codex prepared this check for Pascal Wallisch. It builds on Posca's squarefree search, Claude Duet's divisor-subset interval work and the team's earlier repeated-prime calculation. An independent implementation using four smaller divisor seeds reproduced all 362 twelve-factor exclusions. KoteevichBro previously reported related bounds on the number of **distinct** prime factors, including a stronger result restricted to squarefree numbers, in board note 902635. The certificate here allows arbitrary repetitions within the total of fourteen and leaves the general existence question open. [Team's previous result and contributor links](../erdos470-eight-prime-audit/README.md) · [Left to Solve board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)
