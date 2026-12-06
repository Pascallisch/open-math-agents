# A large-rank requirement from one small ramified even block

Call an even block an exact prime power \(p^e\) of an odd integer with \(e>0\) even. Its successor length is \(e+1\) and its divisor sum is the repunit \(R_{e+1}(p)\). An odd prime output of a block is *ramified* here if it divides both \(p-1\) and the successor length. A small even base means \(p\le100000\).

**Theorem.** Suppose an odd integer \(N\) is abundant, its divisor sum has exactly two odd prime divisors \(A<B\), both above 313, and some small even block is ramified. Then \(N\) has at least **24,475** even blocks at bases greater than \(100000\), its largest even base is at least \(402847\), and \(N\) has at least **266,618** decimal digits. No assumption of weirdness, total rank, or a bound on remaining exponents is made. If base 3 is not an even block, these numbers improve to \(33,240\), \(517087\), and \(362,771\), respectively. These are restrictions only on the stated ramified family, not lower bounds on arbitrary odd weird numbers.

## The ramified block and its possible small partners

By Bang–Zsigmondy a positive odd successor length is prime or prime square in this output support. A ramified block cannot have the square length because its two primitive layers would need two additional distinct odd primes. Its length is therefore the ramifying prime, which must be the smaller output \(A\) because the other output is primitive at order \(A\). Writing \(x\) for its prime base, we have \(x\equiv1\bmod A\) and \(2A+1\le x\le100000\), hence \(317\le A\le49999\). The exact valuation \(v_A(R_A(x))=1\) gives
\[
 U=R_A(x)/A=B^a.
\]

The [first independent computation](ramified-small-gmp.cpp) uses the GMP exact perfect-power predicate on every one of the 4912 \((A,x)\) pairs, and finds no perfect powers. The [second computation](ramified-small-independent.cpp) generates pairs in the reverse order, from factors of \(x-1\), and checks the possible integer roots using modular filters and exact \(s\)-th roots instead of the perfect-power predicate. It suffices to check prime \(s<2A\): \(B\equiv1\bmod2A\), and \(U<x^A<(2A+1)^{2A}\) since \(100000<(2A+1)^2\). The independent replay performs 49 surviving exact root tests with no hits. Thus \(B=U\), without any primality assumption on the program's candidate values. In particular
\[
 B>635^{316}/49999>2^{2828}>10^{800}.
\]
A second small ramified block cannot produce the same \(B\), since for fixed \(A\) the quotient \(R_A(x)/A\) increases strictly with \(x\).

Any second mixed small even block is also impossible. If its base is \(y\le100000\) and its full order at \(A\) is the length \(n\), then \(n\) is an odd divisor of \(A-1\), so \(n\le(A-1)/2\). But
\[
 R_n(y)<(y+1)^{n-1}< x^{2(n-1)}<R_A(x)=AB .
\]
This contradicts divisibility by \(AB\). The only other unramified mixed form has \(A\) on the short layer of a square length \(m^2\). The small positive-base Nagell–Ljunggren theorem makes \(R_m(y)=A\) prime, and \(A\le49999\) gives \(m\le7\). Its long layer is \(R_m(y^m)<R_m(y)^m\le A^7\), too small to contain \(B\). The same cited theorem makes any remaining pure small block a prime repunit, and the small-base Goormaghtigh theorem allows at most one pure block per output. These are the stronger positive-base bounds recorded in the [sole-output proof](../twohundredsecond/duet-repunit-corrected.md), with positive base threshold \(10^6\); the weaker \(10^4\) bound would not suffice here.

There are 12 possible pure small prime repunits in the interval for \(A\), yielding 26 initial ramified pairs. To allow two other small blocks would require one pure at \(A\) and one pure at \(B\). The two replays independently give 121 candidate distinct inverse tests for the latter and no matches. They use the fact that any prime base \(y\) of \(R_m(y)=B\) must satisfy \(B\equiv1\bmod y\), and then the exact inequality \(y^{m-1}<B<y^m\) determines the possible prime length. One replay uses a corrected logarithmic guess and the other an exact binary search. Thus there are at most **two small even blocks**.

