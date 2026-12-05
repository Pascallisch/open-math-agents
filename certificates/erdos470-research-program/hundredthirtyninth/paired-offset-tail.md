# Paired prime offsets can start a far tail with no affordable bare prime

Director, independently checked by Team Nonexistence, including the reserved-coin endpoint accounting. This is a sufficient condition at every tail rank, not an argument that all odd weird candidates meet it.

## The gap and replay data after the earlier cluster

Use the [recursive row replay](../hundredthirtyeighth/recursive-row-replay.md) at a deficient odd Y, with S=σ(Y), D=2Y−S>0, radius F, and full Y subset-sum maximum gap ≤D. Assume an actual fresh cofactor C with at least two bases and minimum p has been built by the previous theorem: all full Y rows except scale C have lower-row mass L=S(σ(C)−C), and their subset sums contain [F,L−F]. Put W=L−2F+1, M=max(D,Dp−S), Z=YC, T=σ(Z), and H=D(Z)=D C−L. Assume H≥D, L−1≥H+1, and F≤S. The last condition is automatic for the recovered root centers used in the earlier theorem.

The lower full rows include the full Y divisor set and their own radius-F center. Hence their maximum subset-sum gap is ≤D, from the low Y set, the interval, and reflection at L. Adding the full top Y row at scale C (gap ≤D C) gives **full Z gap at most max(D,DC−L)=H** even when the proper center has not recovered. Indeed each translate of the lower sum set has gap ≤D within its interval hull. The hulls of consecutive translates overlap or leave a gap at most DC−L. All hull endpoints belong to the sum set, so the union has the claimed maximum gap. Since Z is deficient, the proper Z gap is also ≤H: its full sums are the disjoint proper copies below and above the seam ending at Z.

The scaled C replay tolerates omitting just its bare scale coin v when outside width ≥(M+1)v. In the base internally dense cofactor the incomplete unit row has gap ≤(D+1)v and contributes (S−1)v, leaving enough for the next p v row. In each subsequent recursive layer, omission subtracts only v from the first lower copy's mass, and the original acceptance bound q M≤L_previous−(2F−1)≤L_previous−1 ensures the full next copy still starts. All subsequent internal copies are full and their last rows restore the previously withheld top exactly as in the original proof. With no unit deletion, the original replay also fits from this larger width.

## Paired offsets at a positive starting height

Let q be the least prime of the fresh remaining tail V, with at least two distinct prime bases and arbitrary positive exponents. Pick some disjoint pairs (a_i,b_i) of these prime bases, a_i<b_i and b_i−a_i≤W. Reserve **both** corresponding bare divisor coins. Choosing exactly one from each pair, and writing A=Σ a_i, Δ=Σ(b_i−a_i), yields
```
[F+A, L−F+A+Δ].
```
Indeed each pair gives either no shift or its difference after the common offset a_i; each difference fits the interval width W and the growing width never shrinks. This interval has width W+Δ and is centered at radius F+A in the total L+Σ(a_i+b_i) of available reserved and old coins. No individual bare prime need fit the original width W.

A checkable sufficient supply of differences comes from bins of integer diameter ≤W. If a bin contains n_i tail primes, pair the smallest with largest, then second-smallest with second-largest, etc. Distinct odd values are at least two apart, so the total difference from that bin is at least 2⌊n_i²/4⌋. Across m nonempty bins containing n selected primes, the total difference is at least (n²/m−m)/2. This local concentration condition is not inferred from total reciprocal mass alone.

## Full tail grouping and the actual-excess endpoint

Suppose the following explicit conditions hold:
```
W+Δ ≥ (M+1)q,      T−1 ≥ (M+1)q,
max consecutive ratio of tail bases ≤ min((L−1)/(M+1),(T−1)/(H+1)).
```
Work with Z rows at two scales u≤v whose ratio meets this bound. Each bare scale coin may already be reserved if it is one of the paired primes. First replay the lower C part of the u row from width (M+1)u, omitting the bare u coin if reserved. Then its contribution ≥(L−1)u starts the analogous lower part of v. Complete the withheld C·u full-Y row: it needs D C u, and the two lower portions contribute ≥(L−1)(u+v)≥D C u from L−1≥H+1. Complete the C·v row: its own lower portion contributes ≥(L−1)v, while the full allowed u row contributes ≥(T−1)u≥(H+1)v. In both rows **all unreserved bare coins are appended and counted** (or included from the start in the unmodified replay). If deliberately omitted during startup, such a coin fits immediately after its row, and if originally reserved it is never re-added. This distinction is needed for the final excess identity.

Apply this two-row start in the first nonzero tail degree. Then restore the original unscaled C full-Y row, which fits since even one completed new Z row contributes at least (T−1)q≥D C. In each later nonzero degree below the top, start its minimum monomial u from its already completed q-parent u/q: its contribution is at least (T−1)u/q≥(M+1)u. Use the adjacent-transfer proof for the first two row ratios. Later rows of each degree fit singly because full Z rows (with at most their reserved bare coin deleted) have gap at most (H+1) times scale, and the previous row supplies at least (T−1) times its scale. All rows are disjoint by tail valuation; the only deliberate exception is a reserved bare prime, spent once in the initial pair choices.

Let B=V (the full tail product, including its chosen powers). All full lower Z rows then give an interval
```
[F+A, T(σ(B)−B)−F−A] .
```
This uses all allowed full lower coins. The initially paired coins belong to these lower rows because the tail has at least two distinct bases; their total is counted once. With E=σ(ZB)−2ZB, the exact identity T(σ(B)−B)=H B+E proves two sufficient endpoint tests:

- If E≥F+A and HB≥F+A, the lower interval already represents E.
- If E≥2(F+A)−1, its width fits the final **proper** Z row, of gap at most H B. The resulting interval represents E. Indeed the upper margin of the proper sum over E is ZB, and F+A≤Z+B≤ZB: F≤S<2Y≤Z and the sum of the distinct odd tail primes is at most their product B when there are at least two (by direct induction).

Thus the grouping gives semiperfection at arbitrary tail rank and powers, with no requirement q≤W. The positive offset A is real: a smaller actual excess is not certified by this argument.

## Actual controls and limits

The auditor's 400-prime additive control on Y=45 and C=1001 has every bare prime above W, but paired offsets let the next untouched scale be started. Its prefix is already abundant, so it is only a row-width illustration.

The [6000-prime deficient-prefix control](paired-tail-control.py) checks the **full** conditional theorem on Y=315, C=109·2293, Z=78730155, H=150. Its seed proper sum holes are exactly 2 and 307. The smallest tail prime 3000017 exceeds twice W=1499467, while 3000 outer pairs supply Δ=135403838. The paired interval width 136903305 exceeds 31·3000017=93000527, and all grouped-grid margins hold. Even the first two tail primes are jointly deficient, whereas the first three already give enough excess for the final shifted radius. The theorem proves that abundant completion is semiperfect without enumerating its divisors. This control is not an instance of simultaneous top failure: the old C top can also be recovered by prior means. It demonstrates the new mechanism with a genuinely deficient prefix and no affordable initial bare prime. No odd weird witness or arbitrary-high-mass fallback is asserted.
