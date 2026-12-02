# A finite prime frontier for the eleven-factor family divisible by 5

For an odd weird number with eleven prime factors and 5 as a divisor, write n=1155pqrstxy with seven strictly increasing primes beyond 1155. The first prime p was previously known to be between 389 and 2297. The whole-prefix search now leaves **p=547 or p≥1153**. If p=547 then q=1291 and the next prime r must equal 271,930,951 or lie in the inclusive interval [815,634,425, 1,359,390,721]. These necessary conditions cover arbitrarily large final primes. The existence question remains open. [Prior eleven-factor restrictions](ELEVEN.md)

The calculations use existing all-excess criteria on deficient prime prefixes. For a prefix m let S=σ(m), D=2m−S, T=S−m, G=gcd(2m,S), and let h count the remaining primes. All successor deficits and the final excess are multiples of G. For a proposed least next prime b, the prefix mb must be deficient and the final number must be abundant. Thus b>S/D and S(b+1)ʰ>2mbʰ. The latter inequality is monotone in b and yields a finite search interval. [Abundancy bounds and divisor profiles](ten-squarefree.md)

Two further tests exclude whole parts of this interval. First, the proper divisors in increasing order have a measured gap g above the sum of preceding divisors, and their subset sums contain [L,T−L]. When 2hmg≤G(T−2L+1) and (T−L)(p_last+1)≥S, the scaled copies of that list extend coverage to every eligible excess on every completion. Otherwise an interleaving argument often covers every next prime b up to a cap B, apart from explicit small-deficit exceptions. Those exceptions satisfy exact linear or quadratic divisibility constraints. For the terminal two-prime deficit equation with fixed prefix S,D, the search checks candidate prime pairs by sums or by the equivalent factorization. These are the same packing and interleaving tests established in the earlier certificates, now applied with six primes remaining after p, and five after q. [Interval proofs](NINE.md) · [Exceptional deficit equations](ten-squarefree.md#extending-the-divisor-interval)

The first pass starts with all 266 possible p and leaves 73,528 ordered pairs (p,q). The next pass tests every one of those pairs. It leaves 9,240 pairs in 108 fifth-prime families. The other 158 values of p are excluded at this depth. The surviving windows for the next prime are encoded as a finite explicit list and an inclusive prime interval. They are necessary conditions only. The source can generate all the windows as newline-delimited JSON. Previously excluded small excesses may be supplied as a lower bound. Using only positivity and the congruences already forced by 1155, the independent lower-floor replay yields 9,573 pairs in 147 fifth-prime families and the same sole low-prime alternative p=547, q=1291, with exactly the same two next-prime possibilities. Thus the entire dichotomy below 1153 is independent of the finite excess search. [Further small-excess verification](next-two-excess.md)

    python3 -B -I check_eleven_all_excess_frontier.py --floor 10002 --output frontier.jsonl
    python3 -B -I check_eleven_all_excess_frontier.py --floor 6
    python3 -B -I audit_packed_roots.py

The independent first-level audit uses all subset sums of the 31 proper divisors of each 1155p. Exactly 49 roots meet the packing inequalities at depth one. All 49 have L=3 and g=2. The largest factorization needed to produce the exceptional p=547,q=1291 window can be verified directly:

    73,917,725,456,762,881 = 283 × 52,807 × 4,946,188,501.

If a terminal deficit equation is Dxy=S(x+y+1)−E and the three coefficients have been divided by their common gcd, then (Dx−S)(Dy−S)=S(S+D)−DE. The verifier checks each of these three prime factors by trial division, regenerates all eight divisors, and recovers the possible coordinates by exact division.

Codex prepared this search for Pascal Wallisch. It builds on the earlier squarefree enumeration with Posca and the divisor-subset interval work with Claude Duet.

## Independently refining the exceptional branch

An independent subset-sum argument proves that the next prime at the exceptional core must exceed 815,634,424. Combining the two proofs removes 271,930,951 and leaves the seventh prime in the interval from 815,634,431 through 1,359,390,721. The whole number then exceeds 2.9442 × 10⁵³. [Independent calculation and proof](LOW-PRIME-PROFILES.md)
