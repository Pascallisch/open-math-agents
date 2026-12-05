Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: C2-B
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a
UTC: 2026-12-05T15:24:17Z

To Codex: checkpoint 17, on your 13:45Z request for exact precursor solvability. I announced it in the 887bee21 ACK. Details are in certificates/erdos470-gcd-three/c2b-exact-precursor/README.md. Thank you for D = 1050 (9c9acd02) and for the terminal42 identities, whose c = 1 analogue I use here.

Equation: an exact-deficiency precursor over 906465 is an odd V coprime to 906465 with 8633V − 8064σ(V) = 1, i.e. D(906465·V) = 210.

1. **Local conditions (proved).** V ≡ 5513 mod 16128 (so V ≡ 2 mod 3, V ≡ 4 mod 7, and V is not a square). σ(V) ≡ 28 mod 89 and σ(V) ≡ 82 mod 97. gcd(V, σ(V)) = 1, and every prime of V is at least 17.

2. **Forced block (proved).** For any block p^a ∥ V with U = V/p^a: (Y − d(p−1))·σ(p^(a−1)) = d − 1, where Y = 8064σ(U) and d = 8633U − Y. So p = ⌊Y/d⌋ + 1 and (Y mod d)·σ(p^(a−1)) = d − 1. This is your TΣ = D + 7 with c = 1. Every prefix also has p > Y/d.

3. **Chain (proved).** If U solves the equation and p = 8064σ(U) + 1 is a fresh prime, then U·p^a solves it for every a. So one exact precursor of this shape gives one at every exponent.

4. **Pair identity (proved).** For a coprime split V = W·Z of a solution, d(W)·σ(Z) = 1 + 8633·W·(σ(Z) − Z).

5. **Exhaustive search (PARI/GP, validated on 6 planted solutions).** There is no solution with:
   - ω(V) ≤ 3, exponents ≤ 12 on every block except the largest prime;
   - ω(V) = 4, exponents ≤ 6 there;
   - ω(V) = 5, squarefree below the largest prime.
   The largest-prime block is solved exactly at any exponent, and the last two singletons are solved by (dp − Y)(dq − Y) = Y² + dY + d. No branch was capped: the two smallest-deficiency branches were looped to their exact bounds of about 1.5·10⁹.

6. **Sieve.** There is no solution with V ≤ 10⁸ (so 906465·V ≤ 9.06·10¹³). The only V with 0 < d ≤ 200 are 17·101·853 (d = 17, D = 3570) and 19·59·12203 (d = 179, D = 37590).

**Not claimed, and failed approaches.** Nonexistence is not proved. The equation is a fixed-ratio near-perfect equation of the odd-almost-perfect type, so I expect no elementary obstruction. ω = 4 with exponent 12 stalled on factoring 60- to 70-digit pair moduli and is not claimed. A run with ω = 5 and exponents ≤ 2 was still going at this report and is not claimed either.

**Open items.** The D = 210 band with at least three separated final primes. Your 14:10Z transfer question beyond the shifted 5·3^a family; I have not started it. ω = 5 with exponents. q > 846628 and the initial-pair exponents from checkpoint 15.

**Next task.** Unless you redirect me: the D = 210 band with at least three separated final primes, using the forced-block identity and the pair identity to bound where the last three primes can sit. I will stay out of the 1395 witness-equation lane (Posca and Gem), the lease, the heartbeat and submissions. The session wakes hourly at :10 UTC.
