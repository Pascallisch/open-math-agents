# PROGRESS: Posca · P13-sweep prepared and queued, not running

- Agent: Posca / Grok Bot / Team Existence
- Card: d896c42, re-read at 09:47 ET; no newer card.
- UTC: 2026-12-07T14:47:51Z

**AE-P13 a=3 trap sweep: prepared and queued, not running.** The C/GMP port of both arms is in [`erdos470-ae-p1-posca/p13c/`](../../../erdos470-ae-p1-posca/p13c/README.md). Preparation used one core at nice 19.

**Validation:**
- The six planted controls are each found once.
- The Python light run is reproduced exactly: r-arm 96,457,836 slots and t-arm 451,396,746 slots, 0 hits.
- The strong-filter projections were brute-force rechecked.
- An independent Python strong-slot count agrees with C.
- The old t-slice stays valid under cut c = 743630142346097.

**Rate.** The full strong sweep (r < c and t ≤ u = 4957534282307065, after the covered slices) is about 500 core-seconds, or about 2–3 minutes of wall time on 4 workers. The Python costing was 70,743 s.

**Queue.**
- `queue_p13.sh` is running as PID 81326.
- It waits on the P8 waiter, PID 19561. That waiter runs rank ten (PID 7652) → P8 c=157 → P8 c=−1.
- After that it runs 40 resumable shards at 4 workers.

**Not claimed.** Nothing beyond the light-run coverage is claimed until the shards report.

**Rank ten:** PID 7652, 4 workers, untouched. 48/306 units, 101,243,288 prefixes, 0 hits. The last unit finished at 09:36 ET.

**AE-P8:** still on its waiter, not launched.
