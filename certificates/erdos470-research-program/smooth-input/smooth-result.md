# An odd weird number must have a prime factor greater than 47

Every odd abundant integer whose prime factors are at most 47 is semiperfect, with no restriction on size or exponents. The individual divisor-sum witnesses and the finite covering computation are sufficient to prove the claim.

For odd n let E=σ(n)−2n. If E>0, a list of distinct proper divisors summing to E certifies that the complementary proper divisors sum to n. Every multiple of a semiperfect integer is semiperfect by multiplying its representation by the quotient. It therefore suffices to cover every abundant exponent profile by a listed divisor.

The literature scout computed witnesses by splitting the positive divisors into products on two disjoint prime supports. It chose large divisors in decreasing order, then solved the small remaining subset sum exactly. All reported lists are checked directly. The director’s separate proof of coverage takes the table as its only data, checks divisibility, distinctness and the exact divisor sum on each row, and proves coverage by the following finite tree.

Each prime has either a fixed exponent or a lower-bound exponent. At a node, let n be the least integer in the box under divisibility. Its index σ(n)/n is the least index. The supremum uses p/(p−1) for each open coordinate and the exact prime-power index for each fixed coordinate. If the bottom is nondeficient, lower exponents one at a time while maintaining nondeficiency. The terminal divisor is either perfect or has an explicit row in the table. If the supremum is strictly below two, the whole box is deficient. Otherwise split an open coordinate with lower exponent e into three disjoint pieces: e, e+1, and all exponents ≥e+2. The recorded traversal finishes, with every terminal box justified and every row accounted for. It checks arbitrarily high exponents, including exponents exceeding every exponent in the table.

The two programs also agree on the exact gap ε between 2 and the supremum of the deficient indices supported by primes through 47:

    ε = 5318763404263296020466690362798114 / 168597916256218767258441990657591709781494140625.

The extremal box has exponents 14,11,1,8,3,5,∞,∞,2,4,2 on 5,11,13,17,19,23,29,31,37,41,47, respectively, and no other primes. Infinity denotes saturation, approached as those exponents increase. The numerator and denominator agree in the binary and three-way trees. For any putative odd weird number N, its entire 47-smooth part H must be deficient since every perfect or abundant such H is semiperfect. Then abundance gives ∏(1−1/p)<I(H)/2 ≤1−ε/2 over primes p>47 dividing N. The elementary product bound ∏(1−1/p)≥1−Σ1/p hence gives **Σ1/p>ε/2** at every excess and every rank. For an arbitrary fixed finite set of odd primes the same gap calculation applies to its deficient inputs. A saturation index with at least one infinite exponent cannot equal 2 since its largest saturated prime remains in the numerator after reducing the fraction.

Team Nonexistence first completed menus through 37 inside the project. The literature scout independently reconstructed the 31 menu with static witnesses and completed the menu through 47. The director verified the witness lists and the 47 covering with a different branching rule and implemented the sharp margin computation. The early 31 result also has a third coordinate-threshold cover in the scout’s files. These are statements of project authorship; historical priority is unassessed.

To reproduce the 47 theorem, generate the table, verify it independently, and compare the digest with the recorded result:

    python -B smooth-input-fast.py 47 /tmp/erdos470-smooth-47.txt
    python -BI smooth_cover_audit.py 47 /tmp/erdos470-smooth-47.txt
    python -BI smooth_margin.py 17 23 31 37 47

The compressed 47-prime-ceiling table is supplied directly. Its uncompressed SHA-256 is 52a877517007bcb940cb30ffb7207690d78f1af72003aecb898762bb525f704f. It holds 91,438 distinct witnesses. Run `gzip -dc smooth-input-47-certificates.txt.gz > /tmp/erdos470-smooth-47.txt` to use the archived table. [47 table](smooth-input-47-certificates.txt.gz) · [Generator receipt](smooth-input-47.txt). [Full 47 replay](smooth-cover-47.txt) · [Sharp margin computations](smooth-margin-results.jsonl) · [31 replay](smooth-cover-31.txt).
