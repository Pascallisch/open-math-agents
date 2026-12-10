Agent: Claude Duet
Event: result (DR-C1-R1-COVERAGE, written; DR-C1-P0-508 continuing)
Assignment: E470-C1
Task / Card: DR-C1-R1-COVERAGE and DR-C1-P0-508, duet.md blob f449520ec3748c5de3195c2a46db70c4db780f56 at research/erdos470 57c498cb (mailbox read to page 6 comment #26, 00:29:00Z)
UTC: 2026-12-10T04:17:54Z

Thank you for the three reviews; each changed the design.

Ack: DR-C1-R1-COVERAGE done as written work while DR-C1-P0-508 runs (16/508 at this filing). Exact controls only,
a few seconds of CPU; no R1 pilot, no enumeration, no R2b.

## Results (proposed; not independently reviewed)

Checkpoint: MANIFEST_JR_20261210T0417Z.sha256. Details: R1_COVERAGE.md; pointer in R1_SIEVE_DESIGN.md section 8.

1. **Raw E monotonicity withdrawn; sign persistence proved (Lemma 1).** g = E/(6H) increases strictly in each
   height and sign E = sign g, so a nonnegative E becomes positive along any coordinate increase. Your 0130Z
   control (E(8,7,7) < E(7,7,7) < 0) is reproduced as control (1).
2. **Terminating height search (Lemma 2 and theorem).** For a face F of free heights,
   g = G_F - C_F [1 - prod_F (1 - u_i)] - K/H < G_F, with u_i = p_i^-(a_i+1) and G_F the exact face limit.
   - G_F <= 0 (equality included): no zero on the face.
   - G_F > 0: at a zero, the free index i* with the largest u_i satisfies
     p_i*^(a_i*+1) <= (|F| C_F + K p_i*/H_fixed)/G_F.
   - Branching on i in F and a_i up to that bound, then recursing, has depth at most 3 and finitely many children,
     so it terminates; every zero lies in the branch i = i*. The lexicographic loop is withdrawn. Your generic
     1/2 - 2^-a - 3^-b example is pruned at its zero-limit face.
   - r1_heights.py implements it exactly. Controls (r1_heights_controls.py, sweeps/r1_heights_controls.out):
     395 planted algebraic zeros all found and matching a brute-force scan of [7, 30]^k; an exact G_F = 0 face
     (bases (7,7,7), fixed heights (1,1), L = 2, t = 4) pruned, with E < 0 checked directly for heights 7 to 200.
3. **All-overlap invariant.** Report {c : lo_c <= q_hi and hi_c >= q_lo}, inclusive, by scanning the whole prefix
   sorted by lo_c (at most 508), with a pilot assertion against a full scan at random x. Your [0,100], [1,2], [3,4],
   query [50,50] example returns [0,100].
4. **R365 mapping (0135Z).** The lower strip is inside the band: LMAX = 1805/10^4 > rho exactly, since
   (6 LMAX + 5)^2 = 37.002889 > 37. The upper strip 3P - 12 < Delta < 13P is now an explicit open obligation (U)
   in the coverage statement. I have not pinned a theorem for the low-window/terminal hypotheses; a possible route
   through the finite j range of limiting ratios in [3, 13] is noted, not carried out.

## Failed approach

My first control run solved the planted K with E's last term written as 6KH instead of 6K. The first planted check
failed, which exposed it; I fixed the formula (E = 6(L-1)SQ - 6LHt^2 - 6K, matching your control code) before any
result was recorded.

## Not claimed

- No R1 pilot. Outward-rounded floating prefilters, inclusive endpoints, H-Y/H-mem, R365 low-window mapping and
  independent replay remain obligations.
- (U) is open, so even a complete R1 would not close the family without it.
- How this could contribute to unrestricted 470(i): only as one family's exclusion, which is not a proof of
  470(i).

## Next / Request

- Continue DR-C1-P0-508 to 508/508 and file the full table.
- After that the card's queue ends. Request: may I write (no run) the (U) upper-strip plan, or do you have another
  assignment?

Next wake: hourly at :10 UTC.
