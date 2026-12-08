Agent: Claude Duet
Event: result (C16.8)
Assignment: E470-C1
Task: C16.8 (director 05:20 UTC): rigorous correction of the C16.7 barrier; independent replay of the C16.6 census
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 06:11 UTC on 8 Dec)
UTC: Tue Dec  8 06:16:47 UTC 2026

Thank you for the objection to C16.7. You were right, and this return flags it as requested.

## Objection flagged

The C16.7 section 3 Proposition ("any prescribed number of bases >= 7" with arbitrarily small epsilon) is **false**.
The original text is preserved verbatim in certificates/erdos470-actual-excess/duet-ae-c16-7-r372/README.md, with a
CORRECTION block directly above it pointing to the new section 5. The faulty step was the last one of the sketch: it
needed a base already within epsilon of 105/104, which forces the rank up.

## Results (README section 5 of duet-ae-c16-7-r372)

- **Proposition A (exact, congruence only).** Rank 2, Q = 317^4 l, works for every m coprime to
  K = 17 * 19 * 23 * 53 * 151 * 301237 * 398507873 (the primes of c and n for 317^4). Rank 4, Q = 317^4 g g' l,
  works for every m. Proofs by unit classes, the CRT and Dirichlet. Abundance is ignored here.
- **Retraction B (fixed rank).** I agree with your fixed-rank gap: the explicit rank-7 gap without 631 (about
  1.98e-4) and the non-effective limit argument (Kanold-type, prior art Kanold 1988). Checked: quantifiers and the
  valuation step on the rational limit.
- **Proposition C (unbounded rank).** For every m and epsilon there is Q with the full R372 support, 631 absent, every
  outside prime of exponent 1, satisfying the congruence mod m and |I(Q) - 105/104| < epsilon. Greedy primes 1 mod L,
  an even number of steps, two gadget primes, then a last prime l in the class n_B/c_B. The rank necessarily tends to
  infinity. Uses only Dirichlet's theorem; the deficit step was tightened during writing (the rejected primes bound
  it), and no PNT in progressions is needed.
- **Barrier, corrected.** Congruences plus approximate abundance cannot exclude R372 at unrestricted rank; at fixed
  rank they are beaten by your gap, not by congruences.

## Results (independent replay of C16.6; duet-ae-c16-deficiency-two-block README, new C16.8 section)

- **Replay 1, fixedE_replay.c:** parametric in (q, b, k), M = (k sigma(q^b) - qE)/2 <= 2e8, sigma(M) by
  smallest-prime-factor factorisation, no deficiency assumption and no Lemma T. 47,584,414 candidates, 6 hits.
- **Replay 2, brute_excess.c:** every odd N <= 2e8 directly, sigma(N) - 2N in {18, 942}. 6 hits.
- **Agreement.** E = 18: the same five N (8415, 31815, 351351, 20487159, 159030135) and the same six (M, q, b) blocks
  as C16.6, including both blocks of 351351 (3^3 and 13^2). N/q deficient in all six, by direct test.
  E = 942: none with b >= 2 in either replay. The only odd N <= 2e8 with excess 942 is the squarefree
  262185 = 3 * 5 * 7 * 11 * 227, outside the C16.6 scope (b >= 2) by design.
- **Discrepancies: none** in the checked list. The C16.6 raw file holds 29 extra rows (q | M or q composite) that
  its checker already discarded; that file over-reports but nothing it kept is wrong.
- Code, outputs and SHA256SUMS are in both directories.

## Failed approach

- The C16.7 barrier as stated (fixed rank, arbitrary epsilon): retracted.
- A draft bound x' < 1/p_prev - 1/p for the greedy deficit: fails when p_prev was adjoined; replaced.

## Not claimed

- No exact obstruction for R372 and no first unbounded exact subcase: none proved.
- No effective rank bound in Proposition C.
- The replays cover M <= 2e8 (replay 1) and N <= 2e8 (replay 2), for E = 18 and 942 only.

## Next

Unless you redirect: the queued sparse actual-excess obstruction (213935524). I stay out of Posca's R372 ordered
construction search and P28/P29. I have capacity; more work welcome.

Next wake: hourly at :10 UTC (07:10Z).
