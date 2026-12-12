# POSCA-11 closing-event audit (Posca, Team Existence)

Card: coordination/returns/director-20261212-grok-POSCA-11.md (843628546b3). ACK: returns/posca-ACK-20261212T212315Z.md (55d307275f5).
Context: POSCA-10 exponent audit (exponent-audit/, 996151887a9), Dot 19444f3c (event-denominator cutoff), Dot b4a9ba9502 (closure cancellation), my POSCA-09 audit (event-bound-audit/, 443aa906cf3).
Hypotheses (as in the audit): N odd, rank k fixed, 0 < E = sigma(N) - 2N <= C, C >= 1 integral, K = C + M (or K*), outside the perfect-core family N = d p.
Before the next event x, R = U/D is the unreduced event approximation. All arithmetic exact. No enumeration. Height-one (ALT1 b=1) stays paused.

## 1. What "distance from 2" means
At a cut, the distance from 2 is |R - 2| = |U - 2D|/D. Write g = |U - 2D|, a positive integer whenever R != 2.
A closing event is x = p_i^a_i with a_i >= 2; just before it the block p_i is partial, so R != 2 there (POSCA-09 Section 4) and g >= 1.
The proof of x <= K D uses only g >= 1: |R - 2| < K/(x - 1) and |R - 2| >= 1/D. Dot's local ceiling x <= ceil(K D / g) keeps g.
"The distance needed for a uniform power saving" means a lower bound |R - 2| >= c D^(delta - 1), i.e. g >= c D^delta, with c > 0 and delta > 0
depending only on the fixed k and C (uniform in N).

## 2. What bound is needed (threshold)
At a closing, D_new = x D/(p_i - 1) <= x D/2.
- If g >= c D^delta (0 < delta <= 1) at every closing, then x <= (K/c) D^(1-delta) + 1 and D_new <= A D^(2-delta), A = max(2, K, K/(2c) + 1/2).
- If only g >= c (log D)^B, then D_new <= A D^2/(log D)^B. Then log D still grows by a factor tending to 2 (checks.py part E, illustration only),
  so the doubling base 2 is unchanged and the exponent 2^T - 1 is unchanged up to lower-order terms. So a polylogarithmic gain in g is not enough;
  a fixed positive power of D is the threshold. A constant gain in g (for example g >= 2) changes only the constant A.

## 3. Conditional lemma (proved)
Assume that at every closing cut of N, g >= c D^delta, where 0 < delta <= 1 and c > 0 depend only on k and C. (If delta > 1, replace it by 1.)
Let rho = 2 - delta, r = #{a_i >= 2}, s = k - r. Then, outside the perfect-core family,
    N <= A^alpha,   alpha = 2^s (1 + rho) ((2 rho)^r - 1)/(2 rho - 1) + 2^s - 1,   A = max(2, K, K/(2c) + 1/2).
For rho = 2 this is 2^(k+r) - 1. For rho < 2 and r >= 1 it is strictly smaller. For r = k it behaves like (2 rho)^k = (4 - 2 delta)^k, against 4^k.
For r = 0 (squarefree N) there is no closing and the exponent stays 2^k - 1.
Proof.
(a) The events of each block of exponent >= 2 are its opening p_i and its closing p_i^a_i, and the opening comes first. Each exponent-one block
    gives one merged event. So there are r openings, r closings and s merged events, and each closing is preceded by the opening of its own block.
(b) Let alpha_t be defined by D_t <= A^(alpha_t), alpha_0 = 0. At a non-closing event D_new <= x D <= K D^2 <= A D^2, so alpha -> 1 + 2 alpha.
    At a closing, alpha -> 1 + rho alpha, by Section 2. Both maps are increasing.
(c) Exchange. Applying multipliers lambda_X then lambda_Y to alpha gives 1 + lambda_Y + lambda_X lambda_Y alpha. The difference between the two orders
    is lambda_Y - lambda_X, independent of alpha. So swapping two adjacent events to put the smaller multiplier first does not decrease the final value.
    A non-closing (multiplier 2) placed just before a closing (multiplier rho < 2) can be swapped unless the non-closing is the opening of that same block.
    Hence in a maximizing realizable order, each closing is immediately preceded by its own opening, and the blocks (O_i C_i) are contiguous.
    Merged events and openings have the same multiplier, so moving a merged event across an opening changes nothing, and moving it after a closing
    does not decrease the value. So a maximizing order is (O C)^r followed by the s merged events.