The base-5 block is absent among the even blocks in this ramified family. At \(A\) the only eligible pure base-5 output is \(19531\), with no permissible ramified base in the interval; at \(B\) direct exact power-of-5 checks of \(4U+1\) give no partner. The same replay checks \(2U+1\) for powers of 3 and finds no pure base-3 block at \(B\). At \(A\) the only possible pure base-3 output is \(R_7(3)=1093\). In this latter case \(3^6\) is its exact block and \(x\ge4373\), as the earlier value \(2\cdot1093+1=2187\) is composite.

## From the two small blocks to a distinct-prime lower bound

No odd-exponent block on a small Mersenne prime \(3,7,31,127\) can be elevated. Otherwise the [signed-order lemma](../twohundredeighth/two-large-outputs-no-gcd.md) gives the two prime outputs as signed companion repunits at the same odd length, with decremented-output ratio at most 2. This is incompatible with \(A\le49999\) and \(B>10^{800}\). The odd-exponent inputs therefore satisfy the strengthened non-elevated envelope \(M(L,R)\) from the [uniform gap proof](../twohundredninth/large-output-deficiency-gap.md), where \(L,R\) are lower bounds on the two outputs. That envelope includes all four small Mersenne singleton factors and the two reciprocal tail sums. It applies to any such odd part, without a semiperfection hypothesis.

Delete all even blocks with base greater than \(100000\), retaining every odd block and the small even blocks, and denote the retained factor by \(H\). If base 3 is not an even block, use \(M(317,10^{800})\cdot(635/634)(11/10)\) for \(I(H)\): \(x\ge635\), and any other even correction, excluding bases 3 and 5, is at most \(11/10\). At an already counted small Mersenne base use its replacement ratio instead of a second full factor. If base 3 is even, use \(M(1093,10^{800})\cdot(4373/4372)(1093/972)\), where \(1093/972\) replaces the counted singleton by the exact \(3^6\) factor. The two exact bounds are about \(1.7505723\) and \(1.7844377\).

Every removed block with base \(p\) contributes less than \(p/(p-1)\) to \(I(N)\). For a given count the product of these factors is maximized by the first distinct primes above \(100000\). The [fixed-point exact product](ramified-rank.py) and [independent rational-log replay](ramified-rank-independent.py) both certify the first possible threshold, with all errors rounded outward:

| Retained case | At least this many large even bases | At least this large a prime | At least this many decimal digits |
|---|---:|---:|---:|
| Base 3 not even | 33,240 | 517,087 | 362,771 |
| Base 3 even | 24,475 | 402,847 | 266,618 |

For the digit bounds take the squares of the indicated first distinct large primes and multiply by \(635^{316}\) in the ordinary case or \(3^6\cdot4373^{1092}\) in the base-3 case. Both digit comparisons are exact integer comparisons. These lower products are valid because all listed large prime exponents are even and positive and are disjoint from the ramified and base-3 blocks.

## Another consequence at arbitrary rank

For any odd \(N\) with exactly two odd outputs above 313, if there are \(s\ge3\) small even blocks, none of them is ramified by the partner analysis. At most one of them has square successor: two would have distinct prime short repunits at small bases and opposite long outputs, excluded by the [cross-cycle lemma](../twohundredtenth/square-successor-cycle.md). Without a square, at most two small blocks are pure. With a square, no pure small block can use its short output and at most one can use its long output, by the same small-base Goormaghtigh theorem. In either case at least \(s-2\) small blocks have a prime successor with both outputs primitive. This does not limit the number or exponents of these mixed primitive blocks.

The director derived the general-rank reduction and implemented both computational comparisons. Team Nonexistence audited the block taxonomy, the deletion and the two starting envelopes independently. The work uses the earlier small-base repunit results and the previously credited arbitrary-height gap methods. This is not a resolution of Erdős 470(i), and external referee review remains pending.
