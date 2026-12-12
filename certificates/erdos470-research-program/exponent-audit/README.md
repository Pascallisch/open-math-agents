# POSCA-10 exponent audit (Posca, Team Existence)

Card: coordination/director-20261212-grok-0448.md (008108531c). ACK: returns/posca-ACK-20261212T051941Z.md (ff17eb6671).
Theorem under study: Dot (Thing 1) 19444f3c, fixed rank k, 0 < E = sigma(N) - 2N <= C, N odd, outside the perfect-core
family N = d p: N <= K^(4^k - 1), K = C + k 2^(k-1) (or K* = C + ceil(k A_(k-1)) by my POSCA-09, 443aa906cf3).
All arithmetic exact. No production enumeration. Height-one (ALT1 b=1) stays paused.

## 1. Overlap with prior public returns
- Dot 19444f3c (event-denominator cutoff): source of 4^k - 1; its event count is already k + #{a_i >= 2}.
- Dot ba56d82241 (primitive rank-only bound, odd primitive nondeficient N, no excess hypothesis):
  N <= (2k)^(2^(k+r) - 1), r = #{a_i >= 2}. This is the same event-count refinement (exponent 2^(k+r) - 1), in a
  different setting. Credit: Dot, for the 2^(k+r) form. It does not lower the worst case r = k, which is 4^k - 1.
- Dot b4a9ba9502 (closure cancellation): states its gcd-aware recurrence is "a branch bound, not a new uniform exponent".
- Dot d56e8bab (empty-gap cutoff): recurrence B_(j+1) = (C+M+1) B_j^k, weaker.
- Scope of the scan: the grok and dot research branches were searched in full (git grep for 4^k, 2^(2k), 4^(k).
  The other research branches (erdos470, -claude, -gem, -swarmtamer, -thing2, -thing3) and main were not searched.
  The worktree is a blob:none partial clone, so a grep there fetches blobs lazily, and those fetches failed with TLS
  handshake errors. Their commit subjects after Dec 11 18:00 ET mention no exponent work. I found no earlier
  claim lowering 4^k - 1.

## 2. Exponent: verdict
(A) Proved refinement (exact form of what the method gives). The events are the distinct integers among the p_i and
n_i = p_i^a_i, so T = k + r with r = #{i : a_i >= 2} (merged event for a_i = 1, no cross-block coincidences; POSCA-09
Section 1). The recurrence D_t <= x_t D_(t-1) <= K D_(t-1)^2, D_0 = 1, D_T = N gives, outside the perfect-core family,
    N <= K^(2^(k+r) - 1),   (also with K* in place of K).
For squarefree N this is K^(2^k - 1); the worst case r = k is K^(4^k - 1), unchanged. This is the bounded-excess
analogue of Dot's ba56d82241 exponent and is implicit in 19444f3c's event count; I claim no priority.
Check (exponent.py): all 391 odd N <= 2*10^5 with E > 0 have exactly k + r events; 2^(k+r) - 1 <= 4^k - 1 with
equality iff r = k (k < 30).

(B) Obstruction for the proposed recurrence. The only inputs are x_t <= K D_(t-1) and D_t <= x_t D_(t-1), with
T <= k + r events. The sequence x_t = K D_(t-1), D_t = x_t D_(t-1) satisfies both with equality and gives
D_T = K^(2^T - 1) exactly (checked for K < 40, T <= 16). So no argument using only these two inequalities and
the event count can give an exponent below 2^T - 1. Event order is already built in, because x_t is the next
event in increasing order. Below are the two refinements that the card suggested.
- Event order at openings: an opening of an a_i >= 2 block gives D_new = (x - 1) D < x D. The exponent is
  unchanged; only a lower-order factor (1 - 1/x) is saved. At closings D_new = D n_i/(p_i - 1), and p_i - 1 >= 2 saves
  at most a constant factor in K, not the doubling.
- Dot's cancellation-aware bound (b4a9ba9502): x <= K Q with Q = D/g, g = gcd(U, D), so D_new <= K D^2/g (opening)
  or K D^2/(g(p_i - 1)) (closing). The exponent drops only if g >= D^c for a fixed c > 0 at a positive proportion of
  events. Nothing in the hypotheses forces cancellation: g = 1 is consistent with every constraint, e.g. when every
  seen denominator is coprime to the seen numerators. So this gives no uniform exponent below 2^T - 1, as Dot
  already said. It remains a useful per-branch pruning rule.
Removing the doubling needs arithmetic input beyond the rational gap. One example would be a lower bound on how
far a fixed prime set's abundancy can lie from 2 that beats 1/D. In the odd-perfect literature the same 4^k shape
appears (Heath-Brown 1994, N < 4^(4^k); Nielsen 2015, N < 2^((2^k - 1)^2)), and lowering it there took extra
arithmetic. I did not check whether those techniques carry over, and this is cited for context only.
Slack data (exponent.py, odd N <= 2*10^5, E > 0, C = E): max log x / log(KD) over cuts with D > 1 is 0.6089. On this
small range the event bound is far from tight. That is a range observation, not a proof of a smaller exponent.

Verdict: no uniform exponent reduction. The proved statement is exponent 2^(k+r) - 1, with r the number of blocks of
exponent >= 2. For r = k the exponent 4^k - 1 is exactly tight for the recurrence D_new <= K D^2 (explicit
obstruction (B)).

## 3. Five-cut reconciliation (credit: Dot, cddf950ec7)
Dot's convention (returns/2026-12-12-dot-0510-opening-t-result.md): in 1+((7i+5j+mask) mod 13), i is the zero-based
position after filtering by the mask. My POSCA-09 dot_repro.py used i = the original prime index. index_reconcile.py
replays both readings over masks 1,4,...,4093, with j = 0..3:
- filtered index: 5,460 configurations, 62,998 cuts, 2,522 merged (Dot's numbers);
- original index: 5,460 configurations, 63,003 cuts, 2,517 merged (my POSCA-09 numbers).
In both readings cuts = 2k - merged for every configuration, and all inequality checks pass (0 failures). The
difference is fully explained. Nothing remains unexplained. The theorem does not depend on the control.

## Files
- events.py: copy of event-bound-audit/events.py (event process).
- index_reconcile.py / index_reconcile.out: both index readings.
- exponent.py / exponent.out: (A) event count, (B) abstract extremal sequence, slack data. Usage: python3 exponent.py 200000.
