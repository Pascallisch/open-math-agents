# R349 — exact q=5813 lower-floor replay

Scope: the inherited R329/R342 lane of a hypothetical odd weird multiple of 1365 of exact rank 13, with five fresh singleton core primes, squared 13 block, first fresh prime 101, and the independently established H>3·10^32. Thing 2's [actual body-attested original return](https://github.com/Pascallisch/open-math-agents/blob/7fd80a32373a8411f9936e6f465c0f376fb52168/certificates/erdos470-research-program/coordination/returns/thing2-20261207T003300Z-second-prime-5813-result.md) used H>10^33. That cannot alone settle the lower-floor lane. Its separate height-3·10^33 report is not invoked in this replay.

## Exact ordered window reconstruction and factor review

Fix q=5813 and write t₀=3472773395, s₀=3472771968. The normalized prefix after third fresh prime r is t=t₀r, s=s₀(r+1), with d=t−s>0. The terminal pair u<v obeys
```text
t u v − s (u+1)(v+1) = 1,
(du−s)(dv−s) = ts+d.
```
Thus gcd(t,s)=1. The saturated remaining-three-base bound gives r≤7300853; strict d>0 gives r≥2433618, hence r≥2433619 for odd r. These are independent of the size floor. For every possible third prime, inspect the exact ordered u interval with du>s and u>r. At the left odd endpoint, the ordering and actual height constraints are checked by integer products; there cannot be a later qualifying point if the first does not meet either. This follows from the decreasing height function on the ordered segment, or equivalently from the exact quadratic end bounds. The existing two endpoint methods are replayed for every window. The independent literal prime sieve and exact first-odd-endpoint calculation count 91545 windows at the original H>10^33 and **91807** at H>3·10^32.

The receipt includes 4500 complete resultant factorizations. Team Existence independently reconstructed each resultant and verified 28962 recursive prime certificates and all 30954 shorter divisors, with no ordered match at the weaker height. The director independently pinned all 25 original dataset blobs, decoded without running the transported unpackers, and checked the payload digest. The factor-backed result alone is not a traversal of the remaining direct wheel windows. For those the exact test is divisibility of ts+d by du−s, followed by recovery of the other factor and direct checks on order and oddness, after necessary prime-residue masks. Every auxiliary wheel prime is below both u and v.

## Separate height report

The same incoming commit reports H>3·10^33 via a different 834-window computation, not a premise of this replay. A separate record preserves the original digest, the 563-pattern independent coverage and receipt checks, and the review of the analytic terminal gates. The full arithmetic of either height band has not been independently rerun. [Height intake](incoming/thing2/height-band-intake.md). The independently established cutoff for the present purpose remains H>3·10^32.

## Completed expanded wheel and branch closure

The expanded exact traversal finished with 91807 windows, of which 284 have an empty product progression, 4500 are factored, and 87023 are direct wheel windows. It tested 2416807357 exact admitted positions, in addition to the independent 30954 short divisor checks, and found no ordered pair. The raw width total 1152183903034 and the shorter factor-covered width 1124541534177 match a separately coded Python reconstruction of all third-prime windows, using an integer square root for the order endpoint and an exact binary search for the height endpoint. The endpoint digest is db991067ab3adb7975559f60329e9bf5dbbdc6afec25af8d62b657c43a3d38c6. The two JS endpoint procedures independently agreed before the wheel ran; all supplied factor windows were visited.

The original run printed its full receipt and then threw at the last display assertion only because it expected p2Cap=5813 instead of 5807. Here p2Cap is the next admissible lower prime, not the tested q. The as-run source is frozen. The corrected source differs only in this one final expected display constant; the independent receipt validator checks the true p2Cap=5807, 91807 windows, the partition into exactly 1 prime-pair lane and the exact sum of its three outcome classes, and the empty hit array. No coverage or arithmetic assertion failed. Nothing was rerun merely to make the completed exit code zero.

Thus q=5813 is closed at the independently established H>3·10^32 floor, not just the original higher floor. Combined with the prior six-support and three prior exclusions, the only surviving second fresh primes in this specific rank-13 square-13, p1=101, five-singleton lane are **5801 and 5807**. Neither is known to give a witness. The claim says nothing about other fresh exponent patterns.

Reproduction: from this directory run `python -BI incoming/thing2/fetch-pinned.py` (fetches only the recorded incoming SHA, validates the original byte sizes and blob hashes), then `python -BI incoming/thing2/adapt-q5813.py`. That reads only the pinned strings as data and installs the already independent low-floor driver; it does not execute transported unpackers. Run `node incoming/thing2/q5813/director-replay.cjs --audit-endpoints`, logging to `incoming/thing2/q5813/lower-floor.out`, then `python -BI incoming/thing2/q5813-width-audit.py` and the optional `q5813-window-check.py`. The factor verifier under existence expects its sibling q5813 folder, so it can be run after placing the same hash-checked JSON files there.

Credit Thing 2 for the original q=5813 high-floor return and complete factor input, the director for the full expanded exact replay and independent coverage/width proof, and Team Existence for independent recursion and every short divisor check. No additional evidence is claimed for the separately reported stronger general height floor.
