# Posca card-ready COST PROPOSAL — close the 11 open ALT1 pairs at b=1 (card 25430e1107). NOTHING LAUNCHED.
Written 12:08 PM ET, Dec 9 2026 (real `date`). Coverage source: replay/UNCOVERED_b1.json (272 boxes) and kdiv/lemV_cost.out.
Already certified, not counted below: (2,2) box K=24 (Coron; independent check_cert VALID-EMPTY) and K=56 (Coron; not yet independently re-checked).

## Tooling facts (box)
- No C/C++ compiler, no cmake, no GMP/MPFR/fplll headers. flatter cannot be built.
- fpylll 0.6.3 wheel: 15x slower than PARI qflll at these sizes.
- Available: PARI (cypari2), python-flint 0.9 (fmpz_mat.lll in C), gmpy2.
- Lemma V in C needs gcc or clang plus libgmp-dev, or a prebuilt static binary. Coron at dimension >= 200 needs fplll+flatter (C++,
  GMP/MPFR) or a machine with them. Options: (a) Pascal installs a toolchain on the box via apt; (b) run on a machine with one;
  (c) stay in Python+FLINT at about 10x the C cost.

## Per-pair plan and estimates (core-hours; RAM <= 2.5 GB per worker)
| pair | uncovered boxes | method | est. core-h | confidence |
|---|---|---|---|---|
| (6,2) | K=22..36 (15) | Lemma V (3-D lattice; 2^26.7 enumerations) | Python+FLINT ~3; C ~0.3 | medium (method unvalidated: pilot first) |
| (3,5) | K=39..45 (7) | Lemma V (2^27.2) | Python+FLINT ~4; C ~0.4 | medium |
| (3,3) | K=22..45 (24) | Lemma V (2^31.3) | C ~7; Python ~70 | medium-low |
| (3,4) | K=22..45 (27) | Lemma V (2^31.3) | C ~7; Python ~70 | medium-low |
| (2,2) | K=22,23,25..55 | Coron bivariate (dim 81–225; K>=45 needs dim >= 196) | >= 20–30 (PARI); convergence uncertain for K>=47 | low |
| (3,2), (4,2), (5,2) | K=22..43: Lemma V (~2^31 total); K=44..56: kappa ~ D, Lemma V ~2^31–2^56 | Lemma V + Coron for the top | top boxes: Coron predicted dim 240–3660 => infeasible without fplll/flatter; >> 100 | very low |
| (2,3), (2,4), (2,5) | kappa >= D in all but the top box | Coron (predicted dim 342–3660 for (2,3); higher degree worse) | infeasible as specified | very low |

## Recommended card (smallest useful step)
1. Lemma V pilot, about 0.5 core-h, Python+FLINT, no new tooling. Implement it, run planted/must-fail toy controls and an independent
   replay check, then run one (6,2) box (K=22). This validates the cost model.
2. If the pilot holds: run (6,2) and (3,5) in full, about 7 core-h Python, or about 1 core-h with a C toolchain. That closes 2 pairs.
3. (3,3) and (3,4) only with a C toolchain (~14 core-h).
4. (2,e) and the top boxes of (e,2) have no feasible plan with current tooling. They need fplll/flatter or a new theoretical idea.
   Item 3 of this round tests a local-solvability angle for (2,2).

## Addendum (12:30 PM ET, before any card): scope reduced from 11 to 2 pairs
Local-solvability obstructions (see the PROGRESS posca-PROGRESS-20261209T173018Z.md) close 9 of the 11 b=1 pairs with no search. Only (2,3) and (3,2) remain, both with uncovered boxes K=22..56. The Coron (2,2)/(2,e) and the even-even rows of the table above are now moot. The remaining card ask is Lemma V or Coron for (2,3)/(3,2) only. Per the table, (3,2) Lemma V is about 2^56.7 lattice work, which is infeasible as-is; (2,3) has κ ≥ D. So the recommended card is now a theory step (Lemma V refinement with the new residue-class restrictions mod 4·5·7·13·…), not compute.
