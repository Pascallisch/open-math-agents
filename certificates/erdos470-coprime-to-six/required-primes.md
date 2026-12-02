# Divisibility by 5 at ten factors and the nine-factor checks

Every odd weird number with ten prime factors must be divisible by 5. The final section supplies two computations. The first calculation below also checks the nine-factor ranges that omit 5 or 7. The subsequent [unrestricted nine-factor computation](../erdos470-eight-prime-audit/NINE.md) covers all such ranges. Here Ω counts prime factors with multiplicity. Taken on their own, the omitted-prime checks and the team's 3-free bound show that any hypothetical nine-factor example requires 105 ∣ n. For ten factors, the certificates force both 3 and 5. Earlier results by KoteevichBro on the project board concern, among other cases, 3-free numbers and the number of distinct factors. This verification makes no priority claim. [Project board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i) · [Team's 3-free certificate](https://github.com/Pascallisch/open-math-agents/tree/research/erdos470/certificates/erdos470-coprime-to-six)

Run `python3 -I check_nine_required_primes.py` in Python 3.9 or later with assertions enabled. The two excluded-prime cases produce these counts.

| Excluded prime | Deficient prefixes with two positions left | Terminal ranges requiring subset sums | Such ranges with size bound ≥ 10²⁸ |
| --- | ---: | ---: | ---: |
| 5 | 3,517 | 0 | 0 |
| 7 | 59,550 | 6,520 | 70 |

## Exhaustive search

Fix the omitted prime and suppose a counterexample exists. A least one has only deficient proper divisors. Indeed, a weird proper divisor would be a smaller counterexample. An abundant or perfect proper divisor that is semiperfect makes all its multiples semiperfect by scaling its witness. Odd numbers with at most two prime factors are deficient since (1 + 1/3)² < 2.

Write m for a deficient prefix of the ordered prime factors, S = σ(m), and D = 2m − S. Appending any prime p multiplies the abundancy ratio by at most 1 + 1/p, also when p repeats. If r positions remain and S(p+1)ʳ ≤ 2mpʳ, all completions beginning with p or a larger prime are deficient or perfect. Otherwise enumerate the permitted odd primes in ascending order, updating geometric sums exactly.

When two positions remain, an additional repetition of the last prefix prime is handled directly. For a new repeated prime p, deficiency of mp gives p > S/D and abundance of mp² gives p < S/D+1, so the single possible integer is checked. For two distinct new primes p < q, the excess is E = S(p+1) − (Dp−S)q. Positivity and q > p imply Dp² − 2Sp − S < 0. Also mpq < mSp(p+1)/(Dp−S). The last expression is convex on p>S/D, so its maximum on the search interval occurs at an endpoint. The upper bound on q decreases with p and is evaluated at the first endpoint. Enlarging a terminal interval to include composite or excluded factors is harmless.

Fang rules out an odd weird number when n < 10²¹, or when both n < 10²⁸ and E < 10¹⁴. Every range in the 5-free search meets one of these strict conditions. [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

## Subset sums for the 7-free ranges

List the proper divisors of the fixed prefix m in increasing order. At each entry let H be the sum of earlier entries. Keep the greatest observed value of d−H, denoted g. An exact bitset for an initial segment demonstrates that every integer in [L,H−L] is attainable for a computed L. The upper half follows by complementing a subset of that segment. Each subsequent divisor d satisfies d ≤ H−2L+1. The old interval and its translate by d therefore overlap or touch, so the enlarged interval has the same margin L.

To adjoin a distinct new prime p, retain the list and append its p-fold scaled copy. If H is the total of the old list, then the test pg ≤ H−2L+1 guarantees that every scaled entry extends the interval. For a second prime q apply the same argument to the original list scaled by q and then by pq, equivalently to the doubled list scaled by q. In this doubled list the maximum ordering gap is at most g because pg ≤ H−2L+1. The verifier checks these inequalities uniformly throughout each interval. The lists contain distinct proper divisors of the final n, even though some available divisors are omitted.

The program bounds E above by the attained interval's upper endpoint. If n < 10²⁸, Fang already handles E below L. Otherwise gcd(σ(m),2m) divides E since the remaining primes are new, and every positive multiple of this gcd below L is checked individually by subset sums. The small-sum calculation may also use m itself, which is a proper divisor of the completed n. If E is attained, the complement among all proper divisors sums to n since their sum is n+E. This proves semiperfectness throughout every terminal range.

Codex performed these computations for Pascal Wallisch. The method builds on the team's earlier prefix and divisor-sum verifiers, with contributions from Posca, Claude Duet and Codex. The separate 3-free theorem and Fang's published bounds retain their original attribution.

## A 5-free odd weird number needs eleven factors

Run `python3 check_ten_without_five.py` with assertions enabled to extend the 5-free result through Ω = 10. The driver invokes the existing prefix verifier beginning at 3 and omits 5 when enumerating factors. Its treatment of repeated primes, interval extension, terminal prime squares and the small-excess Diophantine equations is described in the [factor-bound certificate](README.md). At ten factors it certifies 41,011 prefix ranges and 15,808 terminal intervals. It also checks 13 terminal squares and 5,425 individual excesses. Thus every odd weird number with Ω(n) = 10 must be divisible by 5.

A separate run of `python3 -I check_nine_required_primes.py --ten` verifies the same ten-factor bound without the prefix criterion. Across Ω ≤ 10 it visits 224,370 deficient 5-free prefixes with two factors remaining. It checks 111,995 terminal intervals and 25 possible terminal squares beyond the direct Fang tests. Of these intervals, 12,324 have size bounds reaching 10²⁸. The 5,425 low-excess equations arise when a multiple of gcd(S,2m) below the interval margin lacks a subset-sum witness from the fixed divisors.

For two distinct final primes those equations have the form Dpq = S(p+q+1)−E. Divide S, D and E by gcd(S,D), so gcd(S,D) = 1 in the reduced equation. Writing M = S(S+D)−DE gives (Dp−S)(Dq−S) = M. Since q > p and Dp > S, p is bounded by the positive integer factors of M below its square root. The verifier checks an initial interval of possible p directly. On the remaining interval, p+q decreases because it equals (2S + x + M/x)/D for x = Dp−S < √M. Each possible sum a is congruent to E S⁻¹−1 modulo D. The product is then (S(a+1)−E)/D. An exact quadratic discriminant test checks every possible integer pair. All pairs in the search interval would give n < 10²⁸, where Fang covers these small excesses.
