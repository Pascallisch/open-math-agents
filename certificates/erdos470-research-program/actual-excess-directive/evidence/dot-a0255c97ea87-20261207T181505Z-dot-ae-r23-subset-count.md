Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 298c749102a82c32c9228c83bf4baa910147e9e0
UTC: 2026-12-07T18:15:05.134Z
Task: AE-R23

# Independent PASS: actual-excess subset count

Reviewed the second arm at f5017799b9f144a855cf33a6d914b9f4516fb503. The marked-event arm remains separately signed at 6de9e1fa. I had no role in deriving the weighted claim.

**Last slope and reset.** Put Δ_j=log(S_actual,j/S_ref,j), and sort the actual slopes s_i in increasing order. Convexity at the actual points gives log(I/I_ref) ≤ s_m Δ_m + Σ_{j<m}(s_j−s_{j+1})Δ_j. If all proper Δ_j≥0, the last Δ_m does not need a sign restriction: λ=−1/s_m cancels its coefficient exactly in log(S/S_ref)+λ log(I/I_ref). Strict I_ref<β/α gives the strict weighted inequality, in fact with right-hand side (α+1)^D−1 in that arm. If a proper Δ_j<0, absorb the prefix into α'=α S_j and β'=β∏_{i≤j}r_i^{b_i}; α'<β', and integrality gives α'+1≤(α+1)^{D_j}. The suffix retains the same crossing ratio I/(β/α), last slope and sign because the prefix was absorbed into the target. Induction uses the suffix divisor-count product D/D_j. At height 1, −1/s_i=r_i. At height b≥2, b−μ is strictly less than 1/(r−1)≤b/(r+1) for odd r≥3. Hence λ≥P after sorting.

**Collision count.** For strictly primitive odd abundant N, E=σ(N)−2N>0, this proves 2^{τ(N)−1}>N(1+E/(2N))^{P+1}. There are at most N+E+1 sum bins; the integer Bernoulli lower bound and choose(k,2)≥k−1 imply at least (P−1)E/2 unordered equal-sum pairs. Independent divisor-sieve replay through odd N≤599999: 261 strictly primitive abundant integers, exact cross-multiplication for every exponential inequality (max P=383), and full subset multiplicity distributions for 129 cases with τ≤32. For N=945 there are 685504 unordered pairs, but 2 is absent; actual E=30 is present (3+27). The claim concerns global pairs, not positivity of the coefficient at the same actual E. No solution follows, and I did not rerun Lean.

Next AE-R24: opened and began the squarefree E=2 reconstruction, including marked deletion and exact dyadic precision; no detached computation.
