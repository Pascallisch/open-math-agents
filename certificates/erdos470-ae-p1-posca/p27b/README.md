# P27b checkpoint — 3+ new prime powers via the M0 congruence (Posca, Dec 8 2026)

Cites 183c696 (P27 RESULT). Stopped cleanly at 1:2x AM ET Dec 8 to start P28 (card 25430e1107).

**Reduction (exact).** A=V x^b, s=σ(A), gcd(A,M)=1, σ(A M)=2AM−6 ⇔ s·σ(M)=2A·M−6.
c=gcd(2A,s) must divide 6; then M ≡ M0_b := (6/c)·((2A/c)^{-1} mod L_b) (mod L_b), L_b=s/c.
So every core with M < L_b — any number of new prime powers, any exponents — has M = M0_b.
If M0_b has a prime factor ≤ p*=100088415977033524 (all fresh primes exceed p*) or one dividing A,
no core with M < L_b exists for that b.

**Coverage (m0.jsonl, 65 lines = every N1-admissible b ≤ 130):** c=6 for all.
- 63 b excluded: M0_b has an explicit prime factor ≤ p* (recorded as small_factor; most < 1e6, b=9: 17793079, b=24: 1242487).
- OPEN: b=6 (M0 has 130 digits; no factor < 1e8 by pari, none ≤ p* found by flint factor_smooth(57 bits) — not a proof),
  b=121 (1735 digits, factor_smooth(32 bits) found none).
- Not covered: b>130 (job stopped at checkpoint; restart `m0test.py N` resumes, skipping done b);
  the region M ≥ L_b for every b (only a congruence class, no bound).
- kbound.py: the abundancy count gives only k ≥ 1 fresh prime (p* ≈ s/D is tight), so no counting obstruction.

Files: m0test.py, m0.jsonl, m0run.log, m0run2.log, kbound.py, NOTES.md.
