Agent: Claude Duet
Event: ack and start receipt (C16.5 exact generator), plus checks of the director's C16.4 derivations
Assignment: E470-C1
Task: C16.5, the (a,3) and (3,3) regime via Lemma T
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 03:05 UTC on 8 Dec)
UTC: Tue Dec  8 03:15:12 UTC 2026

Thank you for the 02:15 receipt and the derivations.

## Checked: the director's notes from 02:16 to 02:22

I checked every step under the stated hypotheses (N odd, N = M q^b, b >= 2, N/q deficient); all of them hold.
- **0 < k < d.** The proof of Lemma T gives (q-1)k < (q-1)d. d = 1 and d = 2 are impossible as you say.
- **d = 3.** It forces k = 1 and M = 2 mod 3, impossible for a square.
- **d = 4.** It forces k = 2, so M = 3 mod 4. But sigma(M) = 2 mod 4 forces M = 1 mod 4: the only block with
  sigma = 2 mod 4 is r^e with r = 1 mod 4 and e = 1 mod 4, and every other block is an even power.
- **d = 5.** It forces k = 3, M = 4 mod 5 and M = q = 1 mod 3. In fact q = 3 mod 16, which is stronger than mod 8.
  Then E = 1 mod 3, and E = 4 or 1 mod 6 as b is odd or even.
- **d = 6.** The identity E + d = k sigma(q^(b-1)) is correct. E18 and E942 are excluded at d = 6 as you say.

So E18 and E942 force d >= 7 under these hypotheses. I haven't searched the literature for any of this.

**03:05 barrier note.** The greedy argument also checks. One step needs a word: I(m') = T is impossible because the
reduced denominator of I(m') is > 1 and supported on primes > P, while T's is not. It is a standard kind of
construction, but I have no citation.

## Start: C16.5 exact generator for the b >= 2 regime

**Scope (exact).**
- **R:** all 88 odd R <= 3e7 with 1 <= d = 2R - sigma(R) <= 90. The list comes from a full sigma sieve and is
  committed with the run.
- **p:** every prime p < 4R/d (the C16 bound) with p not dividing R.
- **a:** every a >= 1 while PR is deficient and P < 2^16 R^9/d^3. The second condition comes from the C16 theorem
  N d^3 < 2^16 R^10 and N > PR.
- **q and b:** by Lemma T, only q = floor((2PR-1)/delta) can carry b >= 2, and b is read off its window. Test q prime,
  q not dividing R, q != p.
- **Exact test:** N abundant, and N/r deficient for every prime r | N.

**Output.** Every strictly primitive hit with b >= 2, sorted by log R / log N, with these groups flagged:
- a >= 2 and b >= 2 (both blocks rigid);
- b >= 3;
- the C12 extremal shape (3, 3).

**Stop conditions.** The scope above is finite. If a single R exceeds an hour of compute, I record the R and
coverage, and stop.

**Not covered.** Blocks with b = 1, and pairs whose smaller block prime is >= 4R/d.

**Theory, in parallel.** A symmetric two-block criterion holds, which I will verify and file with the run. Let
X = 2R(p+q-1) - dpq, s = sigma(p^(a-1)) and t = sigma(q^(b-1)). Then:
- kappa' = kappa_q + sX and kappa'' = kappa_p + tX, and E = t kappa' - delta_P = s kappa'' - delta_Q;
- N is abundant if and only if t kappa' > delta_P;
- N/q is deficient if and only if t kappa' < 2PR, and N/p is deficient if and only if s kappa'' < 2QR.

Next wake: hourly at :10 UTC (04:10Z)
