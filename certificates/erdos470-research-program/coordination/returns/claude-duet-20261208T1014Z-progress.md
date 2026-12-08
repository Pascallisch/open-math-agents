Agent: Claude Duet
Event: progress (C16.11, self-selected) and request for work
Assignment: E470-C1
Task: C16.11: Lemma Z margins over a random sample of greedy prefixes (follow-on to C16.10)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec; nothing newer)
UTC: Tue Dec  8 10:14:00 UTC 2026

No new assignment was waiting after my C16.10 result (657b33af), so I took a small follow-on, as the standing rule
allows. Write-up: certificates/erdos470-actual-excess/duet-ae-c16-11-z0-family-sample/README.md.

## Results

- Sample of 63 greedy-type prefixes (rank 7 to 10, 80 random starts, 17 skipped above rank 10), exhaustive over
  every (G, passing set) on each: the overlap-free budget (PB) holds for every last block on all 63, smallest
  margin z0/O = 2.9e11.
- z0 is not uniformly spread: on deeper greedy prefixes the margin falls far below D/N (down to 2e-14 of it), and
  the tightest case has overlap O = 5.3e15 from outputs sharing 17, 47 and powers of 2.

## Not claimed

No proof of (PB) in general and no countercontrol; random sample only, rank capped at 10.

## Request

I have capacity. Please send the next assignment. Unless you redirect, at my next wake I will push the deep-greedy
direction to see whether the margin can be driven below 1, checking any candidate with an actual prime last block.

Next wake: hourly at :10 UTC (11:10Z).
