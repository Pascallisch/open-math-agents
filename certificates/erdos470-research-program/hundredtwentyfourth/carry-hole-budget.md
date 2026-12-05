# Counting unused holes forces terminal carry growth

December 5, 2026. Director, with independent checks by Team Nonexistence. This result is uniform in precursor rank and the eventual exponent. It is not asserted in the absence of the two arithmetic margins or a hole-count control.

Let `M` be deficient, `D=2M−σ(M)≥4`, `s=σ(M)−M`, and let `A` be its proper-divisor subset sums. Let a fresh prime `P` satisfy `P≥2D` and `0<T=2M−DP<P`. Let `g≤D` bound the maximum gap in `A`. In the [center-free terminal carry theorem](../hundredtwentysecond/center-free-carry-block.md), all states are `0,…,D`, only `D` accepts, start is `0`, and `u→v` iff `Pv−u∈A∪(M+A)`. Exactly one possible interior state is excluded from the two disjoint band tests, `D/2` for even `D`, `(D+1)/2` for odd `D`.

For each nonexceptional interior destination `v`, take its window of `D` integer queries `Pv−u` for `u=0,…,D−1`. The earlier band estimates place that window entirely in `[0,s]` or `[M,σ(M)]`. If it is in the upper band, reflect it in `σ(M)` rather than translating by `−M`. Call the resulting window in `[0,s]` `J_v`. Reflection preserves membership in the correct subset-sum set. Define the **hole budget**

```
C = ∑_{nonexceptional interior v} |J_v \ A|.
```

A hole counts once for each window containing it. In particular if `B` is the total number of holes in the whole hull `[0,s]`, then `C≤2B`. If `T>D` and `P≥T+D−1`, the sharper estimate is `C≤B`. Equivalently one can use only the holes in these windows, avoiding any assumption of a complete center.

## Growth inequality

Let `R_j` be the states in `[0,D−1]` reachable by at most `j` steps, and write `r_j=|R_j|`, as long as `D` has not yet been reached. Because 0 has a loop, different paths can be padded to equal lengths. If a nonexceptional interior state `v` is not reached by `j+1`, all its `r_j` distinct queries from reachable states miss `A` after the indicated mapping. At least `D−r_(j+1)−1` such destinations are excluded (0 is already reachable and at most one destination is exceptional). Hence

```
r_j [D−r_(j+1)−1] ≤ C,
r_(j+1) ≥ D−1−⌊C/r_j⌋.
```

Windows from one band are disjoint, as their same-band centers are at least `P≥D` apart, so each proper-sum hole can be charged at most twice. For the improvement, an unreflected lower window at center `wP` is `[wP−D+1,wP]`. A reflected upper window at center `wP` is `[wP+T−D,wP+T−1]` with `w=D−v`. If `T>D`, the two kinds at the same center are disjoint. If `P≥T+D−1`, neither can overlap either kind with the next center. This gives the multiplicity-one bound. More generally the exact window budget counts only holes used by this argument.

## From growth to exact semiperfection

Once `r_j>D−⌊D/g⌋`, there must be `g` consecutive reachable states: otherwise each of the `⌊D/g⌋` disjoint full g-blocks misses at least one state. The earlier carry-block theorem then accepts within two more steps. Its final band always meets `A` here. If `T≤D`, the band `[T−D,T−1]` contains 0. Otherwise it lies in `[0,s]` since `P<2M/D≤M/2≤s` (the hypotheses imply `M>D²`). It contains `D` consecutive integers, so a gap bound of `g≤D` supplies a represented value.

In particular if `C<⌊D/g⌋−1`, one reachability step from 0 already exceeds the g-block threshold, giving semiperfection by exponent 3. This holds with `2B` in place of `C`, or with `B` under the disjoint-window margins. For `g=2`, the weaker `C<D−2` suffices by exponent 5. Indeed the latter strict inequality first gives `r₁≥2`. At the next step it gives `r₂≥D−1−⌊(D−3)/2⌋`: for even `D` this exceeds `ceil(D/2)`, and for odd `D` it is at least that threshold. In odd `D=2k+1≥5` the following step has `r₃≥2k−⌊(2k−2)/(k+1)⌋>k+1`. The two subsequent steps then suffice. These claims do not rule out weird completions at smaller exponents before a semiperfect one appears.

The preceding gap-two counterfamily shows why the gap alone cannot replace the budget. In particular the elementary `M=5·3^a` cores can have few holes relative to `D` yet cannot themselves satisfy `M>D²`, so they are not applications of this terminal theorem. Natural next inputs are near-perfect precursors with certified sparsity of holes in these specific strips, or sharper arithmetic conditions on which holes can populate them.

The [exact control replay](carry-controls.py) includes `M=315,P=97`, with `D=6,T=48`, `B=2` but `C=0`, and `M=41265,P=509`, with `D=162,T=72`, likewise `B=2,C=0`. Both meet the terminal hypotheses. In the first, the exact window count proves more than the immediate total-hole threshold. In the second, the first semiperfect exponent is two, with the singleton still deficient. These are semiperfect controls only.
