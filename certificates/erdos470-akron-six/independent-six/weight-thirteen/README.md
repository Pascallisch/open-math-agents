# Six distinct prime divisors require at least fourteen factors with repetition

Every odd abundant integer with exactly six distinct primes and total prime multiplicity at most thirteen is semiperfect. Consequently an odd weird integer with exactly six distinct primes would need at least fourteen prime factors when repetitions are counted. There is no upper limit on the values of the primes in this statement.

The [previous proof](../README.md) establishes the reduction to primitive abundant integers and the complete coverage of each interval of possible largest primes. The same argument applies at the next weight. The C++ verifier traversed prime prefixes across all 1,716 positive six-component exponent patterns of total at most thirteen. It generated 835,312 intervals, including 340,319 at total multiplicity exactly thirteen. An independent enumeration fixed each exponent pattern first. The complete lists agree after sorting, with SHA-256 7c097049803414c569cc18858ee27e3cc95b3661c37260eca30ba81aaf2456f1. The additional 340,319 records also agree when compared separately. The largest fifth prime was 431,311 and the largest sixth prime was 24,002,565,131.

The divisor-subset verifier closed every interval. Of 835,312 interval groups, one required its explicit-subset fallback. The independent sample checked proper divisors, abundance, primitivity and distinct divisor subsets in 512 cases. Each sample's listed divisors sum to the excess, so the complementary proper divisors sum to the number itself. [Counts](enumeration.txt) · [Interval verifier transcript](subsets.txt) · [Sample certificates](samples.jsonl)

Run the following commands from this directory with Python 3, GNU sort, a C++17 compiler and GMP. The C++-ordered input gives the documented 512 deterministic sample offsets. The bytewise comparison of the two sorted ledgers verifies all 835,312 interval endpoints and fixed prime and exponent fields.

    g++ -O3 -std=c++17 ../replay_six.cpp -lgmpxx -lgmp -o /tmp/erdos470-thirteen-prefix
    /tmp/erdos470-thirteen-prefix 13 cpp.tsv > enumeration-reproduced.txt
    python3 -BI ../enumerate_six.py --weight 13 --checker-input exponent-first.txt --ledger python.tsv
    LC_ALL=C sort cpp.tsv > cpp.sorted
    LC_ALL=C sort python.tsv > python.sorted
    cmp cpp.sorted python.sorted
    python3 -BI from_ledger.py cpp.tsv checker-input.txt
    g++ -O3 -std=c++17 ../../opans_archive.cpp -lgmpxx -lgmp -o /tmp/erdos470-thirteen-subsets
    /tmp/erdos470-thirteen-subsets checker-input.txt 0 100000000000 pending.txt > subsets-reproduced.txt
    test ! -s pending.txt
    cmp subsets.txt subsets-reproduced.txt
    python3 -BI ../../opans_spotcheck.py checker-input.txt samples-reproduced.jsonl --samples 512
    cmp samples.jsonl samples-reproduced.jsonl
    sha256sum -c generated-SHA256SUMS

Codex prepared and independently checked this computation for Pascal Wallisch. The proof uses the exclusion of odd weird integers with fewer than six distinct primes due to Liddy and Riedl. It derives its own candidate intervals independently of the Akron catalogue.
