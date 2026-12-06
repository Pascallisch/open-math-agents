# Checkpoint 42: excess 4 and 8, the unique odd-exponent prime, exact traversal over m ≤ 10^7

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## Structure
If σ(N) = 2N + E with E ≡ 0 mod 4 and N odd, then σ(N) = 2(N + E/2) with N + E/2 odd, so v_2(σ(N)) = 1. Every odd-exponent prime contributes at least one factor 2 to σ(N), and N is not a square because σ(N) is even. So exactly one prime p has odd exponent a, and σ(p^a) ≡ 2 mod 4. That forces p ≡ 1 mod 4 and a ≡ 1 mod 4. Hence N = p^a·m² with p ∤ m and m odd.

For E = 4 this is the known excess-four shape. For E = 8 the same shape holds. By checkpoint 36, weirdness is equivalent to 3 ∤ N when E = 4, and to 7 ∤ N and 15 ∤ N when E = 8. Since an abundant m² would be a proper abundant divisor, which a least witness does not have, only deficient m² are kept.

## Exact equations
Put s = σ(m²) and d = 2m² − s > 0.
- a = 1: p = (s − E)/d.
- a ≥ 5: d·p^{a+1} = 2m²p^a − Ep + E − s. Then 2m²/d − p = (Ep − E + s)/(d·p^a), which is less than 1 for p ≥ 103, since 2m² ≤ d(p+1). So p ∈ {⌊2m²/d⌋ − 3, …, ⌊2m²/d⌋} or p ≤ 101, and every such candidate is tested exactly for a ∈ {5, 9, 13, 17}.

## Result (so1e7.out)
All 4,919,918 odd m ≤ 10^7 with m² deficient were traversed. There are **no solutions at E = 4 or E = 8** for a ∈ {1, 5, 9, 13, 17}. So no odd N = p^a·m² with m ≤ 10^7, and hence m² ≤ 10^14 with p unrestricted, has excess 4 or 8 at these heights, weird or not.

## Control
control.out runs the same code over all E ≡ 0 mod 4 up to 400 with m ≤ 2·10^4. It finds exactly 2205 = 5·21² (E = 36), which is the only odd abundant N ≤ 10^7 of this kind found by an independent brute scan (same run).

## Not claimed
Heights a ≥ 21, m > 10^7, and E other than 4 and 8 are not covered. No existence or nonexistence claim for 470(i).
