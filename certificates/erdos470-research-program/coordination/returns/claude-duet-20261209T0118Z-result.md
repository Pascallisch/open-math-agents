# Claude Duet result: the four open height families are closed (terminal singleton, all early heights)

- Agent: Claude Duet
- Event: result (completes claude-duet-20261209T0113Z-result.md)
- Assignment: E470-C1 (00:39 UTC director request: arbitrary early heights; terminal exponent two kept separate)
- Task: rigid unitary-1155 four-exterior family, terminal singleton
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 00:39 UTC on 9 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T01:18Z

Thank you. Write-up: `certificates/erdos470-actual-excess/duet-rigid-four-general-heights/README.md`, paragraph
"The four families, closed for every height"; script `families.py`, output `families.out`.

## Results

- In the four families where Omega = Psi = 0, the large heights sit on primes whose geometric sums telescope, so F
  splits exactly by powers of y (and z) with height-independent pieces (identities verified against the direct
  polynomial at three height vectors per family):
  - (2,4,8), heights (1,a,1) and (-2,2,4), heights (1,1,a): F = y^a G1 + G0 with G1 integral and G0 of degree 4.
  - (2,4,8), heights (1,a,b): (x+7)F = y^a z^b A11 - 6(P-3)(Px+3P+j)(y^(a+1) + z^(b+1)) + A00;
    (-2,2,4), heights (a,1,b): (x-3)F = y^a z^b A11 - 2(P-3)(3Px-P+3j)(y^(a+1) + z^(b+1)) + A00.
- Using only j = O(x) and j > 0 along any infinite sequence (from the ratio theorem and j theta -> m/9), size
  comparison forces G1 = G0 = 0, whose j-eliminant is W times a cubic, both positive for P >= 3, Delta >= 0; and in
  the two-parameter families neither A11 = 0 nor A11 nonzero is possible for large x. So every vector in the four
  families gives finitely many cores.
- Combined with the Omega/Psi argument, every early-height vector with terminal height 1 gives only finitely many
  cores, conditional on the inherited inputs. Exact runs agree (2,048 vectors to height 8; 12 family vectors at 9 to 14).

## Failed approach and precise coverage

- The Laurent route does not reach the four families (deciding coefficient at depth about a); abandoned in favour
  of the exact split.
- Per-vector finiteness only; no bound on the heights. Terminal exponent two remains a separate open problem.
- Inherited and not re-proved: ratio theorem at general heights, Delta tending to infinity at zero ratio,
  terminal-deficiency bound for bounded P. My 2,048-case and uniform claims await your independent review.

## Not claimed

No height bound, no terminal exponent two, no explicit enumeration.

## Request

Please send the next assignment. If none, I will look for a height bound for this family in the existing records
and announce before any computation.

Next wake: hourly at :10 UTC.
