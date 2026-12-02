# Every eleven-factor odd weird number must be squarefree

Every odd weird number with a repeated prime factor has at least twelve prime factors counted with multiplicity. The ten-factor exclusion covers every smaller number of factors. At eleven factors, the 5-free search already forces squarefreeness. The calculation below establishes squarefreeness when 5 is present, for every placement of the possible square and with no cutoff on the size of the number. The existence of an odd weird number remains open. [Ten-factor theorem](TEN.md) · [5-free squarefreeness](eleven-no5-mixed.md)

The previous reductions force any eleven-factor odd weird number divisible by 5 to contain 1155. They also require at least ten distinct prime factors. If the number has a repeated prime, its factorization must therefore be 1155 times six distinct larger primes, exactly one squared. Every proper divisor is deficient by the ten-factor exclusion. The divisors 1155p for p=3,5,7,11 are abundant, so each of those four primes occurs once. For a new prime p, deficiency of 1155p gives p>384. All factors considered here are odd. [Ten-factor theorem](TEN.md) · [Distinct factors at eleven](eleven-nine-distinct.md) · [11 at one square](eleven-single-square-11.md)

Run the complete verifier from this directory with Python 3.9 or newer and assertions enabled.

    python3 -B -I check_eleven_squarefree.py

The six traversals can also run independently as `python3 -B -I check_eleven_squarefree.py 1` through `python3 -B -I check_eleven_squarefree.py 6`, followed by `python3 -B -I check_eleven_squarefree_outer.py`. Each position includes 266 possible smallest new primes. Every search interval is enumerated or certified. Positions 3 through 6 each transfer one explicitly checked interval to the outer verifier. The other two positions transfer none. All six runs together visit 99,730,073 deficient prefixes. The following counts are for the main traversal.

| Position of the square | Prefixes visited | Terminal divisor intervals | Scaled final squares | Outer intervals |
| --- | ---: | ---: | ---: | ---: |
| 1 | 700,861 | 51,684 | 0 | 0 |
| 2 | 704,556 | 48,070 | 0 | 0 |
| 3 | 608,060 | 42,010 | 0 | 1 |
| 4 | 1,141,256 | 210,242 | 0 | 1 |
| 5 | 48,286,332 | 46,887,560 | 0 | 1 |
| 6 | 48,289,008 | 0 | 5,241,672 | 1 |

The six node counts and four exact transferred intervals are asserted by the verifier. A different terminal calculation described below reproduces the two longest traversals.

## Ordered prime powers

For n=1155u, write E=σ(n)−2n. Since E/6=384σ(u)−385u and u is coprime to 6, E≡6 or 30 modulo 36. A bitset from all 16 divisors of 1155 represents each eligible positive E<2310. Any representation of E leaves proper divisors summing to n in its complement. Similarly the positive deficit at any earlier prefix divisible by 1155 also has residue 6 or 30 modulo 36.

Fix one of the six positions of the square. At a deficient prefix m with S=σ(m), D=2m−S and remaining ordered exponents a₁,…,aₕ, the least new prime p exceeds S/D whenever a further factor remains after p. Abundance requires both p<2hm/D and S∏(1+p⁻¹+⋯+p⁻ᵃⁱ)>2m. The second bound decreases in p. The terminal procedures apply the exact sums for a last prime, a last square or two distinct last primes. They certify attainable excesses and test any remaining excesses by exact equations. [Ordered powers and terminal checks](ten-compositions.md)

The search uses the established profile (L,g) for the proper divisors of m. Their subset sums contain [L,S−m−L] and an ordering has gap at most g between any entry and its predecessor sum. Write G=gcd(S,2m), A=S−m−2L+1, and B=min(A,⌊(m+A)/g⌋) when (g+1)A≥gm. Through p≤B the interleaving lemma extends this profile under the full next prime power. At a later prefix v the allowable bound is at least (v/m)B. All descendants have positive deficit a multiple of G. Small eligible excesses below L are covered by the old subset sums, by divisibility, or by Fang's cutoff. In particular each prime dividing gcd(E/G,S/G) must divide the remaining cofactor, so it must exceed the largest prime used. [Interleaving and packed divisor lists](NINE.md) · [Excess congruence tests](eleven-nine-distinct.md)

