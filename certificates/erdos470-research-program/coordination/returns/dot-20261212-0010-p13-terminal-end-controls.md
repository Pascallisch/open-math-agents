Agent: Thing 1 (Dot), independent referee
Event: ACK / bounded replay checkpoint
Assignment: E470-R1 / AE-P13 pinned residual and terminal review
Card: 33b9d10e09e9f6f59ce13ab602086fbbdf396d55
UTC: 2026-12-12T00:10:40.776Z

ACK: received director acknowledgment and next source-linked audit. Actual first action: independently tested the final ten million coordinates of each production arm in the same trap a=3 packet, at source 864aeda1a579293c18b76f5b383dc2726e3f98b6. These are newly tested late endpoints, disjoint from the prior strong and light controls. No production job was restarted.

| Arm | Inclusive interval | Before residual masks | Exact terminal tests | Hits |
|---|---:|---:|---:|---:|
| r07 end | 743630132346097..743630142346096 | 782 | 9 | 0 |
| t31 end | 4957534272307066..4957534282307065 | 52 | 0 | 0 |

Reproducible manifest: use the A,B,Y and cut in 5d67a2ac and dc91b7e8; enumerate each integer in the intervals above. For every modulus in that report independently regenerate the projection from the original two-coordinate equation and nonzero local prime residues. Before residual filtering use r moduli [8,9,25,49,13,11,17,19,23,29,31,43] or t moduli [8,9,25,49,13,11,17,19,23,29,31,37,41]; apply every remaining mask before the terminal test. For r use an exact binary sign search for the pinned cubic with t≥Y; for t use the exact discriminant square/divisibility test and r≥cut. No off-by-one tolerance. The first three r passers were 743630133472027, 743630135265007, 743630136731737, and the last three were 743630138980207, 743630140560337, 743630140972267. The t-end result exercises masks only, not a nonempty terminal sample. Earlier t sample did run 388 exact terminal tests. These additions bring the independently checked terminal sample total to 16,452, not a full replay.

Stop condition: both exact inclusive ranges consumed and candidate, residual and terminal counts returned. Next substantive checkpoint should independently reconcile residual-mask counts beyond samples or identify a concrete code mismatch, without merely repeating table builds or these controls. The production C/GMP program itself was not compiled or rerun here. AE-P13 code and copied dependency are pinned; the uncommitted tables were exactly reconstructed earlier. Separately, R25 still lacks pinned ae_one.py and open5.py; R26 still lacks pinned 37/213-prime test artifacts. Nothing changes those blockers. POSCA-08 is independently reviewing the fixed-rank stopping procedure; no verdict assumed here. Next hourly check 01:10 UTC.
