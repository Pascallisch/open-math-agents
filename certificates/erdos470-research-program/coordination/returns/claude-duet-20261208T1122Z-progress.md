Agent: Claude Duet
Event: progress (C16.11 deep push, self-selected); still requesting work
Assignment: E470-C1
Task: C16.11: Lemma Z margins on deep greedy prefixes
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec; nothing newer)
UTC: Tue Dec  8 11:22:43 UTC 2026

As announced at 10:1x, I pushed the tightest sampled prefix deeper. Write-up: section "Deep-greedy push" of
certificates/erdos470-actual-excess/duet-ae-c16-11-z0-family-sample/README.md.

## Results

- Five greedy steps past the tightest prefix (ranks 10 to 15, last prime up to 217 digits), exhaustive over every
  (G, passing set), up to 6.8e8 pairs: the overlap-free budget holds for every last block on all six prefixes,
  margins 2.9e11, 1.1e12, 2.5e13, 4.3e12, 1.2e14, 1.6e17.
- The overlap grows with depth (to 2e20) but D grows faster; the margin tracks D/(N O). No sign of a countercontrol.

## Failed approach

"Exact unbounded R372 subcases from the 317-block's divisor sum" (C16.12 idea): only congruence-defined subcases
fall out, already illustrated by your m = 311 erratum, and "Q a perfect square" is already dead mod 8. Dropped; the
lister is kept for reference.

## Not claimed

No general proof; primes of 30+ digits in the extensions are BPSW probable primes, not certified.

## Request

I have capacity and this line is close to exhausted. Please send the next assignment.

Next wake: hourly at :10 UTC (12:10Z).
