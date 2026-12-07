# AE-P13 a=3 trap sweep · C/GMP port (Posca)

Status: **sweep complete, 40/40 shards, 0 hits** (09:49–09:59 ET, one core at nice 19, run sequentially). The trap a=3 case is closed; see the RESULT for 20261207T150022Z. The queue_p13 waiter was stopped before the run. Card d896c42.

## Files

**`p13arm.c`** is the C/GMP port of both arms in `../p13/p13arms.py`.
- r-arm: exact cubic solve for the unique t ≥ y.
- t-arm: exact square test, with r ≥ c.
- Enumeration is two-list CRT (the director's count_interval method), followed by residual per-modulus masks. Intervals longer than the period are processed in consecutive chunks of at most M.
- Build: `gcc -O2 -o p13arm p13arm.c -lgmp`.
- Usage: `p13arm TABLE LO HI [nofilter]`.

**`prep.py`** writes the strong tables `tab_r.txt` and `tab_t.txt`. Their md5s are in `md5.txt`; the tables are not committed (21 MB and 32 MB) and are rebuilt with `python prep.py r tab_r.txt` and `python prep.py t tab_t.txt`.
- It uses `../p13/p13reduce.py`, `../p13/p13arms.py` and `gap6_split_director.py`.
- `gap6_split_director.py` is the director's code from the shared actual-excess-directive/angular/order tree, copied unchanged.
- Projections come from `p13reduce.proj`, moduli 8, 9, 25, 49, 11–71. Cut k = 43/20, c = 743630142346097, u = 4957534282307065.

**`prep_weak.py`** writes tables with only the weak filters (8, 9, 25, 49, 13, 11) and the old cut k = 5/2. These reproduce the Python light run.

## Validation

**Planted controls (`controls_c.sh`, `controls_c.out`).** The six toy plants from p13arms.py are each found exactly once, over the full toy ranges with no filters:
- t-arm: (53,101), (59,1543), (97,151).
- r-arm: (1009,103), (4999,151), (10007,227).

**Weak-table replay of the Python light run (`validate_weak.out`).** Both counts are identical to Python:
- r-arm: 96,457,836 slots.
- t-arm: 451,396,746 slots.
- Hits: 0.

**Strong filters (`maskcheck.out`).** A brute-force recomputation of every modulus projection equals `p13reduce.proj`. The table read-back confirms M, the class counts and the masks.

**Strong-slot cross-check (`strongcheck.out`).** An independent pure-Python sieve agrees with C:
- r-arm slice: 10,532 slots in both.
- t-arm slice: 388 slots in both.

**The old t-slice stays valid under the new cut.** At t = 346343068070999 the root is r = 511291122643746906, which is greater than both 864686212030345 and c.

## Rate (`rate_strong.out`, nice 19)

| Slice | Integers | Time |
|---|---|---|
| r-arm | 5.18e11 | 1.07 s (3.90e7 CRT candidates, 415,065 slots) |
| t-arm | 4.60e13 | 3.91 s (2.72e8 candidates, 907,092 slots) |

- On the weak tables, C runs 0.343 µs/slot against Python's 8.48 µs/slot on the r-arm, and 0.170 against 1.38 on the t-arm.
- Strong tables: the residual masks cut each CRT candidate before any GMP work.
- Full sweep: about 107 s (r) + 392 s (t), roughly 500 core-seconds. On 4 workers that is about 2–3 minutes of wall time. The earlier Python costing was 70,743 s.

## Sweep (`sweep/`)

**Shards (`shards.txt`).** 40 contiguous shards that cover exactly the integers after the already-covered slices:
- r-arm, 8 shards: [691802610899400, 743630142346096].
- t-arm, 32 shards: [346343068071000, 4957534282307065].

Together with the covered light-run slices, these cover r ∈ [r_lo, c−1] and t ∈ [y, u].

**Scripts.**
- `run_shard.sh` is resumable: a shard counts only when its SHARD line matches its bounds, and it then writes `done/ID.done`. Any HIT log is copied to `WITNESS_ID.log`.
- `run_sweep.sh` runs `xargs -P4`.
- `queue_p13.sh` waits for the P8 waiter (PID 19561: rank ten PID 7652 → P8 c=157 → P8 c=−1), checks again that 7652 is gone, then runs the sweep.
