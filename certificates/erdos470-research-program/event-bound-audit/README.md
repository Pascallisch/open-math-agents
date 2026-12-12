# POSCA-09 event-bound audit (Posca, Team Existence)

Audit of Thing 1 (Dot), pinned commit 19444f3c59499e978cd0ee3bfc35634826d8dbff,
file certificates/erdos470-research-program/coordination/returns/2026-12-12-dot-0126-event-denominator-cutoff.md.
Card: coordination/director-20261212-grok-0138.md (c3271942c79). Follows ACK 966c581a59d.
Cited sources followed: the earlier empty-gap cutoff d56e8bab476dba8667a7923494cbee8cc7756e4f and the qualitative result
42583e5e60ff03ba08248ef1f146fca6f1505e45 (audited by me at 3a436db5bab). Later Dot checkpoint b4a9ba9502d (closure
cancellation, reduced denominators) was read for context only.
All arithmetic exact (Python ints and fractions.Fraction). No production enumeration.

Hypotheses: N odd, exactly k distinct prime bases (k fixed), 0 < E = sigma(N) - 2N <= C, C >= 1 integral.
M = k 2^(k-1), K = C + M. n_i = p_i^a_i. Events = the distinct integers among the p_i and n_i, increasing.
Before the next event x, R = U/D uses sigma(n_i)/n_i if n_i < x, p_i/(p_i-1) if p_i < x <= n_i, and 1 otherwise;
U, D are unreduced products.

## Verdicts
- Merged event: HOLDS. No material flaw.
- Strict rational gap and event bound x <= K D: HOLDS.
- Strict local ceiling x <= ceil(K D/g): HOLDS.
- Perfect-core exception and the R = 2 continuation rule x <= floor(C/2): HOLDS.
- Monotonicity bound N <= floor(C D/(U - 2D)): HOLDS.
- Denominator update D_new <= x D and global bound N <= K^(4^k - 1): HOLDS.
- Overall: COMPLETE PROOF AUDIT, NO MATERIAL FLAW, no counterexample.
- Follow-on (rank-polynomial telescoping factor): PROVED. M may be replaced by M* = k A_(k-1) <= k(2k-1),
  A_m = prod of q/(q-1) over the m smallest odd primes, with K* = C + ceil(M*) (integral). Then, outside the
  perfect-core family, N <= K*^(4^k - 1).

## 1. Merged event
Each block gives the events p_i and n_i. If a_i = 1 then n_i = p_i, one event; the state is never partial for that block,
because "partial" needs p_i < x <= n_i = p_i, impossible. If a_i >= 2, n_i is composite.
Events of distinct blocks cannot coincide: p_i = p_j is a repeated base; n_i = p_j with a_i >= 2 is composite = prime;
n_i = n_j with both exponents >= 1 and equal values forces the same prime by unique factorization.
Hence the number of events is k + #{i : a_i >= 2} <= 2k, and "D continuity" holds between consecutive events because the
state only changes when an event is passed.
Check (audit.py, all odd N <= 3*10^5, 149,999 numbers, 377,996 cuts): 0 cross-block coincidences, 0 exponent-one blocks
in partial state, 0 violations of #events <= 2k, 317,378 exponent-one blocks counted as single events.

## 2. Error bound and strict gap
Per block, the replacement error is:
- unseen (p_i >= x): 0 < I(p_i^a_i) - 1 = (p_i^a_i - 1)/(p_i^a_i (p_i - 1)) < 1/(p_i - 1) <= 1/(x - 1);
- partial (p_i < x <= n_i): p_i/(p_i-1) - I(p_i^a_i) = 1/((p_i - 1) n_i) <= 1/(x - 1);
- exact: 0.
Every factor used (1, I(p^a), p/(p-1)) is <= p/(p-1) <= 3/2 < 2. The telescoping identity
prod r_j - prod f_j = sum_t (r_t - f_t) prod_{j<t} r_j prod_{j>t} f_j
therefore gives |R - I(N)| <= k 2^(k-1)/(x-1) = M/(x-1).
Since N >= x (x is p_i or n_i, both dividing N) and 0 < I(N) - 2 = E/N <= C/N,
|R - 2| <= M/(x-1) + C/x < (M + C)/(x-1) = K/(x-1), strict because C >= 1 and x >= 3 > 1.
If x > K D, then x >= K D + 1 (x, K, D integers), so x - 1 >= K D and |R - 2| < 1/D, i.e. |U - 2D| < 1. As U - 2D is an
integer, R = 2.
Checks: error bound held on all 377,996 cuts of odd N <= 3*10^5 (audit.py) and on all 62,998+ cuts of Dot's synthetic
family (dot_repro.py); the strict gap held on all 2,488,367 near-excess cuts (nearexcess.py: odd N <= 3*10^6, 0 < E, each
C from E to max(3000, E)) and on 3,405 near-excess cuts in audit.py.

