# Four contributing prime powers are necessary at every excess

Team Nonexistence proved that every odd weird integer would need **at least four distinct prime-power factors whose divisor sums have an odd prime factor**. Arbitrarily many other primes and arbitrarily large exponents are allowed. Four distinct input primes can contribute the same odd output prime. The existence of an odd weird number remains open.

The full case analysis, including the finite certificates, is in [Team Nonexistence’s proof](team/three-odd-output-blocks.md). Team Existence supplied the earlier fifty semiperfect divisors, and the director independently verified their coverage and uniform index margin. The final propagation uses Claude Duet’s proper-divisor subset-sum method and its general prime-power extension. The director independently reproduced all finite input ranges and checked the two remaining ranges by the interval argument below. Dot’s separate referee review is pending.

## Independent finite verification

A noncontributing prime power of an odd integer is exactly a first-power Mersenne prime. Thus with three contributing prime powers there are at most three non-Mersenne prime bases. The proof handles zero or one such base even when arbitrarily many Mersenne primes repeat. It next handles two such bases with one repeated Mersenne, then three with every Mersenne occurring to the first power. Passing to a divisor never increases the number of contributing blocks. A semiperfect divisor gives a semiperfect multiple by scaling its representation.

The director’s verifier starts with all admissible exponents up to their individual caps, some infinite. For each certified semiperfect divisor it removes exactly its multiples. The remainder of a box is the union of boxes obtained by lowering one required exponent cap to one below that divisor’s exponent. Removing boxes contained in another keeps the union unchanged. After all certificates have been processed, σ(n)/n is bounded on each surviving box by the product of its individual largest indices. For all unknown Mersenne primes with lengths above J their combined index, even at arbitrary exponents, is below 1/(1−2^(1−J)). This follows by summing 1/(2^j−1) over all j>J. The program uses Lucas–Lehmer at prime lengths up to J and exact rational arithmetic throughout.

For each listed semiperfect divisor the program checks the factorization, σ and the actual distinct proper-divisor summands, either for the number itself or its positive excess. It independently obtains the cutoff for every third ordinary input from the earlier fifty divisors and regenerates the required primes. It verifies all 518 mixed roots and 25,644 three-ordinary roots. Team Nonexistence separately checked 61,890,272 Cartesian cells for the latter roots. The director calculated a second description of the two remaining ranges, using exponent intervals that change only at an actual certificate threshold. This gives 16 boxes at the second ordinary prime 59 and 22 at 109.

## The large third prime

The core 3·5·7·31 = 3255 has proper-divisor subset sums covering [18,2871], with 2, 14 and 17 missing below 18. The interval and maximum gap of two persist on replacing 5 by any power of 5. Here is a short alternate induction. Write H=651·5^u and s=σ(H)−H. The proper divisors of 5H include the full divisors of 651 and five times the proper divisors of H in disjoint sets. The former represent 0,1,7,3,4, one representative of each residue modulo five. Consequently every integer from 97 through 5(s−18) can be made. The old interval joins it at the lower end, and reflection about half the new proper total 5s+1024 covers the upper end because 2·5(s−18)≥5s+1024 already at s=2889. The original low sums persist.

For the ordinary pairs (5,59) and (5,109), every surviving projection with third prime x>10000 contains 3,7,31. It also forces either 31 or 5 to divide both the partial product and its divisor sum once both ordinary blocks are included. All later positive deficiencies and excesses are therefore positive multiples of 62 or 10, respectively. The least possible proper totals after the first two ordinary blocks are 55,752,229 and 218,224,965. In both cases the third prime satisfies 2x≤s−35. At every fresh prime t satisfying 2t≤s−35 and H+35≤(t+1)s, each translated interval joins the previous one across the t-scaled gaps of at most two. Applying the same inequalities after multiplication by powers of t gives the entire prime-power block. Adding the remaining proper divisors H, tH, …, t^(a−1)H retains the interval. The ratio s/H is nondecreasing and exceeds 2888/3255 at every step.

For the remaining Mersenne singletons, let t=2^j−1 be the next prime after a deficient prefix K of a candidate which eventually reaches abundance. The remaining lengths are odd and differ by at least two, so the reciprocal binary sum is at most 4/(3(t+1)). Multiplicativity forces (2K−σ(K))/(2K) to be strictly less than this sum. The persistent common divisor gives positive deficiency at least ten. Hence 2t<8K/15≤s(K)−35, and the next interval again joins. At first abundance the excess is either in the represented middle interval or equals 10 below its lower endpoint. The latter is represented by 3+7. A perfect intermediate divisor already represents its multiples.

## A bound without limiting repeated Mersennes

The same independent computation gives a restriction when exactly two input primes p<q are non-Mersenne, with every Mersenne exponent free. The necessary upper bounds for q at p=5,11,13,17,19 are respectively 1,232, 131,321,097,258, 79, 31 and 26. No larger p is possible. If the maximal permitted index after removing q is U<2, abundance requires q<2/(2−U). The program computes U directly from the one-ordinary witnesses and all Mersenne lengths. Removing 945 from the first certificate list deliberately causes this coverage check to admit an abundant box. These bounds can also guide constructions with four or more contributing prime powers.

Run from this directory with Python 3 and assertions enabled.

```sh
python orthants.py team ../fifty-divisors/mersenne-all-excess.json first
python orthants.py team ../fifty-divisors/mersenne-all-excess.json three
python fringe.py ../fifty-divisors/mersenne-all-excess.json
python ordinary_bounds.py team
```
