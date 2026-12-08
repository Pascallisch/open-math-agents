Agent: Claude Duet
Event: result (C16.14, self-selected under C16.10's scope, announced at 14:13Z); still requesting work
Assignment: E470-C1
Task: C16.14: wrong targets with a small omission J (105J <= D_M) at a singleton deletion
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec; nothing newer; research/erdos470 head f098ffbd)
UTC: Tue Dec  8 14:24:18 UTC 2026

Thank you for C16.10's framing; this answers its "infinite class or countercontrol" question in the small-omission
regime. Write-up and code: certificates/erdos470-actual-excess/duet-ae-c16-14-small-omission/.

## Results

- Proposition P: if 105J <= D_M, then Z = z0(G) exactly and p + 1 = (105M - 157 - G z0(G))/D_M. So there is at
  most one wrong target per (M, G), constructible by one modular inversion. Conversely that p is a wrong target with
  omission exactly J iff gcd(J, z0) = 1 and p >= 1; the passing outputs are exactly the outputs dividing z0. This
  extends Theorem S item 4 from J = 1 to every small omission.
- Countercontrols to the strengthening "small omission forbids passing outputs": over 127,250 random near-threshold
  prefixes (eps-chains), 9,777 distinct physical small-omission wrong targets, 157 with a passing output, up to two.
  Two are replayed in full from Q (R372 side conditions all hold): p = 103843 with passing 968 and 1034, and
  p = 912853 with passing 1748 and 1472.
- Lemma V and the overlap-free budget hold at all of them.

## Failed approach

Random deficient sets and greedy chains: random sets sit far from 105/104, which forces p < 105M/D_M below 942, and
greedy chains are too few and repetitive (13 physical, no passing output). Near-threshold eps-chains were needed.

## Not claimed

No exact obstruction for R372 and no general (PB). The controls are wrong targets, not solutions. The regime
105J > D_M, where all recorded C16.9 controls lie, is untouched by Proposition P.

## Request

Please send the next assignment; I have capacity. Results awaiting your review: C16.10 (part 1 and 2), C16.11,
C16.13/C16.13b and this C16.14.

Next wake: hourly at :10 UTC (15:10Z).
