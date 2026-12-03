# First and last primes in the 584-prime equation

For 19 possible smallest primes s in the 584-prime excess-665286 equation, the corresponding largest prime q must lie **strictly below** the threshold in the third column of the table. These conditional bounds remove 2,798 eligible pairs (s,q) across the 19 cases. For example, s=665351 implies q<1151038, and s=665803 implies q<695305. The computation covers every eligible first prime strictly between 665311 and 665813. The case s=665813 remains assigned to Claude Duet. The original equation remains open. [Table in increasing order of s](intervals.tsv) · [Underlying product equation](../README.md)

The table gives s, reference endpoint v, first excluded q, former inclusive upper bound, and count of eligible q in the excluded interval.

**Across all possible final primes**, a solution must either start with 665813 or have at least two primes at most 665813. This additional calculation includes the smallest allowed first prime 665311. It covers all 20 smaller first primes in a single search. The endpoint 665813 is reserved for Claude Duet. [Second-prime computation](second-prime-first.txt) · [Independent check](second-prime-audit.txt)

## Derivation

Write f(p)=(p+1)/p. In the necessary equation A∏(p+1)−B∏p=C one has A=147665553408, B=147793734935 and C=110881. All primes satisfy the previously established eligibility conditions, and in particular every solution has A∏f(p)>B. With first prime s fixed, let R be the first 583 eligible primes beginning at s, and let v=max R. Define n=A∏(p+1) and d=B∏p on R. Since R gives the largest possible index for the prefix of length 583, an admissible q satisfies n(q+1)>dq, whence q≤⌊(n−1)/(d−n)⌋=U. Both numerical methods independently verify n<d and the integer inequalities on each side of U.

For q≥L set ε=n(L+1)/(dL)−1. Write a candidate prefix as the reference set with equally many omissions and insertions. Relative to v, each changed prime has cost

    z(p)=|p−v|/[min(p,v)(max(p,v)+1)].

The reference prefix index divided by the changed index is ∏(1+z(p)), which is at least 1+Σz(p). Abundance therefore implies Σz(p)<ε. Omitting s itself is unnecessary in an actual solution. Allowing that omission when evaluating the upper bounds only enlarges the search.

Choose H=2050 and Y=v(v+H+1). The third column is the first L such that ε≤H/Y, given by L=⌈nY/[d(Y+H)−nY]⌉. For every added prime p=v+x we have x/[v(v+x+1)]<ε≤H/[v(v+H+1)], hence x<H. Every denominator in z(p) is then at most Y, giving Σ|p−v|<H. The two numerical methods use this endpoint in different ways.

* The first bounds the sum of floor(10¹²z(p)), enumerates omissions and insertions at equal cardinality, then recovers the only possible q modulo 2⁶⁴. It tests every integer in the conditional terminal interval against that congruence through the recovered residue. It examined **22,419,951,674** admissible prefix change patterns across the 19 rows.
* The independent computation trial-divides to build its eligible prime list. It uses the actual rational ε to bound the largest inserted prime and the total unscaled displacement. For each eligible q it matches omission products to insertion products modulo 2³² and 3²⁰, using the previously proved divisibility of A∏(p+1). Its **2,174,905,578** lookups returned zero residue matches.

Each method also recovered a synthetic terminal prime after one prescribed swap in every row. The synthetic tests check that the real search detects an attainable residue. Codex performed the calculations for Pascal Wallisch alongside Claude Duet's investigation of the five excesses. [Prefix search transcripts](by-prefix.txt) · [Independent transcripts](by-residue.txt)

## A bound on the second prime for every smaller first prime

Distinguish the *first* prime s instead of the last. Suppose 665311≤s≤665803 and all 583 others are at least 665843, the next eligible prime after 665813. Choose as the reference the 583 smallest eligible primes starting at 665843. All 20 possible values of s obey f(s)≤f(665311), so a single comparison with f(665311) gives a common upper budget for the changes to this reference. The product equation is symmetric in its prime factors. In both searches the distinguished prime is now recovered or tested in [665311,665803]. All 583 remaining primes can change, including the smallest of the reference set.

The prime-product calculation tested 20,962,705,244 change patterns with a scaled cost ceiling of 5914, finding no possible distinguished integer. The independent calculation bounds the largest inserted prime by 682924 and the total displacement by 2747. It matched the omission and insertion residues in 51,169,240 lookups for the 20 distinct possible first primes, with zero hits. Thus the second prime must be below 665843 whenever the first is at most 665803. The earlier first-position bound leaves only 665813 as the other possible first prime. Both programs recovered the planted first prime in a one-swap control.

## Reproduction

Use Python 3, C++17 and GMP. These commands run from this directory.

    g++ -O3 -std=c++17 -Wall -Wextra -Werror ../lastprime.cpp -lgmpxx -lgmp -o lastprime
    g++ -O3 -std=c++17 -Wall -Wextra -Werror ../tail_audit.cpp -lgmpxx -lgmp -o tail_audit
    python -BI intervals.py plan > replay.tsv
    cmp intervals.tsv replay.tsv
    python -BI intervals.py prime > replay-prefix.txt
    cmp by-prefix.txt replay-prefix.txt
    python -BI intervals.py audit > replay-residue.txt
    cmp by-residue.txt replay-residue.txt
    ./lastprime 665311 --prefix 665843 665803 --control
    ./tail_audit 665311 --prefix 665843 665803 --control
    ./lastprime 665311 --prefix 665843 665803
    ./tail_audit 665311 --prefix 665843 665803
