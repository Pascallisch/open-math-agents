# Independent eight-prime all-height exclusion audit

Under the inherited reductions that every candidate has

    N = y p^a q^b,  y=3^A 11^4 13^B 23^C 29^D 31^F,
    A≥12, B≥6, C,D≥4, F≥6, all A,B,C,D,F even,
    524309≤p<803537, p<q≤1719019, p,q prime, a,b≥1,

there is no solution to σ(N)−2N=6 or 18, regardless of exterior or core exponent size. This is conditional on the independently recorded eight-prime profile and prime bounds in `../../synthesis/PROOF-TREE.md`; it does not itself establish those prerequisite reductions or address other shapes. No director scratch program was read.

## Cover and arithmetic

`bins.py` partitions each variable even core exponent into exact values with r^(e+1)<10^25 and one tail e≥e0 thereafter; 11^4 is fixed. For exact blocks it discards any σ block divisible by 11,13,23,29,31, or whose individual 3-adic gcd exceeds 3². It does not test the combined 3-adic gcd at this stage. This is conservative: N is odd and gcd(N,σ(N)) must divide E∈{6,18}, hence must divide 18. For every retained exact or tail factor it computes outward index bounds in units 10^-18, using Python exact fractions and saturation for tails. The five option counts are 12,8,6,5,4, giving 11,520 cells.

`cover.cpp` uses unsigned 128-bit intermediates to multiply these bounds with outward rounding, and a complete sieve for all 20,820 admissible p and every q≤1719019. Each exterior exponent is split into 1 or ≥2. The ≥2 lower factor is 1+1/r+1/r² (rounded down) and the upper factor r/(r−1) is rounded up. Since the minimum N is much greater than 18·10^18, the target index lies strictly between 2 and 2+10^-18. Conservative integer inversion of the first-order q bounds supplies a q interval; each prime and its two exterior exponent classes in that interval is checked by the outward index interval. The simple preliminary cutoff y-index ≤2−10^-5 is safe because p≥524309 implies I(y)>2(524308/524309)^2>2−10^-5. Core lower index ≥2 is also impossible because the exterior factors increase the index by far more than 10^-18. No cell was skipped by these preliminary cutoffs in this run.

The C++ positive control uses planted rational core index 2/((1+1/p)(1+1/q)), with p=524309 and q=524341, and requires the scanner to visit exactly that q and exterior q exponent-one class. The negative control changes the core index to 1.8 and requires absence of that planted q/class. These are interval-code controls, not claimed integer solutions.

`refine.py` rebuilds exact rational lower/upper bounds for the 1,107 coarse outputs and uses the exact N lower bound to replace 10^-18 by 18/Nmin. It eliminates 850. `resolve.py` independently subdivides each of the 257 remaining exponent boxes, splitting the free factor with largest possible saturation gap into its exact current exponent and the remaining tail: increment 2 on core coordinates, 1 on exterior coordinates. It rejects using exact rational index bounds or a gcd(Nmin,fixed σ product) that does not divide 18, with a finite guard recorded as unresolved if reached. Fully fixed cases are compared to the exact target. The resulting 555 nodes produce 149 low-index, 131 high-index and 126 fixed-gcd leaves, zero unresolved and zero target witnesses. The guard was not reached. Terminal leaves total 406; the 257 roots and 149 splits account for all 555 nodes.

## Replay

Run in this directory:

    python -BI bins.py
    g++ -O3 -std=c++17 cover.cpp -o cover
    ./cover > cover.out
    python -BI refine.py | tee refine.out
    python -BI resolve.py | tee resolve.out

Expected stderr: `p_count 20820`, `positive control passed`, `negative control passed`. `cover.out` reports 11,520 cells, 479,692,800 exterior-p tests and 1,107 coarse hits. `refine.out` reports 257 survivors; `resolve.out` reports zero unresolved and witnesses. `hits.txt`, `survivors.txt`, and output receipts are saved. `q_nonempty_intervals` in `cover.out` counts nonempty integer q envelopes before prime and class filtering, not accepted q's.

The director's first evaluation identified a vacuous return in the initial planted-control harness. It was corrected, the planted q/class and negative control were enforced, and the full scan and refinements rerun. The defect was in the emit=false control only; scientific outputs above are from the corrected replay. Independent referee review is still appropriate.
