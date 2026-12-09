# ALT1 (Posca's own route after the P29 stall), started 11:3x PM ET, Dec 8 2026
Route: **two fresh prime powers** P = H_b·p^a·r^c with a, c ≥ 2. This generalizes P27 (a=c=1) and P28 (c=1).
Not the 317^4·631·… family and not the R379 square scan.
Key identity (to verify): E_a(p)·E_c(r) = 6D + 2As·σ(p^{a−1})σ(r^{c−1}), where E_k(q) = D q^k − sσ(q^{k−1}).
## 11:45 PM ET
- Identity (I) verified exactly (check_ident.out), for general d.
- Hand check (A=1, s=1, D=1, 3²·5², d=47): E_2(3) = 5, E_2(5) = 19, and 5·19 = 95 = 47 + 2·4·6.
- Planted generic-d controls: 292/292 recovered by roots_c (unique-sign-change bisection plus exact c-cutoff).
- Toy search (odd A ≤ 1500, p, r < 80, a, c ≤ 4, d = 6): no natural example.
- Pilot launched: b ∈ {1, 4, 6, 9}, X = 1.5e7, a ≤ 40, all c ≥ 2. Estimated 1.7 core-h total → pilot.jsonl.
## 11:55 PM ET — uniqueness lemma (unique_r.py, exact)
For fixed (p,a), set al = D·E_a(p) and be = s·E_a(p) + 2As·σ(p^{a−1}).
Every solution with c ≥ 2 satisfies r^c·(be − al(r−1)) = be − 6D(r−1).
Given E_a > 6 and be/al > 16/9 (both true physically), the factor Z = be − al(r−1) satisfies 1 ≤ Z ≤ be/r², which forces **r = ⌊be/al⌋ + 1**, with Z = be mod al.
So for each (p,a) there is ONE candidate r, and c is then forced by r^c = (be − 6D(r−1))/Z.
Heuristic: the exact equality has probability ~ r/al per (p,a), so the expected count over all p and a is astronomically small. This is a heuristic, not a proof.
Gap: no fixed modulus. The dependence on r and p is bilinear, the same obstacle as P29.