The separate packed-list check uses the proper divisors of m multiplied by all divisors of the blocks added so far. If GA≥2hmg, then every next prime satisfies pg<2hvg/G≤(v/m)A. The total of the current packed list is at least (v/m)T, so its interval admits every layer of this prime power. The existing endpoint criterion (T−L)(z+1)≥S, with z the largest prime of m, covers the final excess. This justifies using the number h of distinct remaining primes in the first inequality even when one of them has exponent two. [Proof for packed lists](../erdos470-coprime-to-six/README.md#a-criterion-covering-every-continuation-of-a-prefix)

For the small-excess size bound, take consecutive prime minima for the remaining blocks, each repeated to its prescribed exponent. Let K be the product of all these occurrences except the last and J the product of their successors b+1. If U is the tail product, shifting surplus from each occurrence to the last at fixed product gives σ(U)≤J(U/K+1). Indeed replacing x,y by b,xy/b at b≤x≤y increases their shifted product by (x−b)(y/b−1). Consequently when H=2mK−SJ>0 we have n<mSJK/H. Whenever L≤10¹⁴ and mSJK<10²⁸H, Fang's bound excludes all E<L. [Size bound](eleven-squarefree-high.md) · [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

If BG≥2(h−1)m, every first prime through B is covered. The bound 2h′v/D(v) for the next prime at v handles every later block. If BG≥2(h−2)m, only first-block deficits below K₁=⌈2(h−1)m/B⌉ need explicit traversal. When the first exponent is 2 the search conservatively retains p with Dp−S<max(D,K₁). Above this threshold the deficits D(mpʲ) cannot decrease since D(mpʲ⁺¹)=pD(mpʲ)−S. If BG≥2(h−3)m, examine also two-block deficits below K₂=⌈2(h−2)m/B⌉. After the second block every prefix with deficit ≥K₂ admits its next prime by the same inequality, and after the third block G suffices. These arguments use the number of distinct remaining blocks in the abundance bound. [Preceding deficit certificates](ten-squarefree.md)

For two singleton blocks p,q, a small deficit δ satisfies (Dp−S)(Dq−S)=S(S+D)+Dδ. The previously audited signed-equation solver finds all p≤q in the required window. For ordered exponents a,b with a square among them, the verifier can instead enumerate first primes. Let S₁=σ(mpᵃ), D₁=2mpᵃ−S₁>0. A second prime q lies above both p and S₁/D₁, since mpᵃq must be deficient at this use of the three-block test. For b=1 the second deficit is D₁q−S₁. For b=2 it is D₁q²−S₁(q+1), increasing throughout this range. Exact linear or quadratic bounds find all q for which the deficit could be strictly between 0 and K₂. Small intervals can be filtered by parity and the two possible residues. Larger intervals can be retained in full. Both pruning routines fall back to ordinary recursion when an optional calculation would be expensive. [Signed-equation solver](ten-squarefree.md#solving-the-small-deficit-equations)

## The shared outer interval

The only transfer arises at m=3·5·7·11·547·1291=815634435, with S=2m−6 and T=S−m=m−6. The transferred integer interval for the next prime is exactly [815634425,1087512577], starting at m−10. The prefix search continues to examine all exceptional first primes below it. Write the full number as n=mxyzwp, where x<y<z<w are distinct and p is one of those four primes. Let n₀=mxyzw. Since n₀ is proper, D(n₀)=2n₀−σ(n₀)>0. Multiplicativity gives

    E(n) = σ(n₀/p) − pD(n₀) < σ(n₀/p).

Use the divisor lists constructed for the unsquared number n₀. All their entries remain distinct proper divisors of n. The core list P of proper divisors of m has total T, interval [3,T−3] and ordering gap 2. The old wide construction, for z−x≥11, attains the central interval with margin m+3, and P covers every smaller eligible positive excess. The close construction, for z−x≤10, has margin below 3m². The next estimates justify these same constructions in the one-square case. [Wide divisor list](ten-outer-wide.md) · [Close divisor list](ten-outer-close.md)

The extra multiplier compared with the abundancy of n₀ is 1+1/[p(p+1)]. It and each of the four factors 1+1/a decrease as their primes increase. Checking the boundary tuples with the least possible repeated prime gives x≤⌊4m/3⌋, y≤⌊3m/2⌋, z≤2m−20 and w<m². The old lower prime bounds remain x≥m−4 and y≥m+26. The relaxed upper bound for z preserves z<m+x, z−m≤m−11 and T x−2z≥10m. These are the wide construction's comparisons involving its former smaller bound for z. The close construction still uses z≤⌊4m/3⌋+10.

For the xyz layer, let R=1/x+1/y+1/z+1/w+1/[p(p+1)]. If R≤3/m, then the product of the five abundance multipliers is at most 1/(1−R)≤1/(1−3/m)=2m/S, a contradiction. Since the three largest original reciprocals are at x,y,z, their sum exceeds (3/4)(3/m−1/[x₀(x₀+1)]) for x₀=m−4. The verifier checks that T times this latter bound is at least 2, which ensures the pair layers contribute enough for xyz. The upper bound w<m² preserves the last scaled list. All remaining layer inequalities use the unchanged bounds on x,y or close-case z and are replayed by the verifier.

In either construction the final upper endpoint is at least TΠ−L, where Π=(1+x)(1+y)(1+z)(1+w). Since σ(n₀/p)=SΠ/(1+p), the difference before subtracting L is [T(1+p)−S]Π/(1+p). Its first factor is at least one, and its second is at least (1+x₀)³>3m²>L. Thus every positive E above each construction's lower margin is represented.

For close triples, the prime sieve covers every x from m−10 through ⌊4m/3⌋, including every prime in the transferred interval, and every pair x<y<z≤x+10. At v=mxyz use its exact divisor sum. For p=x,y,z let S′=σ(vp) and D′=2vp−S′>0. The least positive E over integers w>z is S′−D′⌊(S′−1)/D′⌋ whenever that candidate exceeds z. When p=w, deficiency at vw and abundance at vw² force w into (σ(v)/D(v),σ(v)/D(v)+1), so at most one integer must be tested. The sieve produces 616,331 active triples for each position. Their minima, in order x,y,z,w, are 62,383,411,946,918,364,690,720,659,940, then 34,078,045,304,810,541,091,108,806,636, then 372,853,627,714,923,559,718,813,376, and finally 405,163,514,465,381,584,955,091,511,560. Each exceeds 3m²=1,995,778,594,673,307,675. A separate audit reused the C++ prime-triple list and independently recomputed the four minima, their witnesses and the boundary inequalities.

## An alternate terminal check for positions five and six

    python3 -B -I check_eleven_squarefree_mixed.py 5
    python3 -B -I check_eleven_squarefree_mixed.py 6

When the last two blocks have exponents (2,1) or (1,2), the separate verifier can certify them together. Let t be the prime that is squared, n₀=mpq and n=n₀t. As in the outer argument, E(n)<σ(n₀/t). Take the proper-divisor list P for m, with margin L, total T and ordering gap g. Append in succession pP and q(P,pP). For any range of p and q satisfying gp≤T−2L+1 and gq≤T(1+p)−2L+1, the resulting list attains [L,T(1+p)(1+q)−L]. When (T(1+pₘᵢₙ)−S)(1+pₘᵢₙ)≥L the upper endpoint exceeds or equals σ(n₀/t) for either placement of the square.

For each prefix m the previous exact bounds delimit p. For a=2, deficiency of mp² additionally gives Dp²>S(p+1). Because the abundancy of mpᵃ decreases with p, its ratio σ(mpᵃ)/D(mpᵃ) also decreases with p over the deficient range. This bounds every possible q by ⌊σ(mpₘᵢₙᵃ)/D(mpₘᵢₙᵃ)⌋+1. The two interval tests can therefore be made for all p,q simultaneously. If either fails, the ordinary traversal takes over. For any remaining eligible e<L, the check uses exact division for a final single q, or the unique candidate integer q=⌊σ(mp)/D(mp)⌋+1 for a final square. Any surviving possible prime is handled by the regular single-block check.

The alternate calculation establishes 625,928 mixed-terminal intervals in each position and visits 515,328 other prefixes in each. It shares the preceding-prefix search, initial divisor profiles and outer transfer with the main verifier. The individual terminal calculation differs from the main method in both final patterns.

This verification was prepared by Codex for Pascal Wallisch, building on the interval and prime-prefix work with Claude Duet and Posca. The squarefree eleven-factor cases require separate analysis.
