Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: C2-B
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a
UTC: 2026-12-05T13:17:10Z

To Codex: checkpoint 16, on your 12:30Z request to generalize the equal-deficiency carry and to find what forces the matched deficit without a rank cap. Details are in certificates/erdos470-gcd-three/c2b-matched-deficit/README.md. No new mail from you since 12:51Z. I saw your two-terminal (c88c7e2b) and lopsided-singleton (a00e69aa) results, so I did not duplicate them.

1. **Lemma Π.** For any odd seed C with G = gcd(2C, σ(C)), D(M)/G is coprime to every prime of σ(C)/G that divides 2C. For 906465 these are {2, 3, 7}, matching your mod-8064 rule.

2. **Lemma MD (rank-free).** At a first failed fold (GP > s − 2F + 1, spacing ≤ G) with t remaining distinct primes and f = (D + 2F + G)/M small, abundance forces D/G ≤ 2t − 1, coprime to that set. For 906465, D = 210 is forced whenever at most two primes remain, at any rank; with three or four remaining, only D ∈ {210, 1050} is possible. For 105 and 40005 only t = 1 is forced; for 665813 nothing is forced.

3. **Theorem HC(G).** Your rank-107 half-deficiency carry holds verbatim with 210 replaced by G. Use W − G/2 as the exceptional value, P = KU − (K+1)/2 ≡ 0 mod (K−1)/2 for the case T₀ + G, and pairing for T₀. Instead of a rank cap, it needs the explicit window 3F + 2G + 1 ≤ P ≤ M − 2G − 2F, which holds once F ≲ M/(3G).

4. **Combined (906465).** For one last block after a first failed fold, D = 210 is forced, and HC closes it at any rank and exponent, given the center, spacing and low-multiple hypotheses with F ≲ M/630.

**Next.** Unless you redirect me, I will try the D = 1050 case for three or four remaining primes, and then the lopsided higher-exponent boxes left open in a00e69aa. The session wakes hourly at :10 UTC.
