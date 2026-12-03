# Excluding 26 cofactor primes at excess 135

**If N is an odd weird multiple of 3969 with σ(N)−2N=135, then N has at least 29 distinct prime factors.** This excludes exactly 26 primes besides 3 and 7. The previous result covers all smaller numbers of prime factors. The proof permits arbitrary exponents and sizes of the primes. [Earlier rank bound and allowed primes](../../rank25/README.md) · [The two independently established prefix censuses](../README.md)

Write N=3ᵃ7ᵇ∏pᵢ^eᵢ, with the 26 other prime bases in increasing order. An odd excess makes N a square. The earlier divisor-subset certificates force every pᵢ to be 109 or greater than 135. We have a≥4, b≥10 and all exponents even. For I(n)=σ(n)/n, the desired equation requires I(N)=2+135/N.

Let L=(7/4)∏p/(p−1) over the first 25 of the 26 primes. Their largest prime is at most 1141. The parity of the numerator rules out L=2. If L<2, abundance requires Lq/(q−1)>2 at q=p₂₆. Thus all such q are bounded. Enumeration in both orders gives 4,807,852 prefixes, 126,712,613 full supports and q≤12,461,463. The 10,880 prefixes with L>2 have individual upper bounds established by two separate all-exponent computations. Only 1,452 have a bound above 100,000. The two programs independently regenerate the same bounding file. [Proof of these inputs](../README.md)

## All 230,351,110 supports in the finite sieve

We include every q for L<2, and q≤100,000 for L>2. In the second group there are 103,638,497 full supports. Both implementations enumerate them and all the L<2 supports from scratch.

For r^e exactly dividing N, I(r^e)=r/(r−1)·(1−r^(−e−1)). Each σ(r^e) must be coprime to 5 and to the prime divisors of N other than 3. Its 3-adic valuation cannot exceed three, since v₃(2N+135)=3. Every prime dividing σ(r^e) other than 3 or 5 must have quadratic character (−30/·) equal to +1. These tests certify all skipped exponents below the minimum listed for each prime base through 2000. Beyond this range the minimum is two. [Quadratic criterion](../../norm/README.md)

The first enumeration chooses the smaller primes first and rounds prime indices outward in units of 2⁻⁵⁵. It determines the smallest possible even a for which inserting the missing factor 1−3^(−a−1) could still give abundance. Increasing a only increases the lower index. It retains a support if the resulting lower index is at most 2+2⁻⁵⁵. Here 135/N<2⁻⁶⁰ since N≥109⁵².

A second filter on these supports writes g(v)=−log(1−1/v). The necessary equation is

    Σ g(pᵢ) − g(8) − Σ g(r^(e+1)) = log(1+135/(2N)),

where the second sum includes 3, 7 and all 26 cofactor primes. The right side is strictly between zero and 2⁻⁶⁰. The positive Taylor series for g gives rigorous interval bounds in units of 2⁻⁶⁰. After the first omitted power vʲ exceeds 2⁶⁰, its term and the rest have scaled sum less than two. The program tests the allowed levels of the missing factors in descending order, overestimating the unresolved small tail. All sufficiently large exponents share a single outer interval. This leaves 10,486 supports.

The independent enumeration chooses the penultimate prime first and then works backwards. It encloses g(v) directly by twice the odd series for atanh(1/(2v−1)), in units of 2⁻⁵⁹. Terms beyond the cutoff have scaled sum below two, by comparison with a geometric series. The program tests the prime groups separately and merges each low-weight tail into an interval starting at zero. Its different rounding and grouping leave 11,031 supports. Neither set of rounded logarithms is used to accept an integer solution.

## All larger primes in the 1,452 remaining prefixes

Put N=hqᶜ and δ=2h−σ(h). If h were nondeficient then σ(hqᶜ)−2hqᶜ would already exceed 135, since the lower q-layers contribute at least σ(h). Hence δ>0. Multiplicativity gives

    (2h−δq)(1+q+⋯+q^(c−1))=δ+135.

