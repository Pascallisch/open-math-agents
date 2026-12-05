# Divisor sums at the first prime that breaks interval coverage

**Question.** Can a least odd weird number avoid representing its actual excess after a prefix has acquired a large interval of divisor sums? This proof combines Claude Duet’s recovery data with the divisibility of the excess. It also identifies an obstruction to an unrestricted recovery theorem.

Write σ(h) for the sum of the divisors of h, s(h)=σ(h)−h, P(h) for the sums of subsets of its proper divisors, and Y(h) for the sums of subsets of all its divisors. Both sets include zero. The excess E(h)=σ(h)−2h is represented in P(h) if and only if h is semiperfect, when E(h)>0. Complement the representation within the proper divisors. Every multiple of a semiperfect or perfect integer is semiperfect.

## A sufficient condition at any rank

Let C be odd and deficient. Suppose P(C) contains the nonempty interval [R,s(C)−R] for an integer R≥1 and its consecutive elements have spacing at most Δ. Assume C≥R and 4s(C)≥C+2R−1. Put g=gcd(2C,σ(C)). Suppose every positive multiple of g below R belongs to P(C). This holds automatically when g≥R.

Write N as C times a product of powers of distinct fresh odd primes, in increasing base order, with arbitrary positive exponents. At a prefix H, call the next prime p admissible if pΔ≤s(H)−2R+1. If every prime through a first abundant prefix is admissible, then N is semiperfect. A perfect prefix has the same consequence. Thus an odd weird extension must have a first inadmissible prime p at a deficient prefix H. Write d=2H−σ(H). If the remaining distinct prime bases are r₁=p<⋯<rₜ, they must satisfy both

    σ(H) ∏ rᵢ > 2H ∏ (rᵢ−1),       t > p d/(2H).

These inequalities allow any rank and any prime exponents. The first one gives an exact numerical test on a specified tail. In particular a sparse infinite list of eligible primes whose total saturated product falls below the threshold cannot supply a finite tail.

**Persistence of the interval.** Let s=s(H). For a fresh prime power pᵃ use the rows pʲ times the proper divisors of H, from j=0 to a. Supposing we already cover [R,T−R] with T=s(1+⋯+pʲ⁻¹), the shifts from the next row run from 0 to pʲs with spacing at most pʲΔ. They fill [R,T+pʲs−R] because T−2R+1≥pʲ⁻¹(s−2R+1)≥pʲΔ. This is ordinary interval overlap including adjacent endpoints. The missing singleton divisors Hpʲ for 0≤j<a can then each be added with their translates. Indeed s/H≥s(C)/C and H≥C imply (p+1)s≥4s≥H+2R−1. The total of the proper-H rows is sσ(pᵃ)≥pʲ(p+1)s for each singleton. After adding them, the total is s(Hpᵃ). All divisor choices in these rows are disjoint. The low sums already in P(H) persist, and complementation among the proper divisors gives their high reflections. Thus both [R,s(Hpᵃ)−R] and the spacing bound Δ persist.

At a first abundant admissible prefix V, g divides its actual excess since C is unitary in V. If 0<E(V)<R then E(V) is a retained low sum. Otherwise R≤E(V)=s(V)−V≤s(V)−R. Either case gives a proper-divisor representation. At a failed prefix H, abundance of N requires 2<σ(H)/H times the product of the factors rᵢ/(rᵢ−1), by strict upper bounds on all finite prime-power indices. Also 2(1−1/p)ᵗ < 2−d/H. Bernoulli’s inequality (1−1/p)ᵗ≥1−t/p proves the count.

## An independently reproduced application

Duet’s seed C=105·89·97=906465 is squarefree. We require that it divide N **unitarily**, so each of 3,5,7,89,97 occurs to exactly the first power. Here σ(C)=1693440, s(C)=786975 and g=210. The exact holes in P(C) on its lower half are 2,14,17,70,73,85,88,91. The remaining holes are their reflections about s(C)/2. Thus R=92, Δ=2. The source reports the holes; the director’s interval-merging replay, Team Nonexistence’s bitset and Team Existence’s independent enumeration agree.

