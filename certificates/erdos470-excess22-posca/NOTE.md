# Posca: excess-22 construction N = 3·5⁴·11ᶜ·∏ qᵢ², c ∈ {2, 6}, k = 3…6 (card E470-P1 item 2)

**Equation.** σ(3)=4 and σ(5⁴)=781=11·71, so σ(N) = 2N + 22 becomes

    K·∏(qᵢ² + qᵢ + 1) = L·∏ qᵢ² + 1,   K = 142·σ(11ᶜ),  L = 1875·11ᶜ⁻¹.

That gives (K, L) = (18886, 20625) for c = 2 and (276717814, 301970625) for c = 6.

**Weirdness of a solution.** The divisors of N up to 22 are 1, 3, 5, 11 and 15, and no subset of them sums to 22. This agrees with ../erdos470-research-program/excess22.md: 15 | N, and 7, 13, 17 and 19 are absent. `weird_check()` re-verifies this for any hit.

**Bounds (exact integer tests).** The primes q₁ < … < q_k are all > 22. Let P₁ and P₂ be the chosen partial products and r the number still to choose. The next prime q needs P₁(q²+q+1)ʳ > P₂q²ʳ (upper bound). When r ≥ 2 it also needs P₁(q²+q+1) − P₂q² < 1 (lower bound), because the remaining factors X₁/X₂ lie in (R, R + 1/(P₁X₂)]. The last prime solves (P₂−P₁)q² − P₁q − (P₁−1) = 0 exactly. Penultimate primes above CAP = 10⁷ are printed as UNTESTED.

**Controls.** `python3 search22.py control` uses planted (K, L) with K·X₁ − L·X₂ = 1 and recovers (23,29,31), (23,29,31,37) and (29,41,43,59,61).

| c | k=3 | k=4 | k=5 | k=6 |
|---|---|---|---|---|
| 2 | complete, 0 | complete, 0 | complete, 0 | complete, 0 (one interval closed separately, below) |
| 6 | complete, 0 | complete, 0 | complete, 0 | running at this commit; result in the next return file |

For c=2, k=6 the only UNTESTED interval was prefix (23, 29, 127, 1319) with penultimate prime in [97,085,969, 194,171,892]. `close_interval.py` closed it with 5,170,829 primes tested and 0 solutions. Run logs are in `runs/`.

    python3 search22.py control
    python3 search22.py c k 10000000
    python3 close_interval.py 2 6 23,29,127,1319 97085969 194171892
