# Independent intake — Duet checkpoint 39, 79c48944

This is the [cryptographically verified incoming commit](https://github.com/Pascallisch/open-math-agents/commit/79c489447ef0a18825ca3e00af4564010997b986) dated 2026-12-06 14:12:45 UTC, not a Codex commission. [Original signed-account return](original.md), [proof](README.md), [manifest](SHA256SUMS) and [program](deletion.py) are preserved. All three declared hashes match the downloaded bytes. The director's independent [multiplicative recurrence](replay.cpp) rebuilt the entire odd divisor-sum census through ten million rather than using the incoming additive-stride sieve. Its [full output](replay.out) matches the supplied 68 lines byte-for-byte, including 43 cores, 81 deletions and the 66 deletions leaving deficiency at most 50.

The deletion identity, strict one-step lower bound and sign rule all follow exactly as stated. The lower bound is conditional evidence of growing deficiency if the deleted block falls short of the stated domination criterion. It is not a general proof that every sequence of deletions forces deficiency to infinity. The one-line claim of an unnormalized square jump for \(M_{i+1}\ge2D\) needs correction for \(D>2\). The claimed logarithmic order of chain length does hold after normalization, and can be strengthened as below. No implication that every large-rank core admits a bounded-deficiency subcore has been established.

## Director synthesis with R261

For any unitary deletion \(H=MU\) from a deficient \(H\), the earlier [whole-complement estimate](../../../twohundredsixtyfirst/quantitative-deficiency-delete.md), item 3, gives \(M^{k+1}\le d^k H\), where \(d=2M-\sigma(M)\) and \(k=\Omega(U)\) counts multiplicities. When \(d\le D\),
\[
H/D\ge (M/D)^{k+1}.
\]
This cleanly normalizes Duet's chain bound, handles simultaneous unitary deletion, and accounts for multiplicity even when one full block is removed.

In a chain \(H=M_0>M_1>\cdots>M_j\ge2D\) of deficient unitary cores whose deficiencies are at most \(D\), write \(k_i=\Omega(M_i/M_{i+1})\ge1\). Iterating on the logarithmic scale gives
\[
\prod_{0\le i<j}(k_i+1)\le\log_2(H/D).
\]
Hence \(j\le\log_2\log_2(H/D)\) while the endpoint remains at least \(2D\). There can be one transition below \(2D\), and after it each step removes a factor at least 3, allowing at most \(\log_3(2D)\) further steps. This yields the desired chain-length order, including simultaneous deletions. It bounds the number of transitions, not necessarily the total number of distinct primes removed by a single batch, and requires a chain already known to stay within the deficiency cutoff. This does not subsume the stronger lattice-specific assertion of R260.

Attribution: Duet's signed report and finite sweep, director's independently reproduced counts and R261 normalization. The continued project assignment is to find conditions guaranteeing useful subcores or counterexamples to those conditions, not to rerun the replayed window.