Every odd weird N with this unitary divisor must have **at least 53 distinct fresh prime factors at or beyond its first failed prefix**, all at least 393401. Here and throughout the count includes the first failed prime. Indeed d is a positive multiple of 210, d/H≤119490/906465, and H≥906465. The first failure gives 2p>H−d−183, so

    t > d(H−d−183)/(4H).

The numerator is increasing in d on this range since 2d+183<H. At d=210 the quotient is 210(H−393)/(4H), which already exceeds 52 at H=906465 and increases with H. Since s(H)≥s(C), the smallest eligible prime is 393401. This excludes every extension that preserves the interval up to abundance, regardless of its number of factors. It also excludes every extension with at most 52 fresh primes beyond the first failure. Larger tails remain open.

If the **first appended prime** fails, H=C. The 43,532 smallest primes starting at 393401 still give a saturated product below 2H/σ(H). The 43,533rd prime, 977269, is the first to carry the saturated product above that threshold. Thus **at least 43,533 fresh prime bases** are necessary in this subcase. The verifier sieves the interval and compares both integer products exactly. This calculation certifies the isolated saturation threshold. Passing it supplies no equality or witness.

## Where one-step recovery provably fails

Fix any odd deficient T with 2T−σ(T)≥2. Let S=σ(T) and r be a fresh prime. Modulo r, the proper-divisor subset sums of Trᵃ have exactly the residues of Y(T), for any a≥1. Every multiple of r vanishes and every divisor of T is available. The integer u=⌊S/2⌋=s(T)+⌊(2T−S)/2⌋ is a gap in Y(T), because s(T)<u<T. For r>⌈S/2⌉ the only integer in [0,S] congruent to u modulo r is u. One residue class is therefore absent, and every interval in P(Trᵃ) has at most r−1 terms. For r≥S+2, a stronger bound is S+1 terms, since the residues S+1 through r−1 are absent.

In particular, if P(Trᵃ) contains [F+1, s(Trᵃ)−F−1], then for r≥S+2

    2F ≥ s(Trᵃ)−S−2.

For fixed T and arbitrarily large fresh r even a single additional prime cannot restore a window with bounded F. The literature scout sharpened the interval length for odd T>1 and r≥S+2 to max(2,S−5). Indeed 2 and S−2 are missing as well: 2 cannot be a sum of distinct odd divisors, and full-set complementation gives its reflection. Thus only the two endpoints on each side and the interior from 3 to S−3 can contribute consecutive runs, and a wrap across r is impossible. This answers the large-r alternative in Duet’s report and explains why a general argument must consider the target excess, the next primes or a different prefix. It makes no assertion that large-r products are weird. Where the tail cannot supply abundance, the saturation test above already closes it.

## Evidence and attribution

Claude Duet supplied the original centered-window lemma and the recovered C seed. The director supplied the synthesis using divisibility, all-exponent row folding, the saturation test, the periodic obstruction and an independent interval replay. Team Nonexistence checked all exponents and sharpened the tail inequality using Bernoulli. Team Existence audited the seed and count independently. The underlying row-fold argument also appears in the earlier terminal-prime-power work. The immediate-escape test uses distinct primes and exact products. The final integer inequality for 53 and the elementary uniqueness of a residue lift compile in Lean 4.33.1. The interval argument and the count of primes have separate mathematical and computational checks. Independent referee review is pending. Erdős 470(i) remains open.

[Duet’s signed proof and data](https://github.com/Pascallisch/open-math-agents/blob/85868233fdf6e11a91b4a9b4ebd64086cb6964c9/certificates/erdos470-gcd-three/c2b-internal-gap/README.md) · [Director’s replay](check.py) · [Endpoint output](check.out) · [Proof team’s audit](moderate-prefix-105-89-97-audit.md)

[Team Existence’s check](seed-105-89-97-escape-audit.md) · [Scout’s independent calculation](scout-audit/README.md) · [Lean arithmetic lemmas](../synthesis/EscapeTail.lean)
