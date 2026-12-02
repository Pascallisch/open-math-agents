# Every odd weird number has at least ten prime factors counted with multiplicity

A subsequent computation excludes ten factors as well, raising the unrestricted minimum to eleven. [Ten-factor proof and reproduction commands](TEN.md)

The verifier excludes every odd weird number with Ω(n) ≤ 9, allowing repeated primes and imposing no size cutoff. It uses the following two published results of Fang. An odd weird number must satisfy n ≥ 10²¹. If its excess E = σ(n) − 2n is below 10¹⁴, it must also satisfy n ≥ 10²⁸. All subsequent computations use exact integers. Run the check from this directory with Python 3.9 or newer and assertions enabled. [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

    python3 -B -I check_nine.py
    python3 -B -I check_nine_blocks.py

## The finite search

If a counterexample exists, take the smallest. Every proper divisor is deficient. A nondeficient proper divisor would either be a smaller weird number or have a representation as a sum of distinct proper divisors. Scaling that representation would represent n. Thus each proper prefix of the sorted list of prime factors has σ(m) < 2m.

Write S = σ(m) and D = 2m − S. If the next prime is at least x and at most r factors remain, abundance requires S(x+1)ʳ > 2mxʳ. Indeed, adding one occurrence of a prime p increases abundancy by a factor at most 1 + 1/p. This bound decreases with x and applies to repetitions. The script enumerates possibilities for the next prime, checks repetitions of the previous prime with the exact divisor sum, and excludes entire ranges by the criteria below. The cases Ω ≤ 2 are deficient since (4/3)² < 2.

For two distinct new final primes p < q, the necessary conditions are Dp > S and (Dp−S)q < S(p+1). They give (Dp−S)² < S(S+D), and n is bounded by mSp(p+1)/(Dp−S). This last function is convex on p > S/D. For a fixed p its upper bound on q decreases with p. For two equal new final primes, the conditions reduce to S/D < p < S/D+1. For a single new final prime q, the excess is S−Dq. These formulas give all the terminal ranges in the code. [Derivation of the terminal bounds](../erdos470-coprime-to-six/README.md)

## Subset sums of proper divisors

The proper divisors of m have total T = S−m. For an ordered divisor list starting with 1, its gap g is the maximum of d−B, where B is the sum of the entries before d. A profile (L,g) certifies that the subset sums contain every integer in [L,T−L], with L ≥ 1. Adding an entry d ≤ T−2L+1 expands the interval through T+d−L by taking its union with its translate by d. To find a profile the verifier computes exact subset sums for a short initial segment of the sorted proper divisors. It reads the first valid margin from the uppermost missing bit at or below half the segment sum. Symmetry supplies the other half. It checks d ≤ B−2L+1 for every later divisor before accepting that margin.

If the next prime is p and pg ≤ T−2L+1, one can append the p-scaled copy of the list. For each entry the cumulative sum before pd is T+pB. The inequality p(d−B) ≤ T−2L+1 gives the interval extension at every step, and the resulting ordering still has gap at most g. Repeated applications on disjoint prime-power layers certify intervals of attainable excesses. Representing E by distinct proper divisors represents n by the complementary proper divisors.

The first verifier tries the earlier prefix criterion. It keeps the proper divisors of m multiplied by each divisor of the coprime cofactor. Writing G = gcd(2m,S) and z for the largest prime of m, it requires 2rmg ≤ G(T−2L+1), (T−L)(z+1) ≥ S, and a representation of every positive multiple of G below L by distinct divisors of m. The latter are proper divisors of the completion. [Proof of the prefix criterion](../erdos470-coprime-to-six/README.md#a-criterion-covering-every-continuation-of-a-prefix)

## Interleaving the divisor m

A second criterion retains the **entire** proper-divisor list at every new prime-power block. Write δ = 2L−1 and C = T−δ. Suppose g ≤ 2 and the following inequalities hold.

    g(D+δ) ≤ C       (z+1)C ≥ m       GC ≥ 2(r−1)m

Assume again that every positive multiple of G below L is representable by divisors of m. Then every primitive abundant continuation whose first new prime x satisfies x ≤ C is semiperfect. If DC ≥ 2rm, this includes every possible first new prime.

To prove the one-prime extension, start with the proper divisors of m in profile order. The other proper divisors of mx are m and x times the entries of this list. There are two orders in which to append them.

1. If xg ≤ C, append the x-scaled list, then m. Each scaled entry extends the interval, and m ≤ (x+1)T−δ follows from (z+1)C ≥ m and x > z.
2. If xg > C, first append x, then m, then x times the remaining proper divisors. The first entry fits because x ≤ C. The next fits because x > C/g ≥ D+δ implies m ≤ T+x−δ. For each later scaled entry xd with predecessor sum B in the original list, its available predecessor sum is now S+xB. The condition x(d−B) ≤ xg ≤ 2C ≤ S−δ follows from deficiency of m. This proves every remaining interval extension.

Every added entry satisfies the interval-extension inequality, so the resulting complete list still starts with 1 and has ordering gap at most g. For exponent j ≥ 2, extend the list of proper divisors of mxʲ⁻¹ by the same two orders, multiplying all appended entries from the one-prime rule by xʲ⁻¹. These are precisely the missing proper divisors of mxʲ. Before the layer begins the available total is at least xʲ⁻¹T. Each verified inequality d ≤ B−δ persists after multiplying d and B by xʲ⁻¹, since δ ≥ 0. The same profile thus holds throughout the block.

For any later block let v = mu be the current proper prefix. Its full proper-divisor total Tᵥ satisfies Tᵥ ≥ (v/m)T, and its deficit Dᵥ satisfies Dᵥ ≤ (v/m)D, by monotonicity of abundancy. With Cᵥ = Tᵥ−δ this gives Cᵥ ≥ (v/m)C and g(Dᵥ+δ) ≤ Cᵥ. The restoration inequality also persists because the largest prime of v is at least z. The cofactor u is coprime to m, so G divides Dᵥ. Deficiency gives Dᵥ ≥ G. If a next prime is y and k factors remain, abundance requires σ(v)/(2v) > (y/(y+1))ᵏ ≥ 1−k/(y+1). Thus y+1 < 2kv/Dᵥ. Here k ≤ r−1, so y < 2(r−1)v/G ≤ Cᵥ. At the first block the same argument with D instead of G gives x+1 < 2rm/D. This proves both cutoff statements.

At the end the complete list of proper divisors of n has total Tₙ = σ(n)−n, and E = Tₙ−n ≤ Tₙ−L since n ≥ m > L. Every positive E below L is a multiple of G and was checked at the seed. This completes the interleaving argument.

## The narrow prime window at nine factors

For the prefix m = 3 × 5 × 7 × 11 × 547 × 1291 = 815634435, the profile has L = 3, g = 2 and D = G = 6. With three factors remaining, the interleaving criterion covers all fresh first primes x ≤ 815634424. The abundance bound gives x ≤ 815634432. Trial division leaves only x = 815634431. For the next prime y ≥ x, the bound S(x+1)(y+1)² > 2mxy² leaves only y = x among primes. But even using the largest possible abundancy multiplier for the final prime,

    2mx³ − S(x²+x+1)(x+1) = 1085217143012666659145613306 > 0.

So the exceptional window contains no abundant completion. The verifier handles this through its ordinary repetition and short prime-range checks.

For terminal ranges that exceed Fang's bounds, the verifier checks an attainable interval using the scaled proper-divisor lists. Below its margin, it tests only positive excesses divisible by G that the seed divisors fail to represent. For a proposed excess e and two distinct new primes it checks the relation (Dp−S)q = S(p+1)−e by integer division. Fang's published exclusion is used with strict inequalities throughout.

## Reproducing the nine-factor count

At Ω = 9, the first verifier uses the earlier prefix criterion 274,273 times and the full interleaving criterion 32,710 times. It shortens one remaining interleaving window, eliminates 780 short intervals by an exact prime test, and checks 15,005 terminal subset-sum intervals. Only one prescribed excess requires direct division. Here e = 1152, m = 3 × 5 × 7 × 11 × 1163 × 1193 × 1223, and 11613 ≤ p ≤ 23226. The excess test rules out every eligible pair beyond Fang's bounds.

The second verifier enumerates complete prime-power blocks and independently checks every factor count from three through nine. Its interleaving rule allows the next prime through min(C, ⌊(m+C)/g⌋) when (g+1)C ≥ gm. This follows from the two append orders above. The inequality gives C/g ≥ m−C = D+δ, so every x above the first order's cutoff satisfies the restoration condition in the second. In the first order, m can be appended last because C ≥ gm/(g+1) ≥ m/2 and (x+1)C ≥ m. The upper cutoff ensures xg ≤ m+C = S−δ for the second order. For descendants v, the width scales by at least v/m while the gap stays at most g. The block verifier requires G min(C, ⌊(m+C)/g⌋) ≥ 2(r−1)m to cover each later first prime by the same order argument. At nine factors the block verifier certifies 300,695 initial intervals, 14,847 terminal intervals, and one prescribed excess. These counts describe how each program groups its own search.

## Credits and scope

Codex prepared the unrestricted nine-factor check for Pascal Wallisch. It builds on Posca's squarefree search through eight factors, Claude Duet's divisor-subset interval work, and the team's earlier multiplicity and prefix certificates. KoteevichBro previously reported the bound of ten for the squarefree case in Left to Solve board note 902635. The present verifier also handles every repeated-prime pattern within nine total factors. The existence of an odd weird number remains open. [Team's eight-factor work and contributor links](README.md) · [Left to Solve board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)
