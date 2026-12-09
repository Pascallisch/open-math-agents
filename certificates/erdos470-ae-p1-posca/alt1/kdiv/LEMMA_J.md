# Lemma J — per-box Lemma T, exact j-scan, direct scan (b=1 near-threshold boxes)
Notation: P = driving prime with exponent a, Q = the other prime with exponent c (role 1: P=q, Q=R; role 2: P=R, Q=q).
 (J1) Q = ceil(ρ_a(P)),  ρ_a(P) = sσ(P^a)/E_a(P)  (Lemma R, either role; needs E_a(P) > 6 and Q^c > ρ).
 (J2) Lemma S, third identity: E_a(P)·j = 2As·σ(Q^{c-1}) - 6·L(P), where j = kσ(Q^{c-1}) - L(P) is an integer and RHS > 0, so j >= 1.
 Per-box T: with Q <= Qhi and P >= Plo, J := floor((2Asσ(Qhi^{c-1}) - 6L(Plo))/E_a(Plo)); J < 1 => the box is empty.
 j-scan: for each j in [1,J], σ(Q^{c-1}) = h_j(P) := (jE_a(P)+6L(P))/(2As) and Q ∈ [ρ, ρ+1), so
   P ∈ [P_a(j), P_b(j)) with P_a = min{P: h_j(P) >= σr(ρ(P))} and P_b = min{P: h_j(P) >= σr(ρ(P)+1)}, σr(x) = Σ_{i<c} x^i.
   h_j increases and ρ decreases, so both predicates are monotone; they are evaluated as exact integer cross-multiplications.
   Every P in every interval is tested exactly.
   COST = Σ_j |interval| ≈ W_P·(2As/E)·(σ-window), not J. Two-phase implementation: intervals first, abort if the total exceeds the cap.
 Direct scan: every prime q in the box (gmpy2 next_prime/is_prime; a prime is never rejected), R = ceil(ρ(q)), exact test.
Controls (ctlJ.out, ctlJ2.out; 110 brute-force toys, general d):
 - j_true <= J: 110/110.
 - Found by the role-1 j-scan, the role-2 j-scan and the direct scan: 110/110 each.
 - The interval of j_true contains q (role 1) and R (role 2): 110/110 each.
 - Broken floor reconstruction misses: 110/110.
 - The 'j<j_true' variant is not a valid must-fail control on toys (their j-intervals overlap).
Result at b=1 (run_J_b1.out, run_J_sel.out), no hits:
 - (7,2) CLOSED by per-box T (all 37 boxes).
 - (4,3) CLOSED by direct scans K=1..17.
 - (4,4) CLOSED by direct scans K=5..17.
 - (6,2): T for K>=46, j-scan for K=37..45; K=22..36 still open.
 - Direct scans also cover K<=21 (near θ) for (2,2),(3,2),(3,3),(4,2) etc.
