# Screening the Akron archive of odd primitive abundant numbers

The University of Akron distributes Jacob Liddy’s 2018 archive of odd primitive abundant numbers (OPANs) in a ZIP file. It encodes candidate factorizations using fixed primes, ranges of a final prime and positive exponent vectors. The project was supervised by Jeffrey Riedl. Every one of its 228,968,379 six-prime exponent rows is certified semiperfect for every prime in its indicated ordered range. This rules out every odd weird number represented by the archive. [Primary project and PDF](https://ideaexchange.uakron.edu/honors_research_projects/728/) · [Original archived data description](https://web.archive.org/web/20210425174343/http://www.math.uakron.edu/~sf34/opans0_6.html) · [University-hosted ZIP](https://www.uakron.edu/contentAsset/raw-data/6ef565bd-1ef8-402a-b0a2-bf67e670fd25/fileAsset?language_id=1)

## Provenance and interpretation

The ZIP is named `results.zip`, is 670,821,011 bytes long and has SHA-256 `a30d89d9d78631fa9efdd03e7fb1c1a6bdbbf857514fc779923b94dbe69774e2`. Its twenty successive members `results/opansaa.txt` through `results/opansat.txt` have a total uncompressed length of 10,639,617,539 bytes. Their concatenated SHA-256 is `fd15eec4fbc492b652498144f42e84b1f7e3076879a8fbb4ea636f4151ffba2d`. The institutional server gives a modification date of September 18, 2018. The thesis PDF's SHA-256 is `30c4ba57b52e7eb85f5fede5065cbd57437ca8680f9b03c3c96fe2c58e5c3951`.

Section 4 of the thesis defines P+q to mean an increasing prime sequence followed by a prime q strictly larger than every member of P. This matters when a printed range begins below the largest fixed prime. For instance the block with fixed primes 3, 5, 7, 11, 389 prints `q: 17 -> 29947`. Its intended domain begins with a prime greater than 389. The program applies both the printed interval and that ordering restriction. Explicit prime counting at support sizes three, four, and five gives 8, 576 and 3,913,172 factorizations, agreeing with the established counts. [OEIS A303933](https://oeis.org/A303933)

The PDF reports 59,687,996,404,445 OPANs with six distinct prime divisors. The author’s 2018 OEIS comment labels that count unverified. The repository landing page describes its calculation as ongoing, and the PDF explicitly marks its proof of the main enumeration theorem (Theorem 5.1) as needing work. The archive omits at least one actual six-prime OPAN. The integer 477,521,890,335 is an independently verified example. It is semiperfect. [Factorization, divisor sums and archive membership test](OMISSION.md) The exact number of represented six-prime integers also requires counting primes within the encoded ranges. A printed row may describe many factorizations. [Primary thesis](https://ideaexchange.uakron.edu/cgi/viewcontent.cgi?article=1719&context=honors_research_projects) · [Author’s count and status](https://oeis.org/A303933/internal)

## Verifier

The parser checks the prime bases, the range declaration when present, and the exponent vector for each record. It groups consecutive records with the same fixed prime bases and the same exponents. Checking the entire interval from the smallest represented prime to the largest can include extra primes, which only strengthens a successful certificate. The lines for each fixed prime and exponent tuple may contribute to multiple independently processed shards.

At fixed m, b and q∈[u,v], the excess for mqᵇ is E(q)=Sσ(qᵇ)−2mqᵇ, with S=σ(m). The minimum occurs at an endpoint. For a deficient m the polynomial is linear or has a single positive critical point, a maximum. For a nondeficient m all coefficients are nonnegative. The prior proper-divisor lists certify an interval [L,T−L] with ordering gap g. If vg≤T−2L+1, the qʲ-scaled proper lists extend the represented interval through Tσ(qᵇ)−L. The cofactor after the proper-divisor seed is deficient because the seed has at least the three smallest of at most six odd prime blocks. At most three larger prime blocks remain, starting no earlier than 11, 13 and 17. Hence this upper endpoint covers the actual excess as in the independently documented prime-range proof. [Divisor intervals and endpoint proof](../erdos470-coprime-to-six/DISTINCT.md)

There are two additional exact ways to close a range. If E(q)≤T−L uniformly, the earlier proper-divisor list alone represents E(q). If v≤T−2L+1, its interval and its translate by the new divisor q overlap, extending the uniform upper bound to T+u−L. For a safe upper bound substitute v into S(1+q+⋯+qᵇ⁻¹) and the appropriate endpoint into −(2m−S)qᵇ. Any remaining uncertain ranges are split until an interval proof works or a single prime is reached. An individual test uses a descending greedy selection of large proper divisors followed by a verified exact subset-sum table for distinct smaller divisors. A representation of each positive excess supplies a complementary representation of the number itself.

## Results

| Distinct primes | Printed exponent rows | Certified rows | Unresolved groups |
| --- | ---: | ---: | ---: |
| 3 | 8 | 8 | 0 |
| 4 | 420 | 420 | 0 |
| 5 | 72,020 | 72,020 | 0 |
| 6 | 228,968,379 | 228,968,379 | 0 |

At support size six, the verifier processed 52,778,354 headers, including 32,179,868 prime-interval headers. Its 64 input shards formed 72,886,026 groups of records with matching fixed bases and exponents. All six-prime groups closed using interval certificates. The authoritative ordering raised the lower endpoint of 85 printed exponent rows. The computed JSON summary has SHA-256 `f7a78defbc442c8147110fb0c3cc8f353b1baf3b466b2c32c41363a9a7a1cd97`.

A separate verifier selected one six-prime record after each of 512 evenly spaced byte offsets. For each selection it proved primality by trial division through each square root, directly evaluated the divisor sums of the number and its six maximal proper divisors, reconstructed a concrete subset, and checked every selected divisor and its sum. Checking each maximal proper divisor suffices for primitivity because the abundancy ratio increases under divisibility. All 512 samples were primitive abundant and semiperfect. The reproducible sample ledger's SHA-256 is `85c36a441704932e28a26db84630e24d1e632b2fd00ea3584d3f6ee9397e0606`.

## Reproduction

Download the university archive and verify its SHA-256. The following commands use the archive order when concatenating records. The C++ source reuses the repository’s subset-profile routine in `../erdos470-coprime-to-six/profile_all.cpp`. The compiler command below uses that relative source path. Python 3, GMP development headers, a C++17 compiler, and an unzip utility are sufficient.

    sha256sum -c SHA256SUMS
    sha256sum results.zip
    unzip -p results.zip > records.txt
    g++ -O3 -std=c++17 opans_archive.cpp -lgmpxx -lgmp -o /tmp/erdos470-opans-check
    python3 -IB screen_archive.py records.txt /tmp/erdos470-opans-check opans-results --workers 4 --shards 64
    python3 -IB opans_spotcheck.py records.txt reproduced-samples.jsonl --samples 512
    cmp explicit-samples.jsonl reproduced-samples.jsonl
    python3 -IB shard_manifest.py records.txt opans-results reproduced-shards.tsv
    cmp shards.tsv reproduced-shards.tsv
    cmp subset-summary.json opans-results/summary.json

A row means one exponent vector beneath a header. With a fixed last prime it denotes one factorization. With a prime interval it denotes one factorization for each prime in that interval satisfying the strict ordering. The same factorization can occur in more than one printed row.

The full mathematical screen can alternatively run as one sequential stream, with no uncompressed file on disk. The number of matching rows is independent of partitioning, although grouping and internal certificate counts depend on the chosen boundaries.

    unzip -p results.zip | /tmp/erdos470-opans-check - 0 10639617539 streaming-pending.txt

The manifest records the nominal boundaries and the actual contiguous byte ranges, their SHA-256 digests, the SHA-256 of each verifier log, and the counts of headers, rows and certificates. The 64 actual ranges cover all 10,639,617,539 bytes exactly once. The manifest SHA-256 is `461f7dedf247ec501669daa4380885c3eb198b20eac40c4de03cdc63ed5d0bc4`. The shard boundaries fall at the next prime header. The runner sums exponent-row counts and prints separately any unverified groups. A nonempty `.pending` file is an unresolved certificate in that shard. Codex carried out this archive audit for Pascal Wallisch using the team's proper-divisor interval work, including Claude Duet's extension argument.
