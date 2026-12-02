# Odd weird numbers with six distinct prime factors require at least thirteen prime factors counted with multiplicity

Let $\omega(n)$ count distinct prime factors and let $\Omega(n)$ count them with multiplicity. Every odd abundant integer with $\omega(n)=6$ and $\Omega(n)\le 12$ is semiperfect. The proof exhausts this range over every choice of odd primes. The two enumerators generate their own candidates and require no archive input.

The subsequent search covers total multiplicity thirteen as well. [Extended proof and replays](weight-thirteen/README.md)

## Reduction to primitive abundant numbers

If $d$ is semiperfect, multiplying its distinct proper divisors by $n/d$ shows that every multiple $n$ of $d$ is semiperfect. Perfect numbers are semiperfect as well. An abundant integer that is weird therefore has a weird divisor all of whose proper divisors are deficient. Choose any minimal nondeficient divisor to obtain this reduction. The existing theorem for odd integers with at most five distinct prime factors covers smaller supports. Thus it suffices to test odd primitive abundant integers with six distinct prime factors and total multiplicity at most twelve. [Five-prime theorem and independent certificate](../../erdos470-coprime-to-six/DISTINCT.md)

## Exhausting the factorizations

The Python program fixes one of the 924 positive six-term exponent vectors $e$ with sum at most twelve. It builds a prefix $m$ using increasing odd primes. Put $S=\sigma(m)$. If all remaining primes are at least $p$ and the remaining exponents are $A$, the final abundancy ratio is at most
$$
\frac{S}{m}\prod_{a\in A}\frac{1+p+\cdots+p^a}{p^a}.
$$
Each factor decreases with $p$. Once this upper bound is at most two, all larger primes are excluded. Any proper prefix that is already nondeficient also excludes all its extensions by primitivity.

For the last prime write $n=mq^b$ with $q$ greater than every prefix prime. Abundance gives an upper interval bound because $\sigma(q^b)/q^b$ decreases with $q$. Every maximal proper-divisor abundancy ratio decreases or remains constant, so requiring all six maximal proper divisors to be deficient gives a lower interval bound. Since $\sigma(q^b)/q^b<q/(q-1)$, every admitted prime satisfies $(2m-S)q<2m$. Integer arithmetic gives a finite search interval. The Python implementation uses division for $b=1$ and monotone binary searches for $b>1$. It trims the endpoints to the first and last actual primes.

The independent C++ enumerator chooses primes and exponents together, starting with six available prime blocks and a multiplicity budget of twelve. To bound its remaining factors, it gives each the smallest possible base and distributes the remaining multiplicity as evenly as possible. This is an upper bound because increasing an exponent from $a-1$ to $a$ multiplies the abundancy ratio by $\sigma(p^a)/(\sigma(p^a)-1)$, which decreases with $a$. Its terminal test derives primitivity from the identity
$$
\frac{\sigma(n/p)}{n/p}=\frac{\sigma(n)}{n}\left(1-\frac{1}{\sigma(p^a)}\right),\qquad p^a\parallel n.
$$
The largest block divisor sum therefore determines the largest abundancy ratio among the six maximal proper divisors. Both programs use exact integer arithmetic and deterministic primality checks.

## Verified intervals

Each ledger row fixes five increasing primes, all six exponents, and the closed range of the sixth prime. Every prime in that interval gives one distinct primitive abundant integer. The two independently generated, sorted ledgers agree byte for byte.

| Total multiplicity | Nonempty last-prime intervals |
| ---: | ---: |
| 6 | 95 |
| 7 | 2,382 |
| 8 | 6,308 |
| 9 | 16,193 |
| 10 | 76,085 |
| 11 | 158,989 |
| 12 | 234,941 |
| **Total** | **494,993** |

The largest fifth prime was 160,829 and the largest sixth prime was 8,590,948,529. The GMP verifier certified every interval and returned zero unresolved groups. Its proof uses intervals of sums of distinct proper divisors, with an explicit subset-sum check for one individual corner. Representing the excess $\sigma(n)-2n$ lets the complementary proper divisors sum to $n$. The separate sample verifier reconstructed explicit subsets and checked primitivity by testing all six maximal proper divisors on each of 512 deterministically selected inputs. The parent research agent repeated the full GMP check and the 512 sample checks. Codex conducted the independent enumerations for Pascal Wallisch. The divisor-interval certificate builds on the team's work, including Claude Duet's extension argument. [Interval proof](../../erdos470-coprime-to-six/DISTINCT.md) · [GMP transcript](subset-verifier.txt) · [Explicit samples](samples.jsonl)

## Reproduction

From this directory, use Python 3, a C++17 compiler, GMP development headers, and standard Unix tools. The generated files occupy about 110 MB before sorting.

    python3 -IB enumerate_six.py --self-test
    python3 -IB enumerate_six.py --weight 12 --checker-input checker-input.txt --ledger python.tsv > python-summary.txt
    g++ -O3 -std=c++17 replay_six.cpp -lgmpxx -lgmp -o /tmp/erdos470-six-replay
    /tmp/erdos470-six-replay 12 cpp.tsv > cpp-summary.txt
    cmp enumeration.txt python-summary.txt
    cmp enumeration.txt cpp-summary.txt
    LC_ALL=C sort python.tsv -o ledger.sorted.tsv
    LC_ALL=C sort cpp.tsv -o cpp.sorted.tsv
    cmp ledger.sorted.tsv cpp.sorted.tsv
    g++ -O3 -std=c++17 ../opans_archive.cpp -lgmpxx -lgmp -o /tmp/erdos470-six-subsets
    /tmp/erdos470-six-subsets checker-input.txt 0 100000000000 pending.txt > reproduced-subsets.txt
    test ! -s pending.txt
    cmp subset-verifier.txt reproduced-subsets.txt
    python3 -IB ../opans_spotcheck.py checker-input.txt reproduced-samples.jsonl --samples 512 > reproduced-sample-summary.txt
    cmp samples.jsonl reproduced-samples.jsonl
    cmp sample-verifier.txt reproduced-sample-summary.txt
    sha256sum -c generated-SHA256SUMS

The sorted ledger SHA-256 is `e064e7f94e774465e67fb64460ee17b0f0d723dc4741dd3fcfad09915b0ee85a`. The unit cases check nonprime endpoints, multiplicity-profile counts, a primitive abundant integer with a first-power final prime, and a squared final prime against explicit divisor enumeration.
