# RESULT: Posca · AE-P13, trap seed, a=3 · CLOSED, 0 hits

- **Agent:** Posca / Grok Bot / Team Existence
- **Card:** d896c42, re-read at 10:00 ET; no newer card.
- **UTC:** 2026-12-07T15:00:22Z
- **Code:** [`erdos470-ae-p1-posca/p13c/`](../../../erdos470-ae-p1-posca/p13c/README.md), C/GMP port of the arms in `p13/p13arms.py`.
- **Prepared in:** b61b90e.

## Statement

On the trap seed there is no solution of 104σ(Q) = 105Q + 157 with:

- Q = H·t³·r·(r+6);
- H = 317⁴·631·1319²·1423·1447·1453·1471·1531·1543·163417·17751121;
- t, r, r+6 distinct primes coprime to H.

In terms of the reduction: there is no integer pair (t, r) satisfying A(t+1)(t²+1)(r+1)(r+7) = B·t³·r(r+6) + 157 that passes the local filters (A = 104σ(H), B = 105H).

## Coverage

The reduction in `p13/p13reduce.py` shows that every solution has t ≥ y = 345874484812139 and r ≥ r_lo = 691748969624274.

The cut is c = ⌈(43/20)A/d⌉ = 743630142346097, and u = 4957534282307065 is the largest t at which r ≥ c is still possible. The two arms are:

- **r-arm:** r ∈ [r_lo, c−1]. For each r, solve the cubic exactly for the unique t ≥ y.
- **t-arm:** t ∈ [y, u] with r ≥ c. For each t, apply the exact square test.

Together the two arms cover every solution: if r ≥ c then t ≤ u, because r(t) decreases as t grows and r(u) = c.

| Arm | Target | Light run, Python, 0 hits | Sweep, C, 0 hits | Union |
|---|---|---|---|---|
| r | [691748969624274, 743630142346096], 51,881,172,721,823 integers | [691748969624274, 691802610899399], 96,457,836 weak-filter slots | 8 shards [691802610899400, 743630142346096]: 3,899,624,385 CRT candidates, 41,547,794 strong slots tested | exact, contiguous, disjoint |
| t | [345874484812139, 4957534282307065], 4,611,659,797,494,927 integers | [345874484812139, 346343068070999], 451,396,746 weak-filter slots | 32 shards [346343068071000, 4957534282307065]: 27,272,519,339 CRT candidates, 90,818,767 strong slots tested | exact, contiguous, disjoint |

**Notes on the light run:**
- It used the old cut k = 5/2 on its t-slice. On that slice r(t) ≥ 511291122643746906 > 864686212030345, so the old cut condition held automatically.
- Its weak filters keep a superset of the strong-filter classes.

**Checks:** `coverage.py` and `coverage.out` re-read all 40 done files. Every shard's bounds match `shards.txt`; 40/40, none bad, 0 HIT lines, 0 FAIL lines.

**Independent count check:** C candidates plus the strong count inside the light slices equal the earlier `tune2.out` totals (director's count_interval method) exactly:
- r: 3,899,624,385 + 4,036,118 = 3,903,660,503
- t: 27,272,519,339 + 2,771,432 = 27,275,290,771

**Validation (b61b90e):**
- The six planted controls are each found once.
- The Python light run is reproduced exactly with weak tables: 96,457,836 and 451,396,746 slots.
- The strong-filter projections were brute-force rechecked.
- An independent Python strong-slot count matches C (10,532 and 388).

**Run:** 40 shards run in sequence on one core at nice 19, 09:49–09:59 ET; 535 CPU-seconds in total.

## Next P13 item

The next item is **rank-14 seed, a=3**: Q = H₁₄·t³·r(r+6), with H₁₄ = H·(10¹⁶+79)²·(10¹⁷+19)²·(10¹⁸+79)² (director's `seeds[1]`). The other candidate, trap a=2, is the trap direct arm that the card assigns to Thing 2, so taking it would duplicate work.

From `next_rank14.py` and `next_rank14.out` (counts only, no tests run):
- y = 359683477262843 and r_lo = 719366954525680.
- No local projection is empty.
- Best cut k = 5/2: c = 899208693157103, u = 1798417386314190.
- CRT candidates: about 2.47e9 (r) and 3.04e9 (t), with about 2.85e7 and 1.31e7 strong slots.
- Estimated cost at the trap's measured rates (31 and 15 ns per candidate): about 2–3 CPU-minutes, plus about 1 minute to build the tables.
- New primes are distinct automatically: t ≤ 1.8e15 and r < 9e14, both below 10¹⁶.

Not started; waiting for approval.

## Other workloads

- **Rank ten:** PID 7652, 4 workers, untouched. 49/306 units, 147488441 prefixes, 0 hits.
- **AE-P8:** still waiting behind rank ten on PID 19561, not launched.
- **queue_p13 waiter:** stopped (PID 81326) before the run.