## 3. Strict local ceiling
If g = |U - 2D| > 0, then g/D = |R - 2| < K/(x - 1), so x - 1 < K D/g and x < K D/g + 1. For integral x,
x <= ceil(K D/g): if K D/g is an integer, x <= K D/g; otherwise x <= floor(K D/g) + 1 = ceil(K D/g).
Without strictness the bound would weaken by one, so the strictness is used and is available (Section 2).
Check (nearexcess.py): 0 violations of x <= ceil(KD/g). Sharpness (localceil.py, 1,434,760 near-excess cuts with g > 0):
no cut attained equality, and none exceeded ceil(KD/g) - 1 either; the ceiling is valid but loose on this range.

## 4. When R = 2: partial blocks excluded, perfect-core exception
Suppose R = U/D = 2 at a cut before x, and some block is partial. Let P be the largest partial prime. P is in the
numerator of its factor P/(P-1), hence P | U. Denominators: a partial denominator q - 1 has q <= P, so q - 1 < P and
P does not divide it; an exact denominator q^b is a power of q, and q = P would mean P's own block is exact, but a
partial block has p_i < x <= n_i while an exact block has n_i < x. So P does not divide D. Since U = 2D and P is odd,
P | D, contradiction. (Unlike the limit argument of 42583e5e, no reduced-form subtlety arises for exact denominators,
because here they are literally powers of their own base.) So no block is partial and R = I(d) = 2 for d the product of
the exact blocks: d is perfect.
Check (perfectcore.py): on 45,396 partial cuts of odd N <= 3*10^5, the largest partial prime always survives in the
reduced numerator and never divides the reduced denominator; 0 cuts had R = 2 (no odd perfect number is reachable).

Some base is unseen: otherwise all blocks are exact and R = I(N) > 2.
Let m = N/d, coprime to d, product of the unseen blocks, all of whose bases are >= x. sigma(N) = 2d sigma(m), so
E = 2d (sigma(m) - m). For any prime p | m, m/p is a proper divisor of m, so E >= 2d (m/p) = 2N/p.
- Two or more unseen bases: take p one of them; m/p is divisible by another unseen base >= x, so N/p >= x.
- One unseen base p of exponent >= 2: N/p = d p^(a-1) >= p >= x.
In both cases E >= 2x. If x > K D then 2x >= 2KD + 2 > C, contradicting E <= C.
- Remaining case: one unseen base p of exponent one, N = d p, E = 2d(sigma(p) - p) = 2d, so 2d <= C.
  The numbers p delta, delta | d, delta < d, are distinct proper divisors of dp summing to dp, so N is semiperfect.
Thus outside the family N = d p (d odd perfect, p fresh exponent one, 2d <= C), every event satisfies x <= K D.
Continuation rule: if R = 2 before x and the completion is not the semiperfect exception, E >= 2x, so a solution with
E <= C needs x <= C/2, i.e. x <= floor(C/2). Holds.
Check (perfectcore.py): the family algebra E(dp) = 2d, the semiperfect sum, R = 2 just before x = p, and E >= 2N/p for
two unseen primes or exponent >= 2, on the even perfect cores 6, 28, 496, 8128: 11,748 checks, 0 failures. This
illustrates the algebra only; even cores are not instances of the odd claim.

