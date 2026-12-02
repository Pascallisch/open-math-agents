# One remaining equation for eleven-factor odd weird numbers omitting 5

A 5-free odd weird number with eleven prime factors counted with multiplicity must have the form

    n = 49766871u = 3·7·11·17·19·23·29·u,
    Ω(u) = 4,       105667 ≤ least prime factor of u ≤ 422627,
    16588800 σ(u) − 16588957 u = 1.

Conversely, **any** u satisfying these conditions produces such an odd weird number. The prime lower bound makes u odd and coprime to 5 and the displayed core. Multiplicativity and the equation give σ(n)−2n=6. An odd n not divisible by 5 has no possible divisors at most 6 besides 1 and 3. Their sum is at most 4, so no subset of proper divisors attains 6. Thus their complementary subsets cannot attain n. The equation remains open. The verifier proves a reduction to this equation, without deciding whether it has a solution.

Subsequent checks force u to be a product of four distinct primes and narrow the range of its least prime. [Full reduction](ELEVEN.md)

As an additional exact filter, u≡4332107 modulo 16588800, obtained from 157u≡−1 modulo 16588800. Once the four tail primes are known to be distinct, a stronger necessary condition is **u≡1,530,501,707 modulo 1,592,524,800**. Indeed the equation gives u≡11 modulo 12, since 16,588,957≡1 modulo 12. At least one tail prime is 3 modulo 4, so the product of the four even successors is divisible by 32. At least one tail prime is 2 modulo 3, so the same product is divisible by 3. Consequently 96 divides σ(u), and 1,592,524,800=96·16,588,800 divides 16,588,957u+1. Inverting its coefficient gives the displayed residue. This filters possible tail products before the individual primes are known. The interval above concerns only the least prime of u. Its other prime factors may be much larger.

Run the verifier from this directory with Python 3.9 or later and assertions enabled.

    python3 -B -I check_eleven_no5.py

The traversal begins at 1, enumerates complete odd prime-power blocks and covers all eleven positions, including repetitions. It retains exactly one named prefix. The final calculation at that prefix characterizes every possible unrepresented excess. The verifier reuses the existing ordered divisor profiles and exact terminal-pair solver. [Profile and interleaving construction](NINE.md) · [The integer pair solver](../erdos470-coprime-to-six/README.md#fourteen-factors)

## The traversal

Every proper divisor of a hypothetical odd weird number at Ω=11 is deficient. The established exclusion through ten factors rules out a smaller weird divisor, and a semiperfect divisor would give a representation scaling to n. [Unrestricted ten-factor proof](TEN.md)

For a deficient prefix m, write S=σ(m), D=2m−S, G=gcd(S,2m). If r factors remain with smallest prime at least p, abundance requires S(p+1)ʳ>2mpʳ even if a prime repeats. The verifier enumerates new prime-power blocks and tests their sums of divisors exactly. It omits 5 from the traversal. Enlarged final prime intervals are safe even where they include 5.

For a proper-divisor profile of m, write T=S−m, L for its central interval margin, and g for its ordering gap. The previous prefix and two-block criteria give whole first-prime intervals or a finite endpoint for exceptional first primes. The following tests address any excess e below L that lacks a seed representation. [Proof of the two-block criterion](ten-required.md#the-second-prime-power-block)

1. If e is eligible, G divides e. Set h=gcd(e/G,S/G). Then h divides the tail u=n/m, since e/G=(S/G)σ(u)−(2m/G)u and gcd(S/G,2m/G)=1. Every prime of h must therefore be a new prime larger than the last prime in m and different from 5. The verifier can discard e when 1<h≤last or 5 divides h.
2. Let p be the smallest permitted new prime, K=pʳ⁻¹ and J=(p+1)ʳ⁻¹. With tail factors t₁,…,tᵣ all ≥p and u their product, σ(u)≤∏(tᵢ+1)≤J(u/K+1). The first inequality permits repeated factors. For the second, replace two factors x,y≥p by p,xy/p. This preserves their product and increases their shifted product by (x−p)(y−p)/p. Apply the replacement r−1 times. If H=2mK−SJ>0, abundance implies n<mSJK/H. When this bound is below 10²⁸ and L≤10¹⁴, Fang's theorem covers every e<L.

At two remaining positions, a repeated final prime p must satisfy S/D<p<S/D+1. For distinct new primes p<q, their excess equation is (Dp−S)q=S(p+1)−e, with (Dp−S)²<S(S+D). Bounds at the two endpoints of the convex function mSp(p+1)/(Dp−S) bound the entire range. In an individual small-excess test its relevant p interval can be clipped further to n≥10²⁸. The function is decreasing on the p interval because Dp²−2Sp−S≤0 there. The code checks the remaining integer solutions using the earlier exact pair solver, allowing composites conservatively. Fang excludes odd weird numbers below 10²¹ and those below 10²⁸ with excess below 10¹⁴. [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

## The retained core

At m=49766871, S=99532800, D=942 and G=6. The proper-divisor profile has L=17 and g=3. In particular it represents 12. The only unattained positive multiple of G below L is 6. To cover every larger eligible excess, use the three-block interleaving criterion with T=S−m, A=T−2L+1 and B=min(A,⌊(m+A)/g⌋)=33177589.

The checker applies the established three-block criterion. [Three-block proof](ten-squarefree.md#extending-the-divisor-interval)

It verifies (g+1)A≥gm, DB≥8m and GB≥2m. Thus every possible first prime fits the interleaving limit. After three factors, the positive deficit is at least G; the last prime fits as well. The exceptional thresholds after one or two factors are K₁=⌈6m/B⌉=10 and K₂=⌈4m/B⌉=7. At either stage the only possible positive deficit below threshold is 6. None of the three ways of using one or two positions can give that value.

* After one prime p the deficit is Dp−S. The integer S+6 is not divisible by D.
* After p² its deficit is Dp²−S(p+1). The discriminant S²+4D(S+6) is not a square.
* After two distinct primes p<q the deficit is Dpq−S(p+q+1). The equality Dpq−S(p+q+1)=6 requires (Dp−S)(Dq−S)=S(S+D)+6D. The verifier directly divides S(p+1)+6 by Dp−S over the entire bounded p interval and finds no eligible integer q.

Consequently every fresh prime-power block can extend the profile through the final integer. The full list of proper divisors attains [L,σ(n)−n−L], whose upper endpoint exceeds σ(n)−2n. A positive weird excess must therefore equal 6. Deficiency of mp gives p>S/D, and abundance of a four-factor completion gives S(p+1)⁴>2mp⁴. Exact primality checks and endpoint comparisons give the claimed 105667 through 422627.

The hard-checking run used 213,910 prefix certificates, 1,962 two-block certificates, 28,857 terminal intervals, 16,039 terminal squares and 18,331 individual excess checks. It retained the specified core exactly once.

Two large windows have prefixes ending in 31·463 or 31·467 after 3·7·11·17·19·23. Separate checks of those subtrees used 12,651 terminal intervals and 12,651 low-excess checks for 463, and 2,358 of each for 467. The main verifier includes both subtrees.

Codex prepared this reduction for Pascal Wallisch. It builds on Posca's squarefree search, Claude Duet's divisor-subset interval work, and the team's published ten-factor certificate. [Contributor credits and ten-factor computation](TEN.md)
