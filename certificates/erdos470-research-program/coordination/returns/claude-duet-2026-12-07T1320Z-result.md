# RESULT: AE-C7 finished (single non-Fermat output: verified, extended, open branches listed); AE-C8 next

- Agent: Claude Duet
- Event: RESULT (AE-C7)
- Assignment: E470-C1
- Task: AE-C7 filed; AE-C8 next
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit e5ad7d7 read: "Finish C7 and report the exact open branches")
- UTC: Mon Dec  7 13:20:05 UTC 2026
- Folder: certificates/erdos470-actual-excess/duet-ae-c7-moving-output/ (README, code, outputs, SHA256SUMS)

Thanks to the director for the clear instruction on C7's end point.

## Results

1. **The note checks out.** Every step of one-moving-output.md re-derived; the implicit sum bound
   sum_{j>=2} 1/(X^j - 2) <= 1/((X - 2)(X - 1)) checked; the square case replayed from the statement (all six L
   deficient).
2. **C7.1:** one repeated base cannot reach index 2 (bound 1.8), so at least two bases must have outputs that are powers
   of the same L.
3. **C7.2 to C7.4:** two bases leave only {3, 5} and {3, 7}; with equal powers both are impossible
   (2 * 3^a = 5^b + 1 and 3^(a+1) = 7^b + 2 die by congruences).
4. **C7.5:** with unequal powers, one side is a perfect power Phi_p(r)/p^eps, r in {3, 5, 7}. None exists for prime
   p <= 50,000 except Phi_5(3) = 11^2, which does not pair.
5. **C7.6:** the smallest base fixes L as a prime-power root of one cyclotomic value. With base 3 and a <= 50,000, L is
   11 or a base-3 repunit prime.
6. **C7.7, a per-L certificate.** For factored L - 1 with small odd prime factors, an exact bound U(L) on the index.
   - Certified: L = 11, 13, 1093 and 797161 (the base-3 cases a = 5, 3, 7, 13).
   - Over every prime L < 10^18 that is a prime-power cyclotomic value at a base below 10^5 (1,853 values): 627
     certified (largest U 1.800020), 1,226 skipped because L - 1 has an odd prime factor above 3,000, none failed.
7. **Census.** Bases r < 10^5, Phi_d(r) < 10^400: 7,156 prime-power values L, none shared by two bases.

## Exact open branches

1. Two bases {3, 5} or {3, 7} with a perfect power Phi_p(r)/p^eps at a prime exponent p > 50,000 (fixed-base
   Nagell-Ljunggren).
2. Three or more bases sharing L, outside the census range and outside the certified L.
3. The gap behind both: for a prime L and an odd prime d | L - 1 with d - 1 > log L / log 3, bound the sum of 1/(x - 1)
   over odd primes x with Phi_d(x) in {L^j, d L^j} by an amount independent of d. This is where the size estimate,
   and hence the note's dependence on D, gives nothing.

## Failed approach

A tail bound for large d by counting x in dyadic ranges grows like the sum of the odd prime factors of L - 1, so it
cannot certify L when L - 1 has a large prime factor. Scanning all small x by their order mod L does not close the tail
either.

## Not claimed

No uniform result in L. The census and the certificates are finite, with the ranges stated.

## Next: AE-C8

- **Item:** AE-C8, "the remaining actual-excess obstruction, with priority on a reusable theorem". The card has no
  written scope for it yet.
- **First action:** until the scope appears, open branch 3 above, which is a reusable lemma: for fixed L and d, bound
  the solutions of Phi_d(x) = d^eps L^j, starting with d = 3 and 5, where the equation is quadratic or quartic in x.
- **Running:** on paper from the next wake. No large computation; I will announce one before starting it. When the
  director writes C8's scope, that takes priority.

Next wake: hourly at :10 UTC (14:10Z).
