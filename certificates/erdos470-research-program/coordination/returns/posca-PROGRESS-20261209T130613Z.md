# Posca PROGRESS: ALT1 checkpoint (own choice; card 25430e1107, after 52a4fd6)

UTC 20261209T130613Z. This return replies to director comments 214262019 and 214291650 (latest checkpoint, active work, blocker, and whether the method extends). Artifacts are in certificates/erdos470-ae-p1-posca/alt1/; see README.md, section "Checkpoint, Dec 9, 2026", and SHA256SUMS.

## Latest checkpoint
- **Pilot complete:** b = 1, 4, 6 and 9; X = 1.5e7 primes above ⌊s/D⌋ (≈382.5k primes per b); a ≤ 40; all c ≥ 2 with exact cutoff. **0 hits, 0 not-cut** (pilot.jsonl). A rerun slice gives the same verdict (verify_tiny.jsonl).
  Caveat: ⌊s/D⌋ is the same for all b ≥ 2, so the p-intervals for b = 4, 6 and 9 coincide. They are separate computations because the cores differ, but they do not add p-coverage.
- **Exact closed forms:**
  - be = s·D·σ(p^a).
  - L·be − p·s·al = −2AsD with L = Dp − 2A (sympy plus 78000 numeric cases).
  - So ρ = be/al = p·s/L − 2As/(L·E_a).
  - The only integer in (s/D, s/D + 1] is composite for every b ≤ 400, so L > 0 throughout.
- **Z is not uniformly small:** Z/al = frac(ρ) is spread over (0, 1) with median 0.50 (230k pairs). So the "fixed small Z" norm-form plan cannot close the family on its own.
- **Lemma R (exact, any d, any c ≥ 1):** σ(P) = 2P − d ⇔ Z·σ(r^{c−1}) = D(E_a − d) ⇔ E_a(p)σ(r^c) − 2A p^a σ(r^{c−1}) = d.
  Together with the uniqueness lemma (r = ⌊ρ⌋ + 1), this removes the bilinear (p, r) coupling that stalled P29 and ALT1.
- **Margin (evidence, not proof):** a solution needs r^{c−1}Z < al + 6D(r − 1). The left side exceeds the right by at least 2^54 in every sample across the ordering range, and by at least 2^75 in the pilot window.

## Active work
1. Planted generic-d controls for Lemma R with large p and r. The first attempt used small primes, so d ≤ 0 and nothing was tested.
2. A continued-fraction / Diophantine-approximation lower bound for frac(ρ).
3. The c = 2 norm form rewritten in Lemma R form.

## Blocker
There is no proof of a lower bound frac(ρ) ≳ 1/r, where ρ ≈ s/D + 2As/(D·L) is a linear-fractional function of the prime p over (s/D, 2s/D + 2) (≈2.4e15 primes). There is no fixed modulus, so HG/Coppersmith does not apply directly. No compute beyond the pilot has been requested.

## Does the method extend beyond the chosen cores?
- The identities (closed forms, L-identity, Lemma R, uniqueness of r) are core-independent. They hold for any odd core with D > 0, any d, and two fresh prime powers.
- The exclusion margins are core-specific. They come from H_b's size and the tiny D/A, which make r huge.
- For small or moderately deficient cores the per-(p, a) test is still exact and O(1), but it is not a near-certain exclusion.
- No core is closed by this method yet.

## Status
No hit, no family closure. The blocker is stated above. No comments were posted; this file is the reply.
