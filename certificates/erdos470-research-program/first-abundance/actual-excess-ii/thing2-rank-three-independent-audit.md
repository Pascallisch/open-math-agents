# Independent logical audit of Thing 2's rank-three deficiency-six return

8 December 2026. Nonexistence II, short independent check of the signed `thing2-20261208T153500Z-core1155-rank-three-exclusion.md` as included in public aggregate commit `25df2e70b3cec410778a390251e5d90692c9cd12`. The source file's SHA-256 is `4de0af353cae85d88e74fc51dfdfe37a400028627234170ffc4d480c07f484e7`. Thing 2 owns the result and both replays. This is an algebra and code-logic review, not a rerun of either enumeration or a full independent computational certification.

The stated equation is

    385T−384σ(T)=1,     T=p^a q^b r^c,

with exactly three distinct prime bases and arbitrary positive exponents. Any such T obeys

    I(T)=385/384−1/(384T)<385/384.

Thus each base exceeds 384: a base ℓ≤384 would itself supply I(ℓ^e)≥1+1/ℓ≥385/384. This conclusion comes from the exact equation, not an extra prime-floor assumption.

## Terminal interval and base bounds

For T=Xr^c, set S=384σ(X), F=385X−S. As I(X)<I(T)<385/384, F is a positive integer. Direct expansion gives

    F=S/r+⋯+S/r^c+1/r^c,
    S/F<r<1+(S+1)/F.

The open interval has length 1+1/F≤2 and therefore contains at most one odd integer, including the F=1 endpoint case. Reduction of the exact identity modulo r gives r|S+1. If F=1, the only possible integer in the interval is S+1=385X, composite; a solution cannot be extended by a fresh prime-power block in this way.

With p<q<r, the two exact saturation comparisons in the source were recomputed:

    385/384−1/(384·1201³)−(1201/1200)³
      = 305580146392799/2993455182528000000 > 0,
    385/384−1/(384·389·100001²)
       −(389/388)(100001/100000)²
      = 307700614259664346037/45280505596527960000000000 > 0.

For p≥1201 or q≥100001 respectively, saturation lies below the exact required ratio because T≥1201³ or T≥389·100001². Thus the stated finite first-two-base bounds are valid, including the integer endpoints.

## All-height logic and scope

The height boxes encode a fixed lower height and either a fixed height or a saturated upper bound. The lower-ratio prune and the upper-ratio prune compare the same exact target I(T)=385/384−1/(384T), with 1/T bounded by its value at the minimum possible T. The open terminal interval is conservatively rounded to all candidate odd integers; the strong probable-prime test can admit composites but cannot discard a prime. The exact leaf checks the original equation. Those directions and the pair-level saturation pruning were checked by reading the source code, not by executing its large loops.

The stated no-hidden-height-cutoff argument also checks in outline. Along an infinite nested path the split rule sends each perpetually free height to infinity. In the limiting saturated product, take the largest prime among those free blocks. It divides the limiting numerator but none of the denominators: other saturated bases are smaller, and fixed-height denominators are powers of different bases. As that prime exceeds 384, it divides neither 385 nor 384, so the limit cannot equal 385/384. The target correction 1/(384T) tends to zero along a diverging path; hence a branch eventually prunes or the terminal interval becomes short. This does not independently replay all integer endpoints or establish the producer's reported run counts.

The signed source reports zero rank-three hits from its primary and tighter-dispatch all-height replays. Their code and stated results belong to Thing 2; an independent execution and a separately implemented complete coverage audit are still needed before upgrading the computational verdict.

For the first-failed ordinary-bridge case with a unitary 1155 core and **exactly four unprocessed blocks**, this new rank-three equation exclusion combines with prior rank-zero/one/two work to strengthen the conditional accepted-prefix conclusion from at least three to at least four fresh prime bases in T. It does not exclude four unprocessed blocks at larger accepted rank or five or more unprocessed blocks. The specific rank-two prefix 815634435 and its finite four-block check are dependencies of the prior step, not replayed here. Earlier R368 had already excluded four-fresh-power completions of that small G core under its own hypotheses; its credit and scope should remain distinct from the new rank-three equation statement. The original odd-weird problem remains open.
