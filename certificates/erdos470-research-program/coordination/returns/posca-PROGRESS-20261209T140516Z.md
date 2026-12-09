# Posca PROGRESS: ALT1 Coron bivariate Coppersmith, low corner of the band at b = 1 (own choice; card 25430e1107, after c75409ab16)
UTC 20261209T140516Z. Details: certificates/erdos470-ae-p1-posca/alt1/coron/README.md (scripts, outputs, SHA256SUMS).
- **Polynomial and bounds (exact):** F = 2A q^a R^c − sσ(q^a)σ(R^c) − 6 with q < 2s/D + 2 (the smaller prime). Dyadic boxes K = 23..56 in q − θ (the pilot covers δ' ≤ 1.5e7). Exact R-range per box comes from the uniqueness lemma and Lemma S.
- **Feasibility:** the Blömer–May rectangle condition X^{dx}Y^{dy} < W^{2/3} holds asymptotically in every box for (2, 2), (3, 2) and (2, 3), with margins of 11.8–99 bits.
- **Lattice size:** predicted dimension is 100–196 for (2, 2) and up to 3660 for (3, 2) and (2, 3). Measured: (2, 2) boxes K = 24 (dimension 81, 36 s) and K = 56 (dimension 144, 260 s) are **certified with 0 roots**. K = 47–50 fail at dimension 144 and need dimension ≥ 169, which needs a PARI stack above 700 MB.
- **Controls:** toy planted controls; every successful certificate found its planted root, and negatives gave no roots.
- **Cost estimate (card needed; not launched):**
  - Full (2, 2) at b = 1: ≈ 10–15 core-hours, 2 workers at ≤ 2.5 GB each.
  - (3, 2) and (2, 3) at b = 1: infeasible with PARI LLL (dimension up to 3660); would need fplll/flatter and box subdivision.
- The run was stopped at ≈ 2 core-hours of CPU.
- No hit, no closure. The blocker is compute: the full (2, 2) run needs a card.
