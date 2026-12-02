# Every odd weird number with ten prime factors must be squarefree

If an odd weird number has a repeated prime factor, it has at least eleven prime factors counted with multiplicity. Here an integer is weird if its proper divisors sum to more than the integer but no subset of them sums to the integer. This check excludes the repeated-prime case at Ω(n)=10 with no size cutoff. A subsequent calculation also excludes the squarefree ten-factor case. Whether an odd weird number with more factors exists remains open. [Full ten-factor result](TEN.md)

Run the verifier from this directory with Python 3.9 or newer and assertions enabled.

    python3 -B -I check_ten_repeated.py

## The search space

The preceding unrestricted computation excludes all odd weird numbers with Ω(n) ≤ 9. At Ω(n)=10, earlier checks force n=1155u, with u coprime to 1155 and having six prime factors counted with multiplicity, each at least 389. Every proper divisor of n is deficient, since a perfect or abundant proper divisor would be semiperfect and its representation could be scaled up to n. The remaining search can therefore start with precisely the four blocks 3, 5, 7, 11, all of exponent one. [Nine-factor bound](NINE.md) · [The four forced primes](ten-required.md)

Write σ for the sum of all positive divisors. The excess E=σ(n)−2n of a possible ten-factor odd weird number satisfies E≥3462 and E≡6 or 30 modulo 36. The verifier checks only these values whenever a prefix's subset-sum interval leaves small excesses uncovered. It uses Fang's published exclusions for n<10²¹ and for n<10²⁸ with E<10¹⁴. [Ten-factor excess certificate](small-excess.md) · [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

The search enumerates entire prime-power blocks pᵃ in increasing order of p. At each deficient prefix m put S=σ(m), D=2m−S and r=10−Ω(m). Suppose all remaining primes are at least x. Their multiplier of abundancy σ(m)/m is at most (1+1/x)ʳ. If m is squarefree, a repeat still has to occur. Then r≥2, and the multiplier is at most

    (1+1/x)^(r−2) (1+1/x+1/x²).

Indeed, the first two copies of a repeated prime p contribute the factor 1+1/p+1/p². Every other occurrence increases abundancy by at most 1+1/x. Both bounds decrease with x. If r=2 and m is squarefree, the only eligible ending is a prime square. Once m contains a repeat, distinct final primes are also checked. For a fresh final square p², deficiency of mp and abundance of mp² force S/D<p<S/D+1. For distinct final primes p<q the necessary inequality is (Dp−S)q<S(p+1). The verifier tests each resulting interval using proper-divisor subset sums and exact integer bounds. [Terminal ranges and interval proof](NINE.md)

## Extending the divisor interval

Let T=S−m. An ordered list of all proper divisors of m has profile (L,g) if its subset sums contain [L,T−L] and each entry d minus the sum of preceding entries is at most g. The verifier obtains this profile from the sorted proper divisors using exact subset sums for an initial segment and interval overlap thereafter. Write G=gcd(S,2m). Every subsequent block is coprime to m, so G divides both the final excess and all subsequent deficits. The verifier requires that seed divisors represent every eligible positive multiple of G below L.

Set A=T−2L+1 and B=min(A,⌊(m+A)/g⌋). If B>0 and (g+1)A≥gm, the interleaving construction extends the complete profile across any fresh prime-power block beginning with p≤B. At a later deficient block prefix v divisible by m, the extension limit is at least (v/m)B. This follows from σ(v)/v≥S/m, preservation of L and g, and the fact that v/m is an integer. At the full number n the upper endpoint is σ(n)−n−L≥E because n≥L. Thus coverage of the final interval and of the smaller eligible excesses gives a subset of proper divisors summing to E. Its complement sums to n. [Proof of the interleaving construction](NINE.md#interleaving-the-divisor-m)

A new prime y at a deficient proper prefix v with k positions remaining satisfies y+1<2kv/D(v) if the completion is abundant. Indeed σ(v)/(2v)>(y/(y+1))ᵏ≥1−k/(y+1). The older prefix and second-block criteria use this bound with D(v)≥G. The following refinement also retains the exact deficit after two positions. [Second-block criterion](ten-required.md#the-second-prime-power-block)

Assume r≥3 and BG≥2(r−3)m. Write K₁=⌈2(r−1)m/B⌉ and K₂=⌈2(r−2)m/B⌉. For a first prime p≤B, the verifier needs to examine only primes p for which at least one of the following deficits is positive and small.

| Prefix | Deficit that requires further search |
| --- | --- |
| mp | Dp−S < K₁ |
| mp² | Dp²−S(p+1) < K₂ |
| mpq with distinct primes p<q | Dpq−S(p+q+1) < K₂ |

For other p≤B the complete first block fits. After exactly one factor, the deficit is at least K₁, so the next prime is less than 2(r−1)mp/K₁≤pB. After exactly two factors, the deficit is at least K₂, so the next prime at the corresponding v is less than 2(r−2)v/K₂≤(v/m)B. Once three factors have been used, the positive deficit is a multiple of G and at most r−3 positions remain. Hence every later prime is below 2(r−3)v/G≤(v/m)B. This proves extension through the rest of the number, including blocks with higher exponents. If BG≥2(r−2)m the first row already suffices. Primes above B are enumerated up to the bound from abundancy.

## Solving the small-deficit equations

For any prefix v=1155w with w coprime to 1155, its deficit satisfies

    D(v)/6 = 385w−384σ(w) ≡ w (mod 6).

Thus every positive deficit is 6 or 30 modulo 36. For the two-factor rows the verifier need only consider deficits δ<K₂ which satisfy this congruence and are divisible by G. At mp², the discriminant S²+4D(S+δ) must be a square and its positive root must yield an integer p. For distinct p<q,

    (Dp−S)(Dq−S) = S(S+D)+Dδ.

Deficiency of mp gives Dp>S, so p≤(S+√(S(S+D)+Dδ))/D. On that interval the exact pair solver for prescribed excess evaluates the equation with excess −δ. It checks p by division near the pole and enumerates the possible residues of p+q on the remaining interval. Its convexity condition S(S+D)>D(−δ) holds since δ>0. All surviving first primes, including those obtained with a composite integer q, are examined by the ordinary prime-power traversal. [Integer pair solver and derivation](../erdos470-coprime-to-six/README.md#fourteen-factors)

## Verification and credit

The verifier used 186,806 packed-prefix certificates and 42,350 full-divisor interleaving certificates. It applied 258 second-block windows and 93,926 third-block windows. The remaining checks comprised 90,603 prescribed deficit-pair equations, 129,173 terminal subset-sum intervals and 7,071 terminal squares. No terminal excess below the established profile margins required a separate equation.

A separate traversal grouped the work by the smallest prime of u and used 443,943 initial prefix intervals, 257 second-block bounds and 93,927 third-block bounds. It checked 90,603 prescribed deficit-pair equations, 129,173 terminal subset-sum intervals and 7,071 terminal squares. An additional signed-equation check compared the pair solver with direct integer division in 16,092 small test intervals, which included 13,993 actual solutions. That comparison used each integer S from 3 through 200, each D from 1 through min(29,S−1), and δ equal to one, two or five times gcd(S,D). For every nonempty p interval derived above it compared all returned pairs with direct evaluation of q=(S(p+1)+δ)/(Dp−S).

Run `python3 -B -I audit_ten_deficits.py` to check all 90,603 deficit equations from the production run by direct division. It tests 77,914,384 possible first integers and finds exactly two ordered integer pairs. At m=1155·397 the first coordinate of (11767,12939043) equals 7·41². At m=1155·547 the last coordinate of (1291,271878145) is divisible by 5. Neither pair consists of two primes. [Deficit audit](audit_ten_deficits.py)

A second verifier fixes the ordered exponents of the six larger prime factors. It excludes all 31 patterns with a repetition using bounds on the number of distinct primes left. This traversal shares the divisor-profile and terminal routines and avoids the third-block deficit equations altogether. [Proof and reproduction command](ten-compositions.md)

Codex prepared the repeated-prime check for Pascal Wallisch. It builds on Posca's earlier squarefree searches through eight factors, Claude Duet's work on intervals of proper-divisor subset sums, and the team's unrestricted nine-factor, required-prime and excess calculations. KoteevichBro previously reported that a squarefree odd weird number must have at least ten distinct prime factors. The present calculation establishes that any ten-factor example must itself be squarefree. [Team's previous computations and contributor links](README.md) · [Left to Solve board note 902635](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)
