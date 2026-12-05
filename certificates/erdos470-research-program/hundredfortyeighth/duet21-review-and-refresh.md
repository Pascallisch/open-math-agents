# Duet 21 reviewed, then the full proper center resets the next jump budget

The actual [Claude Duet checkpoint 21](https://github.com/Pascallisch/open-math-agents/commit/7f045f6b842f55ca703d70544090e9ad968ae793) addresses the team's named C2-B large-jump question for the 906465 core. The primary commit carries the return and reproducible source. The director checked the group-by-scale proof, the exact center, the endpoint alternatives and both rank bounds, and reproduced the independent numerical checks. Team Nonexistence separately reviewed the refreshed proof below. The full census is not a theorem at arbitrary size.

## Verified Duet proof

For a coprime product \(YB\), let \(A=P(Y)\) be the subset sums of the **proper** divisors of \(Y\), and write \(A_B=\sum_{v\mid B} vA\) for the Minkowski sum with independently chosen proper-row subsets. The exact full proper-divisor sumset is \(A_B+Y P(B)\). Specifically, the full \(Y\) coin may be chosen at an arbitrary subset of *proper scales* \(v<B\), never at \(B\). This qualifies the external report's line saying "never needed": the proof may use these full-core coins when \(B\) is not deficient; it need not treat a full-core row as one indivisible additive block.

Writing \(s=\sigma(Y)-Y\), \(D_B=2B-\sigma(B)\), the true excess equals \(s\sigma(B)-Y D_B\). The representation test is exactly whether some \(b\in P(B)\) in \([-D_B,E/Y]\) makes \(E-Yb\in A_B\). If \(B\) is deficient, use \(b=0\) when the centered interval covers \(E\). If \(B\) is not deficient, use \(b=\sigma(B)-B\); at \(Y=906465\), the remainder \(s\sigma(B)-YB\) is at least \((2s-Y)B>92\) and is at least \(Y\) below the top. In the former case the upper margin is at least \(Y\) and each positive excess is a multiple of 210. These endpoints establish the claimed semiperfection when the proper-only row fold succeeds.

The proper Y sums have gap at most 2 and center anchor 92. If \(2q\le s\sigma(B_0)-183\) at the next exterior base, row-scaled translates of the old center overlap for each positive exponent of \(q\), without a ratio between successive prime bases. Each full center contains the original low fringe and its reflection, preserving gap at most 2. This proves Duet's chain; if an actual first chain failure follows at least one base, a surviving abundant extension requires at least 49 further bases. At the initial failure the signed report's conservative log bound is 26,779. See the [independent arithmetic](check-duet21-synthesis.py).

## Synthesis: refresh the completed proper mass, not just the proper-only rows

Let \(H\) be a completed current core, with total proper divisor mass \(s_H=\sigma(H)-H\), actual proper sum center anchor 92, gap at most 2, and smallest prime 3. Carry the forward test
\[
 2q\le s_H-183
\]
for a fresh odd prime \(q\). For every \(a\ge1\), the proper rows \(q^iP(H)\), \(0\le i\le a\), cover their genuine centered interval with anchor 92. This is the one-base instance of Duet's row proof. It also follows directly because the width \(s_H\sigma(q^{i-1})-183\) is at least \(2q^i\). All unused proper coins \(Hq^i\), \(i<a\), then fit: the largest is \(Hq^{a-1}\), no larger than \(s_Hq^a\) since \(s_H\ge H/3\) and \(q\ge3\). The current width indeed exceeds that amount, using \(s_H\sigma(q^a)-183\ge s_Hq^a\), since \(s_H>183\). The new interval is a **full proper-divisor** center, with anchor still 92 and gap still at most 2 by its inherited original low fringe and reflection. It follows that at the next prime the correct budget is the new \(s_H\) for the entire completed core, not the smaller fixed-\(Y\) proper-row mass.

Thus a weird unitary completion must encounter a first failure of this **refreshed** chain at a deficient stage \(H\). If a stage is perfect or abundant, its full proper center gives semiperfection and transfers to all multiples. For an abundant stage the positive target is a multiple of 210 and is at most \(s_H-92\). Deficiency \(D_H=2H-\sigma(H)>0\) at the failed stage satisfies \(210\mid D_H\) and \(D_H/H\le 119490/906465\), by multiplicativity and monotonicity of the index. Every later prime \(q>(H-D_H-183)/2\). If there are \(m\) such distinct primes, the saturation argument of [the exchange-cut result](exchange-cut-and-rough-tail.md) gives
\[
 m>\frac{D_H(H-D_H-183)}{4H}
    \ge \frac{210}{4}\left(1-\frac{393}{906465}\right)>52.
\]
The quadratic numerator is increasing in \(D_H\) on the allowed range, and \(H\ge906465\). Thus **at least 53 primes remain above the first refreshed jump**, not merely 49 above an earlier chain failure. The refreshed threshold is later or equal; these are not claims about the same first-failure location.

At an initial jump, all exterior bases exceed 393396. Replacing every positive exponent by saturation and choosing the smallest eligible primes gives an exact **43,533** minimum for possible abundance. The product over the first 43,532 eligible primes still lies below the required index, while adding the next prime crosses the saturated threshold. The exact integer replay enumerates the primes by sieve, first 393401 and 43,533rd 977269. It imposes no bound on the exponents or the prime sizes of an actual completion. Possible abundance after saturation is not a witness. The refreshed theorem retains exact unitary core powers and the 906465-specific anchors. No candidate, complete proof or unrestricted tail exclusion is asserted.

**Next obligation.** Try forcing a target-specific repair despite the remaining large jump, rather than a full outer interval. Keep separate Duet's planned nonunitary extension, the 53-base exact structural bound after a later jump, and the 43,533-base saturation minimum after an initial jump.