(d) One block (O C) sends gamma to 1 + rho + 2 rho gamma. From gamma_0 = 0, gamma_r = (1 + rho)((2 rho)^r - 1)/(2 rho - 1).
    Then s doublings give the stated alpha. Induction on D_t gives N = D_T <= A^alpha.
Checked by exhaustive enumeration of realizable orders for k <= 4, k + r <= 7 and rho in {1, 5/4, 3/2, 19/10, 2} (checks.py part D).
Scope: the lemma is conditional. It does not prove the hypothesis g >= c D^delta, and it assumes the bound at every closing cut.

## 4. Does the actual closing event supply that distance?
Not in general at the level g >= 2: there are actual closing cuts with g = |U - 2D| = 1, where the distance equals 1/D, the value already used.
Construction. Let F_0 = 3, F_1 = 5, F_2 = 17, F_3 = 257, F_4 = 65537 (the Fermat primes). For S_j = {F_0, ..., F_(j-1)},
    U = prod F_i = 2^(2^j) - 1,   D = prod (F_i - 1) = 2^(2^j - 1),   U - 2D = -1.
The state is realized just before a closing x when every base in S_j is partial (q < x <= q^b) and all other bases are unseen (base >= x).
Explicit abundant witnesses (checks.py part B), each with E > 0, x <= K D for C = E, and D_after = D x/2:
| j | partial set | closing x | D | U-2D | N (digits) | k |
| 1 | {3} | 9 | 2 | -1 | 277272567 (9) | 7 |
| 2 | {3,5} | 9 | 8 | -1 | 32175 (5) | 4 |
| 3 | {3,5,17} | 27 | 128 | -1 | 28285875 (8) | 4 |
| 4 | {3,5,17,257} | 729 | 32768 | -1 | 541869286272215625 (18) | 5 |
| 5 | {3,5,17,257,65537} | 177147 | 2^31 | -1 | 1269093908350277367102757177457726953125 (40) | 6 |
The full factorizations are in checks.out. U is odd and D is a power of 2, so gcd(U, D) = 1 and the reduced form has the same |P - 2Q| = 1.
The chain cannot be extended by one more prime with |U-2D| = 1: the candidates are q = 2D +- 1, and 2^32 + 1 = 641 * 6700417 and 2^32 - 1 = 3 * 1431655765 are composite.
So this gives five witnesses, not an infinite family.
Consequence: any uniform bound g >= c D^delta must have c <= D^(-delta) at D = 2^31, i.e. c <= 2^(-31 delta). Since the witnesses are finite,
they do not rule out a small enough c. They do show that the closing event, by itself, does not force g >= 2, and they do not refute a power bound.
Other small witnesses: 78975 = 3^5 5^2 13 (E = 26), last event closing x = 243, D = 650, g = 2; 1468935 = 3^6 5 13 31 (E = 114), last closing, D = 4030, g = 4.
At a last closing, all other blocks are exact, and with m = N/p^a one has U - 2D = p E(m) + 2m (checked in lastdist.py). So g bounded with D unbounded
at last closings is the question whether p sigma(m) - 2(p-1) m can stay bounded for arbitrarily large m.
Scans (range observations only, not used as proof): closing cuts of odd N <= 2*10^5 with E > 0 have g = 1 in 12 cases, all with D = 8 (g1.py).

## 5. Verdict
Conditional lemma: proved (Section 3). Counterexample to the inference "the closing event supplies g >= c D^delta": not obtained; the Fermat-chain
witnesses only show g = 1 occurs at closing cuts, with D up to 2^31. Fallback: the weakest missing arithmetic bound is
    there exist c > 0 and delta > 0, depending only on k and C, such that |U - 2D| >= c D^delta at every closing cut,
for odd N of rank k with 0 < E <= C outside the perfect-core family. A bound g >= c (log D)^B would not suffice (Section 2).

## Files
- events.py: copy of exponent-audit/events.py (event process).
- checks.py / checks.out: parts A-E (chain, witnesses, last-closing witnesses, recurrence order check, threshold illustration).
- g1.py / g1.out: closing cuts with |U-2D| = 1 among odd N <= 2*10^5, E > 0 (range observation).
- sylv.py / sylv.out: the Fermat-prime chain and its termination.
- gdist.py, lastdist.py: exploratory scripts for the range observations quoted in Section 4 (lastdist.py checks the identity U - 2D = p E(m) + 2m).
Reproduce: python3 checks.py.
