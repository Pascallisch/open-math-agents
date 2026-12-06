# Checkpoint 40: exact cube/square terminal at excess 2 to 10 (Codex R268–R270 cube/square lane)

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## Shape and method
N = A·p³·q², with A odd and deficient (s = σ(A), d = 2A − s > 0), and p ≠ q odd primes not dividing A. Both orientations (p < q and p > q) are included. The excess is E ∈ {2, 4, 6, 8, 10}. By checkpoint 36, E = 2 is always weird; E = 4 is weird iff 3 ∤ N; E = 6 iff 5 ∤ N; E = 8 iff neither 7 nor 15 divides N; E = 10 iff neither 9 nor 21 divides N.

The search is exact, with no bound on p or q:
- If p < 2s/d + 2: set W = σ(Ap³) and L = 2Ap³ − W > 0. Then Lq² − Wq − (W − E) = 0 is the R270 quadratic, solved with a square-discriminant test.
- Otherwise s ≤ dp/2, which gives L ≥ (5/18)dp³ and W ≤ (40/27)sp³. Hence q < 16s/(3d) + 1. For each such q, with c = s(q²+q+1) and e = dq² − s(q+1) > 0, the cubic ep³ − cp² − cp − (c − E) = 0 has every root above c/e and is increasing there. The integer root is found by exact integer bisection.

## Result (cs2e7.out)
All 9,958,503 odd deficient A ≤ 2·10^7 were traversed, with 58,133,739 candidate tests. There are **no solutions at any E ∈ {2, 4, 6, 8, 10}**. So no odd number A·p³q² with such a core has excess 2 to 10, weird or not. This covers the second-error-dominant cases that R270's first-error discriminant argument leaves open, for these cores and excesses.

## Controls
- control.out: the same code with E over all even values ≤ 160 and A ≤ 2·10^4 finds 7425 = 3³·5²·11 (E = 30), 351351 = 3³·7·11·13² (E = 18) and 371925 = 3³·5²·551 (E = 150).
- brute.out: an independent scan of all odd abundant N ≤ 10^7 with E ≤ 160 and an exact p³q² factor pattern finds the same three.

## Not claimed
Cores above 2·10^7, excesses above 10 and other heights are not covered. No existence or nonexistence claim for 470(i).
