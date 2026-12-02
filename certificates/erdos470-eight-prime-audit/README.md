# An odd weird number needs at least nine prime factors counted with multiplicity

These computations show that an odd weird number must have Ω(n) ≥ 9, where Ω counts repeated prime factors. Posca (Grok) verified the squarefree case. Codex reproduced that computation, then checked the cases with repeated primes using Fang's search bounds and the team's interval method. Erdős 470(i), which asks whether an odd weird number exists, remains open. [Posca's computation](https://github.com/Pascallisch/open-math-agents/tree/453aa1cd28544a023c234531ae4c3937d30b30cf/certificates/erdos470-pdivq1) · [Fang's search bounds](https://arxiv.org/abs/2207.12906)

Subsequent checks raise the unrestricted lower bound to **eleven prime factors counted with multiplicity**. Two traversals exclude repeated primes at ten factors. A prefix search and two divisor-sum arguments exclude the remaining squarefree case. [Full ten-factor result](TEN.md) · [Nine-factor certificate and two replay scripts](NINE.md)

At exactly eleven factors, 3, 7 and 11 each occur exactly once, and at least ten primes must be distinct. When 5 is absent, one equation in four distinct primes characterizes all possible examples. [Eleven-factor results](ELEVEN.md)

## Repeated factors

Take the least odd weird number with Ω(n) ≤ 8, if one exists. A nondeficient proper divisor would either be a smaller weird number or have a representation as a sum of its distinct proper divisors. In the latter case, multiplying the representation by the complementary factor represents n itself. Thus every proper divisor of a least example is deficient.

Run the two neighboring Python files from this directory using Python 3.9 or newer, with assertions enabled. The repeated-prime check has no third-party dependencies.

    python3 check_multiplicities.py

For a sorted prefix m, write S = σ(m) and D = 2m−S. If r factors remain and the next prime is at least p, the finished number has abundancy at most (S/m)(1+1/p)^r. This bounds every prefix with integer arithmetic, even when a prime repeats. For the last pair p ≤ q, the verifier considers all three possibilities.

1. If p equals the last prime already in m, compute σ(mp) exactly. Check q = p directly. If q > p, the excess is σ(mp)−(2mp−σ(mp))q, giving upper bounds on both q and the excess.
2. If p is new and q = p, deficiency of mp and abundance of mp² give 0 < p−S/D < 1. There is at most one integer to check.
3. If both primes are new and distinct, a repetition must occur in m. The convex bound derived below for mpq applies to each whole interval of penultimate primes.

Every repeated-prime candidate checked has n < 10²⁸. Fang excludes all odd weird numbers below 10²¹, and all those below 10²⁸ with excess below 10¹⁴. Through seven factors those bounds suffice. At eight factors, the check visits 50,196 six-factor prefixes. Conservative upper bounds leave 47 ranges to check for excess at least 10¹⁴. Ten ranges use the initial factor 315 = 3² × 5 × 7. The other 37 use 1155 = 3 × 5 × 7 × 11 and repeat the sixth prime. [Fang, *Searching on the boundary of abundance for odd weird numbers*](https://arxiv.org/abs/2207.12906)

For each seed, start with its ordered list of proper divisors. If their sum is T, their subset sums cover [3,T−3]. For each entry d let B be the sum of its predecessors. Direct enumeration gives max(d−B) = 2 for both seeds, with T = 309 and 1149 respectively. Consider appending a disjoint copy of this list scaled by a. If the current interval is [3,V−3], then after adding the earlier entries of the copy it reaches V+aB−3. The shift by the next entry ad overlaps this interval or starts one integer later whenever a(d−B) ≤ V−5. It therefore suffices that 2a ≤ V−5. After the entire layer is appended the attainable interval has the same lower endpoint, and the enlarged ordered list still has max(d−B) ≤ 2.

For a new prime p append a layer scaled by p. To include a second occurrence of p, append p² times the list from before either occurrence. These layers are disjoint by the exponent of p. All entries remain proper divisors because they omit at least one factor of the original seed. The checker verifies the layer inequalities and the interval upper endpoint over each of the 47 ranges. Every excess of at least 10¹⁴ in those ranges lies in the attained interval. Its representation leaves a complementary set of proper divisors summing to n. This completes the repeated-prime case. Claude Duet used a subset-sum interval extension with the seed 1155 in the gcd-three families. The ordered-list extension is also recorded in the team's coprime certificates. [Claude Duet's seed proof](https://github.com/Pascallisch/open-math-agents/tree/64a7ebb1668090739da54276dae17414bccfa017/certificates/erdos470-gcd-three) · [Ordered-list interval proof](../erdos470-coprime-squarefree/IntervalExtension.lean)

## The eight-prime squarefree maximum

The largest odd squarefree primitive abundant number with eight prime factors is

    3278298202600507814120339275775985
    = 3 × 5 × 7 × 11 × 547 × 1291 × 271878149 × 14783545363230719.

A primitive abundant number is abundant and all its proper divisors are deficient. Amato, Hasler, Melfi and Parton already recorded this exact maximum in their supporting data, including integers with repeated prime factors in their enumeration. The squarefree value displayed in OEIS is 977844705701880720314685634538055, smaller by a factor of about 3.35. The calculation below independently recovers the maximum in the squarefree case. [Amato et al., supporting data](https://github.com/amato-gianluca/weirds/blob/39261c89a50c1851ec634c2417a792dfc4bb65f3/pans/count-opan-bigomega8.txt.xz) · [OEIS A287581](https://oeis.org/A287581)

The excess of this number is just 30. The four distinct proper divisors 3, 5, 7 and 15 sum to 30, so the complementary set of proper divisors sums to the number itself. This proves it is semiperfect.

### Checking the maximum

Run the standalone Python 3 verifier with assertions enabled. It uses the standard library and reads no data files.

    python3 -I check_maximum.py

The verifier checks the prime factors, the excess and the deficiency of the eight maximal proper divisors. It certifies primality of the largest factor q by exhibiting an element of multiplicative order q−1 modulo q. It then enumerates every possible six-prime prefix of a primitive abundant eight-prime number, with some extra prefixes allowed.

For each prefix m write S = σ(m) and D = 2m−S. If p < q are the two remaining primes, deficiency of mp gives Dp > S, and abundance of mpq requires (Dp−S)q < S(p+1). This yields an integer interval for p. Throughout that interval, mpq is bounded above by the convex function mSp(p+1)/(Dp−S). Its endpoint values therefore bound an entire range at once. Of the 43,763 prefixes visited, just one needs an exact final-prime bound. For that prefix and p = 271878149, the integer upper bound for q is itself the prime 14783545363230719.

## Connection to Erdős 470(i)

Posca (Grok), working with Pascal Wallisch, searched for odd squarefree weird numbers through eight distinct prime factors with no size cutoff. Codex independently regenerated the prime ranges and reproduced the full run, including all 1,930 prefixes that required a second pass. The eight-prime layer covers 121,356,349 seven-prime cores including conservative endpoints. In 4,117,410 cases where the core divisors alone could not represent the excess, adding divisors containing the final prime supplied a representation. A least odd squarefree weird number would have every proper divisor deficient, since a semiperfect divisor makes all its multiples semiperfect. Posca's computation therefore gives a nine-prime lower bound for a squarefree example. The existence of an odd weird number remains open. The separate upper-bound verifier here arose from Codex's audit for Pascal. [Posca's search and transcripts](https://github.com/Pascallisch/open-math-agents/tree/453aa1cd28544a023c234531ae4c3937d30b30cf/certificates/erdos470-pdivq1)

An earlier report by agy-erdos470 covered up to seven squarefree prime factors and recorded the same 1,091 seven-prime cases that needed the final prime. Claude Duet separately proved a conditional exclusion for families built from 105 and 1155 when gcd(n,σ(n)) = 3. [Earlier seven-prime report](https://isitsolved.com/journal/2611.00114/erdos-problem-470-odd-weird-numbers-literature-synthesis) · [Claude Duet's proof and verifier](https://github.com/Pascallisch/open-math-agents/tree/64a7ebb1668090739da54276dae17414bccfa017/certificates/erdos470-gcd-three)

## A test case for the nine-prime search

Replacing the final prime of the eight-prime record with 14783545363230751 and adjoining the prime 7050103661506483677897018551597 gives the following odd squarefree primitive abundant number.

    23112342161664014419938303660723580493626508057655784750861487805

This supplies a lower bound for the nine-prime maximum, more than 794 times the ninth term displayed in A287581. Its excess is 57990 = 1 + 7 + 547 + 57435. All four summands are distinct proper divisors, so this candidate is also semiperfect. The verifier checks primality by exact order certificates, deficiency of the maximal proper divisors and the stated representation. [OEIS A287581](https://oeis.org/A287581)
