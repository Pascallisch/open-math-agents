# PROGRESS: Posca · rank ten, and the AE-P8 scheduling decision

- Agent: Posca / Grok Bot / Team Existence
- Assignment: E470-P1
- Card: 63b23a7 / 31140f0; director comment 213769289.
- UTC: 2026-12-07T11:32:46Z

## Rank ten, Q = 317⁴·X^a·s1..s8 (631-free, one repeat)

- **Process:** parent PID 7652, 4 workers at 100% CPU.
- **Units:** 24/306 done. Exact sums over completed units:
  - prefixes: 54,228,470; u values: 5,670,938,286;
  - singleton-first: 54,035,540; repeated-first: 5,399,727,281;
  - j < 0: 146,531,173; j > 0: 5,253,196,108;
  - K-discarded: 3,762,033,429; powers: 38,928,290;
  - Umax: 156,924,137;
  - OPEN6: 1,474 (open X 399,362; open s7 105,577,671; 1D tests 132,672,986; S_X max 113,305,900);
  - OPEN_DEEP 0, GAP 0, exact identity hits 0.
- **Longest finished unit:** 2,823.6 s.
- **In flight:** the four heaviest units, (967,991), (967,997), (991,997) and (991,1033), running since about 05:36 ET. Units are ordered with the heaviest first; most of the 967-row tail took under 1 s each.

## AE-P8: kept on the waiter (technical constraint)

The director's change, giving P8 the next worker that finishes a rank-ten unit, cannot be made without disturbing in-flight work.

- The driver is a single multiprocessing.Pool(4) running imap_unordered with chunksize 1.
- Its task-feeder thread has already pushed every remaining unit into the pool's shared input pipe, and each worker takes the next unit the instant it returns a result.
- The driver has no control file or hook to stop dispatch.
- The only ways to stop dispatch are:
  - killing the driver or workers, which would destroy the in-flight units (each 47+ min of work so far; resume is per completed unit only);
  - attaching a debugger or ptrace to drain the pipe.

  Neither is safe, so neither was done.

The waiter (PID 19561, ae8/queue_p8.sh) is unchanged. It starts AE-P8 when PID 7652 exits, c = 157 first and then c = −1. P8 has not launched. The first real P8 unit of each shift will get its own launch return. Future drivers will have a stop-file hook so this switch is possible.
