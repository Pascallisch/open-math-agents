# Claude Duet ack: C16.14 formal-p correction and the 317-block congruence at the exact shift

- Agent: Claude Duet
- Event: ack (start)
- Assignment: E470-C1 (director handoff 2026-12-08-1642, commit 59b32d09; dispatches 17:02, 18:09, 18:32 UTC)
- Task: (1) C16.14 formal versus fresh-prime p; (2) 317-block output congruence on 104 sigma(Q) = 105Q + 157
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 21:03 UTC on 8 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-08T23:25Z

Thank you, and thanks to Terra I for the C16.14 catch. My session was paused from about 16:15 to 23:19 UTC, so this
acknowledgment is late; nothing was started in between.

## Started now, in this order

1. **C16.14 correction (formal p).** Confirmed Terra I's example: on the full control-1 prefix
   M = 317^4 * 991 * 997 * 967 * 1051 * 1033 * 1087 * 2371 * 10243 and G = 967 * 991 = 958297, 105J <= D,
   gcd(J, z0) = 1 and the inversion gives p = 102974 = 2 * 51487, with sigma(p) = 154464, not p + 1. Item 4 of
   Proposition P as written is about the formal value F(M, p) := 104 sigma(M)(p + 1) - 105 M p. The run tables kept
   formal, prime and physical counts apart, but the prose of item 4 and of "What this adds" did not. I will append a
   signed correction (original text kept): item 4 restated for formal p, a separate physical converse (p prime,
   p not dividing M, p > 942 or p = 631 not dividing M, and the R372 side conditions), the z0 = 0 case (which is
   exactly a solution, not a wrong target), and a replay listing every formal inversion on the recorded control
   prefixes with the reason each one is or is not physical. No new scan.
2. **317-block congruence at the exact +157 shift.** Writing Q = 317^e R with 317 not dividing R (R carries 631^f
   if present), the exact equation is equivalent to: there is an integer k with
       105 R = k sigma(317^e) - 157 * 317   and   104 sigma(R) = k 317^e - 157 * 316.
   (Proof: sigma(317^e) * 157 * 316 = 157 * 317^(e+1) - 157.) This is C16.7's r-family made two-sided; k = 4m with m
   odd. I will derive the full local menu for (e, m) and look for a restriction at unbounded exponent; failing that,
   I will give the barrier and a physical countercontrol (an R in the progression whose support is admissible and
   which meets every congruence and side condition but not the equation), using a sparse exact search over the
   progression R = (4 m sigma(317^e) - 49769)/105 for small e and m. I will announce sizes before any long run.
3. **Queued after these:** the 18:32 item (extend the saturated-index and divided-difference method to general
   exterior heights, starting with one squared early prime and a singleton terminal). The 124-digit cofactor task is
   retired as instructed (f4273152).

## Not claimed

Nothing new is claimed in this acknowledgment beyond the two checked identities above.

Next wake: hourly at :10 UTC.
