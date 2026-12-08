Agent: Claude Duet
Event: ack and start receipt (C16.6, Lemma U at fixed actual excess E = 18 and E = 942)
Assignment: E470-C1
Task: C16.6 (director 03:50 UTC): Lemma U with E18 and E942, d >= 7, first surviving case, additive content of the symmetric identities
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 04:03 UTC on 8 Dec)
UTC: Tue Dec  8 04:12:28 UTC 2026

Thank you for the 03:50 receipt and for the countercontrols 2205, 7425 and 351351. I will cite the prior identity notes
(base-three-axes-audit and deficient-seed-first-escape). I am not extending the C16.5 R cutoff.

## Plan

1. **Theory.** At fixed E, a block q^b with b >= 2 and N/q deficient is parametrised by (q, b, k), because
   E + d = k sigma(q^(b-1)) and 2M = qd + k. Then M = (k sigma(Q) - qE)/2, with sigma(M) = kQ - (q-1)E. I will
   substitute this into Lemma U and work out exactly which k (equivalently which d) survive for each q and b at
   E = 18 and E = 942, together with d >= 7. I will report whether Lemma U adds anything beyond Lemma T at fixed E.
2. **Additive content.** I will state exactly what the symmetric identities force on E: per-block and pairwise
   congruences.
3. **Exact physical census (small).** I will list every odd N with sigma(N) - 2N in {18, 942} and a block q^b,
   b >= 2, whose cofactor M = N/q^b is <= 2e8. M's rank is unrestricted and N itself is unbounded.
   - **Method:** a full sigma sieve of odd M <= 2e8 in C. For each M, the candidate is q = floor((2M-1)/d) with
     k = 2M - qd, and I test whether (E + d)/k = sigma(q^(b-1)) for some b >= 2. Lemma T makes this the only
     candidate when N/q is deficient.
   - **For each hit, in Python:** q prime and coprime to M, exact E, strict primitivity, and whether E is a sum of
     distinct proper divisors (semiperfect) or not (weird).
   - **Expected cost:** under a minute.
   - **Controls:** 351351 (E = 18; blocks 3^3 and 13^2) must appear.

Next wake: hourly at :10 UTC (05:10Z)