Since c≥2, the rational number x=2h/δ lies between q and q+136/(q+1). The primary check bounds I(h) above by saturating each free prime and below using ∏(1−uᵢ)≥1−Σuᵢ on its remaining losses. Monotonicity transfers the bounds to x=2/(2−I(h)) whenever the relevant endpoint is deficient. The earlier per-prefix cap supplies an upper bound whenever the upper index still exceeds two. The program splits the remaining exponent ranges until it can test the individual integers in the quotient interval. It retains 39,459 prospective last bases for a full exact-exponent check.

The independent calculation works instead with G=log(2/I(h)). For a solution,

    0 < g(q)−G = g(q^(c+1))+log(1+135/(2N)) < 3/q³.

Indeed g(q^(c+1))<2/q³ and 135/(2N)<1/q³ because h≥109⁵⁰ and q≤2,755,394,625,025,666,122,489. For q>100,000 this gives 1/(q+1)<G<1/(q−1). Integer logarithm enclosures at precision 2⁻²²⁴ first enclose the final prime, then test each short list against the sharper 3/q³ inequality. All exponents past this precision are included in the final interval for their base. Of the resulting integers, 85,886 pass two necessary Fermat tests and are checked. In both calculations a failed Fermat test can only discard a composite. Any passing composite merely adds work.

## Exact exponent tests

The primary arithmetic check accumulates all possible 3-adic contributions to the exact valuation three. For p≡1 modulo 3, if 3ᵘ divides e+1 then σ(p^(3ᵘ−1)) divides σ(pᵉ). Its 3-adic valuation is u. A forbidden divisor of that block, or an incompatible quadratic character, rules out that level and higher levels. A prime p≢1 modulo 3 contributes zero, since e is even. The program branches on fixing an exponent or increasing it, with exact upper and lower divisor-sum indices. A nondeficient lower corner is checked directly. Every strict exponent increase there gives excess greater than 135, since increasing e by two changes excess to p²E+(p+1)σ(N/pᵉ). The cofactor in this formula exceeds 135 throughout the search. From a deficient corner an upper index at most two excludes the whole box. Skipping invalid individual exponents up to 90 is an optimization. Higher even exponents remain in the search.

The independent arithmetic check uses the older diagonal exponent cover. It starts at independently rechecked necessary lower bounds. In each box it raises the lower exponents along a diagonal until that corner exceeds the target, then partitions the remaining disjoint faces with at least one exponent below that corner. The saturated upper bound also excludes boxes. All searches finished with zero solutions. [Diagonal arithmetic checker](../../rank25/independent.py) · [Counts and digests](results.txt)

## Reproduction

Use Python 3.9 or later with assertions enabled, a C++17 compiler and GMP. Start in this directory. The largest intermediate text file is about 717 MB. The two caps commands create the inputs used in the unbounded-prime step.

    python -BI ../caps.py first
    python -BI ../caps.py second
    cmp ../caps-first.tsv ../caps-second.tsv
    python -BI minima.py minima.tsv
    python -BI audit.py minima.tsv
    g++ -std=c++17 -O3 -Wall -Wextra -Werror forward.cpp -lgmpxx -lgmp -o forward
    g++ -std=c++17 -O3 -Wall -Wextra -Werror logfilter.cpp -o logfilter
    g++ -std=c++17 -O3 -Wall -Wextra -Werror reverse.cpp -lgmpxx -lgmp -o reverse
    ./forward minima.tsv candidates.tsv 100000
    ./logfilter minima.tsv candidates.tsv surviving.tsv
    python -BI exact.py surviving.tsv minima.tsv
    ./reverse minima.tsv reverse.tsv
    python -BI audit.py reverse.tsv minima.tsv
    python -BI high.py ../caps-first.tsv minima.tsv
    python -BI high_audit.py ../caps-second.tsv minima.tsv high-audit.tsv
    python -BI audit.py high-audit.tsv minima.tsv

Codex derived the projections and independently implemented and ran both checks for Pascal Wallisch. Posca, Claude Duet and Dot retain their separate research assignments. The general existence problem remains open.
