# A lower bound for the number of odd primitive abundant integers with six distinct prime factors

There are at least **59,687,996,417,113** odd primitive abundant integers with six distinct prime factors. The published Akron archive contributes 59,687,996,121,779 distinct such integers. Nine explicit families absent from the archive contribute another 295,334. This lower bound exceeds the value proposed in 2018 by 12,668.

Jacob P. Liddy and Jeffrey M. Riedl's September 17, 2018 paper states on page 2, “We found that $|OPAN(6)|=59687996404445$.” Their definition includes perfect numbers as nondeficient. All numbers in the lower bound above are strictly abundant and have only deficient proper divisors, so they satisfy that definition as well. On October 16, 2018 Liddy described the proposed sixth term as “at present unverified” in OEIS A303933. The new result excludes that value. The exact value of the sixth term remains open. [2018 paper, p. 2](https://ideaexchange.uakron.edu/cgi/viewcontent.cgi?article=1719&context=honors_research_projects) · [Author's OEIS comment](https://oeis.org/A303933/internal)

## Counting the archive

Each six-prime exponent row specifies five fixed primes and a sixth prime q. The sixth prime is either fixed or ranges over the printed closed interval, subject to q exceeding the fifth prime. We used the twenty source files in the university ZIP, in archive order, with concatenated SHA-256 `fd15eec4fbc492b652498144f42e84b1f7e3076879a8fbb4ea636f4151ffba2d`. [Archive provenance and grammar](../README.md) · [University-hosted ZIP](https://www.uakron.edu/contentAsset/raw-data/6ef565bd-1ef8-402a-b0a2-bf67e670fd25/fileAsset?language_id=1)

| Quantity | Count |
| --- | ---: |
| Six-prime exponent rows | 228,968,379 |
| Row and admissible sixth-prime pairs | 59,687,996,401,168 |
| Duplicate occurrences beyond the first | 279,389 |
| Distinct six-prime integers represented | **59,687,996,121,779** |

For each row the count is $\pi(h)-\pi(l-1)$, where $[l,h]$ is its effective last-prime interval. Unique factorization permits an overlap only if the first five primes and all six exponents match. The verifier checks that the fixed five-prime prefixes occur in increasing lexicographic order and merges their intervals separately for each exponent vector. Its sieve counts low endpoints and the primecount library evaluates the remaining sparse linear combination. Two evaluations agreed on the contribution of every noncancelling endpoint above one billion, in aggregate. One evaluated all 463,994 individual prime-count arguments. The second grouped nearby endpoints into 36,369 clusters and counted intervening primes with a segmented sieve. Both gave 47,850,307,234,424. [Individual prime counts](primecount-replay.txt) · [Segmented-sieve cross-check](segmented-replay.txt)

We also verified that each represented integer is primitive abundant. For a fixed five-prime prefix m, fixed exponent vector, and final exponent b, the abundancy of $mq^b$ decreases as q increases. Checking abundance at the largest q suffices. Each maximal proper-divisor abundancy ratio decreases or stays constant as q increases, so checking all maximal proper divisors at the smallest q suffices. At a given n these checks can be combined. If $T$ is the largest of the six block sums $\sigma(p^a)$ and $E=\sigma(n)-2n$, then all six maximal proper divisors are deficient exactly when $ET<\sigma(n)$. This follows from $\sigma(n/p)/(n/p)=(\sigma(n)/n)(1-1/\sigma(p^a))$. Every other proper divisor divides a maximal one. Integer endpoints outside the primes give conservative tests, with a fallback to the nearest genuine prime. A separate GMP run on all 64 contiguous source ranges certified each of the 228,968,379 six-prime rows, with zero unresolved groups. [Primitivity scan summary](primitivity-summary.json)

## Nine missing families

Let $m_0=3^2\cdot5\cdot7\cdot107=33,705$, with $\sigma(m_0)=67,392$. For each fifth prime p below, put $m=m_0p$, $S=67,392(p+1)$ and $D=2m-S>0$. For a prime $q>p$, the integer $mq$ is abundant precisely when $Dq<S$. Hence every admissible q is given by the integer upper bound $\lfloor(S-1)/D\rfloor$. Since q+1 is the largest sum of a prime-power block in $mq$, the maximal proper divisor with the greatest abundancy ratio is m. The deficiency of m proves primitivity for every admitted q. An Eratosthenes sieve through the largest integer endpoint counts the primes in these ranges.

| p | First q | Last q | Distinct primitive abundant integers |
| ---: | ---: | ---: | ---: |
| 3,761 | 3,767 | 828,523 | 65,533 |
| 3,767 | 3,769 | 613,363 | 49,586 |
| 3,769 | 3,779 | 564,593 | 45,892 |
| 3,779 | 3,793 | 404,323 | 33,654 |
| 3,793 | 3,797 | 289,889 | 24,689 |
| 3,797 | 3,803 | 268,291 | 22,982 |
| 3,803 | 3,821 | 241,391 | 20,806 |
| 3,821 | 3,823 | 185,833 | 16,291 |
| 3,823 | 3,833 | 181,219 | 15,901 |
| **Total** | | | **295,334** |

The archive grammar fixes the first five primes in increasing order in every six-prime header. For these families the first four primes are 3, 5, 7, and 107. The membership program scans the full verified archive and checks every header beginning with that prefix. None has a selected p as its fifth fixed prime in a six-prime record. The families are pairwise disjoint because p is always the fifth prime. This gives the stated lower bound by addition. The calculation concerns primitive abundance. These nine families have also been proved semiperfect in the independent multiplicity check. [Six-prime divisor-subset proof](../independent-six/README.md)

## Reproduction

The C++ verifier uses GMP, libprimesieve and libprimecount, including their development headers. A 64-bit Linux C++17 toolchain and Python 3 suffice. Prepare records.txt from the university ZIP as in the [archive instructions](../README.md), then run the following commands from this directory.

    sha256sum -c source-SHA256SUMS
    g++ -O3 -std=c++17 catalog_audit.cpp -lgmpxx -lgmp -lprimecount -lprimesieve -o /tmp/erdos470-catalog-audit
    /tmp/erdos470-catalog-audit records.txt reproduced-terms.tsv > reproduced-catalog.txt
    python3 -IB check_catalog_result.py reproduced-catalog.txt
    python3 -IB nine_families.py records.txt > reproduced-families.json
    cmp nine-families.json reproduced-families.json

The following alternate route reproduces the completed separate cardinality and 64-shard primitivity checks. Start with a new cache file for the transcript comparison. The prime-count resolver uses libprimecount through its public C ABI.

    g++ -O3 -std=c++17 count_rows.cpp -o /tmp/erdos470-count-rows
    /tmp/erdos470-count-rows records.txt row-terms.txt 10639617539 > reproduced-first-pass.txt
    cmp first-pass.txt reproduced-first-pass.txt
    python3 -IB resolve_prime_counts.py reproduced-first-pass.txt row-terms.txt fresh-pi-cache.txt --workers 4 > reproduced-primecounts.txt
    cmp primecount-replay.txt reproduced-primecounts.txt
    g++ -O3 -std=c++17 clustered_prime_count.cpp -lprimecount -lprimesieve -o /tmp/erdos470-clustered-count
    /tmp/erdos470-clustered-count row-terms.txt /dev/null cluster-ledger.txt > reproduced-segmented.txt
    cmp segmented-replay.txt reproduced-segmented.txt
    g++ -O3 -std=c++17 primitivity_shard.cpp -lgmpxx -lgmp -o /tmp/erdos470-primitivity
    python3 -IB ../screen_archive.py records.txt /tmp/erdos470-primitivity primitive-results --shards 64 --workers 4
    cmp primitivity-summary.json primitive-results/summary.json
    python3 -IB check_primitive_shards.py primitive-results

The clustered program takes the same sparse endpoint coefficients as the individual prime-count method. Passing /dev/null evaluates every required absolute anchor anew. A directory-local prime-count cache can instead be supplied as its second argument to reuse previously computed anchors. Relative offsets in a cluster are checked by sieving the actual interval. The expected transcript is `distinct endpoints 463994 clusters 36369 anchors 26359 large endpoint contribution 47850307234424`.

Each entry in the primitivity log ledger has the verified header-aligned source range, the number of six-prime rows tested and a SHA-256 digest of the complete verifier log. The legacy “explicit subsets” counter in the generic summary records the number of primitivity checks that refined composite endpoints to actual primes. Every six-prime group closed on its initial endpoints.

Codex carried out this archive audit and constructed the nine families for Pascal Wallisch. The parent research agent separately checked the arithmetic on all 295,334 integers individually. Liddy and Riedl supplied the published archive.