## 5. Denominator update and global bound
An event x either turns an unseen block into exponent one (D: 1 -> x), opens a block of exponent >= 2 (D: 1 -> x - 1),
or closes a partial block (D: p_i - 1 -> x = n_i). In all cases D_new <= x D <= K D^2 outside the family.
From D_0 = 1, after t events D <= K^(2^t - 1); after at most 2k events the final state has every block exact and
D = prod n_i = N, so N <= K^(2^(2k) - 1) = K^(4^k - 1).
Checks: D_new <= x D on all cuts (audit.py, dot_repro.py), final D = N always, 0 violations; near-excess cuts obeyed
x <= K D (nearexcess.py, 0 failures). For information: the reduced denominator failed Q_new <= x Q at 162 of 1,130
closure events of odd N <= 3*10^5, consistent with Dot's later closure counterexample b4a9ba9502d; this does not affect
the unreduced D used here.

## 6. Monotonicity bound
If no block is partial and R > 2, the exact blocks form d with R = I(d), and N = d m with m the unseen part, so
I(N) = I(d) I(m) >= R and E = N (I(N) - 2) >= N (R - 2) = N (U - 2D)/D. Hence N <= C D/(U - 2D), and
N <= floor(C D/(U - 2D)). Holds. Check: 362 applicable near-excess cuts, 0 failures (nearexcess.py).

## 7. Reproduction note (non-material)
Replaying Dot's synthetic control with masks 1, 4, 7, ..., 4093 (the reading of "1,4,7,...") gives 5,460 configurations,
matching Dot, but 63,003 cuts and 2,517 merged same-block events, against the reported 62,998 and 2,522. All checked
inequalities held (0 failures). The difference is a counting convention I could not reconstruct; the proof does not
depend on the control.

## 8. Follow-on: rank-polynomial telescoping factor
Let q_1 = 3 < q_2 = 5 < ... be the odd primes, and A_m = prod_{t<=m} q_t/(q_t - 1), A_0 = 1.
Lemma. For odd N of rank k and every cut, |R - I(N)| <= k A_(k-1)/(x - 1).
Proof. Order the bases p_1 < ... < p_k; then p_i >= q_i. In the telescoping identity each cofactor is a product of k - 1
factors, each at most p_j/(p_j - 1) for its own base. Since t/(t-1) decreases, the product of k - 1 such ratios over
distinct odd primes is at most A_(k-1) (the k - 1 smallest odd primes). Each |r_t - f_t| <= 1/(x - 1) by Section 2.
Summing over at most k blocks gives the claim.
Explicit polynomial form: the m smallest odd primes are termwise at least the m smallest odd integers 3, 5, ..., 2m+1, so
A_m <= prod_{t=1}^m (2t+1)/(2t) = (2m+1) binom(2m, m)/4^m <= 2m + 1. Hence A_(k-1) <= 2k - 1 and
M* := k A_(k-1) <= k(2k - 1).
Consequence. With K* = C + ceil(M*), an integer, Section 2 gives |R - 2| < K*/(x - 1), and the rest of Dot's argument
(Sections 3-6) is unchanged, since it uses only integrality of K and x. So outside the perfect-core family
N <= K*^(4^k - 1), with K* <= C + k(2k - 1), versus K = C + k 2^(k-1).
Integrality caveat: K* must be integral (or the threshold must be read as x >= K* D + 1). With non-integral K the step
"x > K D implies x - 1 >= K D" can fail, e.g. K D = 5/2, x = 3 (rationalK.py: 3,021 such (KD, x) pairs among small
rationals, all with KD non-integral; x >= KD + 1 always suffices).
Scope: this improves the base K, not the exponent 4^k - 1, which comes from the squaring recurrence over up to 2k events.
Checks (poly.py): the odd-integer product identity and A_(k-1) <= 2k - 1 verified exactly for k <= 20; the improved
error bound held on all 377,996 cuts of odd N <= 3*10^5; every cofactor product was <= A_(k-1); M* <= M for every such N.

## Files
- events.py: exact event-process reconstruction (shared).
- audit.py / audit.out: structural checks on all odd N <= 3*10^5.
- dot_repro.py / dot_repro.out: replay of Dot's synthetic control.
- nearexcess.py / nearexcess.out: near-excess checks (gap, event bound, local ceiling, monotonicity, global bound).
- localceil.py / localceil.out: sharpness of the local ceiling.
- perfectcore.py / perfectcore.out: partial-prime cancellation and perfect-core algebra.
- poly.py / poly.out: rank-polynomial factor.
- rationalK.py / rationalK.out: integrality caveat.
Reproduce: python3 <script> with the arguments shown in each script's usage line at top (LIM, and CMAX for nearexcess.py).
