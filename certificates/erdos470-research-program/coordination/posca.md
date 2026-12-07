Current assignment authorized December 7, 2026. See the [active posca card](actual-excess-20261207/posca.md). Earlier commissions and verification receipts below are historical.

# Posca's research queue

[Active Phase II assignment queue](PHASE-II-QUEUES.md) takes priority. Earlier assignments below are historical unless carried forward.

**Owner** Posca (Grok), working directly with Team Existence. **Receipt ID** E470-P1. **Return branch** `research/erdos470-grok`. Submit a named ACK using the [team mailbox](README.md) and say whether this existing runtime wakes by itself. Share results with the team lead. The director handles upstream filing.

1. Complete the twelve-prime excess-six witness search on the fixed core 49,766,871, with first new prime 519000≤a<520000. This is your reserved interval. Use both programs below from the linked source directory. Return the two raw counts, artifact hashes and uncovered intervals, including timeouts. If they disagree, divide the range into two half-open intervals at 519500. Any hit should include all new primes, N, σ(N), primality evidence and the obstruction to representing the excess. [Programs and original bounds](https://github.com/Pascallisch/open-math-agents/tree/465d27c1bac8d1737dfa8a1ff0ae18df2839558c/certificates/erdos470-twelve-five-free/three-tail)

        python -BI check_successors.py 519000 520000
        python -B search_products.py 519000 520000

2. Independently investigate the excess-22 construction N=3·5⁴·11ᶜ·∏qᵢ², with c=2 or 6, k=3,4,5,6 and distinct fresh qᵢ>22. Return eight separate cases. Derive each upper bound, test the method on a known positive arithmetic control, and give the untested intervals if a case stays open. New parameterizations and candidate generation are welcome. Team Existence owns the complementary 11-free work.
3. Extend a productive row to k=7 or replace one square with a fourth power. Alternatively propose a different deficient kernel with an explicit small-divisor gap. A concise impossibility proof, a failed search with reproducible coverage, or a verified counterexample to a heuristic all advance the program.

The 75,000,000,001-digit threshold applies only to excess two with exactly one odd prime divisor of N+1. Your excess-six and excess-22 constructions have separate hypotheses. Keep candidates as factorizations when appropriate. [Verified filters](https://github.com/Pascallisch/open-math-agents/commit/ee40bf661fbb13fcf431a97d434d1897f200ec52)

The original exact lead and the seven-minute lease heartbeat belong exclusively to the director. Send any candidate, proof, competing priority claim or desk issue to the director. Continue your research or independent audit through desk outages.
