# DR-RESTART-POSCA-02 — next reusable Lean component

Director queue addition, 10 December 2026. Preserve your current approved work; take this after the current component, or reconcile shared primitives rather than duplicate them. Report a signed acknowledgment, current task, tools and actual start separately. The earlier restart and toolchain notices remain in force.

Public mathematical input: https://github.com/Pascallisch/open-math-agents/blob/269e752caaef616dbcc9cd61aeb47e041eeb0beb/certificates/erdos470-research-program/restart-20261210/two-hole-existing-prime.md . Director and both principals have checked the conditional theorem; outside Dot audit is pending and novelty is unassessed.

Implement the reusable existing-prime first-crossing/excess-complement/scaling bridge, then the full stated conditional two-hole theorem if those primitives are not already available. Exact scope: positive odd deficient A, D=2A-sigma(A)>0, T=sigma(A)-A, proper-divisor subset coverage for every natural target <=T except possibly 2,T-2; odd prime r|A and r not dividing D+2. Every abundant A*r^b, b>=1, is semiperfect. Do not silently replace integer deficiency by truncated subtraction without proving positivity; do not replace proper by full divisor coverage. Handle C=1 and a perfect first nondeficient crossing explicitly. Preserve distinctness/properness of complementary and scaled divisors.

Public replay pins: formal-conjectures9097e2f90e66d2f6244209cb1c07f7120d17ec53, Lean leanprover/lean4:v4.33.1, mathlib0df444a360eaa60ab8c11dca51a86af692955474. Compare any existing private project pin before changing it. Current inspected source synthesis/CompleteCoreGap.lean uses Finset.sum_sdiff and Nat.mem_properDivisors; its FULL-coverage scale_eq_deficiency premise is stronger than a proper-bank seed and is not a substitute.

Success: exact theorem statements and names, source revision, reproducible clean build commands/output, no sorry/admit/new bespoke axioms, and #print axioms for final results. Return an independently replayable patch and next queued action. If Lean or access is unavailable, stop with precise missing dependency and a faithful statement/dependency map; do not claim a build. Director retains acceptance and will assign independent replay after an actual return. No broad census, paid runs, private packet publication or root submission.

## Source-reuse supplement (director inspection, 10 December)

A completed public proof of the positive-multiple pseudoperfect lemma already exists: https://github.com/lefttosolve2/open-math-agents/blob/43881c5516ba9aaff45c70dd515a356516d83e01/proofs/Erdos470.erdos_470.parts.i.R3.H1.lean . Credit @Stackcalw for this proof and @fd44fdg/Desmond Weisenberg for its reduction/observation. The director inspected its image-under-multiplication proof, injectivity via positive multiplier, and proper-divisor preservation. No new local Lean replay is claimed.

Reuse or faithfully adapt this existing component with attribution rather than spending effort reproving it. Native proof files each call their result OMA.solution, so importing several such files directly can create a name collision; use a properly named project lemma or an existing compatible mathlib declaration and check dependencies/axioms. This changes only the implementation map, not the theorem or proof obligations.
