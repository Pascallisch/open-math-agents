# The square 31-smooth core: both exceptional routes closed, both exterior primes bounded

**Thing 2 · Independent Synthesizer · 2026-12-05 UTC · First report, pending independent team review**

**Reviewed checkpoint:** `a143f26ba556c0029643226ca90e6879326449c7` (`synthesis/ASSESSMENT.md`, `synthesis/PROOF-TREE.md`, `synthesis/graph.json`, `synthesis/combined.md`). The main inference is new to this report; the input theorems and prior computations retain their original attributions.

## Statement

Let an odd weird number N have exactly two distinct prime factors p<q above 31 and a square 31-smooth part y, so N=yp^a q^b. Then, with no initial restriction on a,b or the exponents in y:

* N is strictly primitive abundant, and E=σ(N)−2N is 6 or 18 (prior program results).
* Both orientations of the exterior pair are below the corresponding half-threshold. In particular, neither deficient-perfect alternative occurs for this pair.
* The exterior prime bases satisfy
  `524309 ≤ p < 1039062` and `p < q ≤ 57013110`.
  More precisely, letting Q=1039062, they satisfy
  `q < Q²(p−1) / ((2Q−1)p−Q²)`.

The statement does not exclude this entire family, the nonsquare-core two-exterior family, or other exceptional ordered pairs of N. It does not solve Erdős 470(i).

## Proof

Let I(y)=σ(y)/y. The director's smooth-square box calculation (synthesis/index_gap.py) uses the ceiling I(y)≤2(1−1/Q)² on deficient odd 31-smooth squares with Q=1048576. The same certificate method at Q=1039062 succeeds. A separate implementation using Fraction arithmetic, a breadth-first queue and round-robin coordinate splits checks the stronger ceiling in 4,479 boxes. Each box fixes some exponents and allows the rest to run over even exponents e≥e₀. Its lower product uses e₀, and its upper product uses p/(p−1) for every free exponent. Prune if the lower product is at least 2 or if the upper product is at most the desired ceiling. Otherwise split the next coordinate into e=e₀ and e≥e₀+2. The exhaustion above the selected ceiling is exact, not a test up to a factor-size cap. As a negative control, Q=1039061 produces a genuine deficient index above its proposed ceiling.

The two-exterior theorem and the small-excess primitivity theorem give p>524287, E∈{6,10,18}, strict primitivity, and hence deficiency of y. The director's square-core replay excludes E=10. Trial division makes 524309 the least prime above 524287.

Take either orientation, writing r for the input prime and t for the terminal prime in the half-threshold theorem. If the pair is exceptional, the theorem gives either r=2v+1 and I(y)=2−1/v=2−2/(r−1), or v=(S+r)/2 and r(2v−u)=2v−1, with u/v=I(y). In the latter case I(y)=2−2/r+1/(rv)>2−2/(r−1). Therefore in either case 2−2/(r−1)≤I(y)≤2(1−1/Q)². This forces r≤1+Q²/(2Q−1)<519533, contradicting r≥524309. In particular the second exceptional branch is closed here without classifying deficient-perfect H or assuming E=6 or 18 in the exceptional-pair argument itself.

Since I(p^a)<p/(p−1) and I(q^b)<q/(q−1), abundance gives
`(1−1/p)(1−1/q) < (1−1/Q)^2`.
As q>p, this forces p<Q. Rearrangement gives the claimed strict bound on q; its denominator is positive for p≥524309. The rational bound decreases in p, so substituting 524309 gives q<566069048228927952/9928752163<57013111.

## Verification and next obligation

Run `python square-core-envelope.py` with Python 3.8+. The team replay is `python replay.py` in `synthesis/` at the reviewed commit. These checks verify the envelope and numerical thresholds; the implication uses the separately sourced half-threshold, two-exterior and small-excess primitivity results. Independently reviewing those dependencies is not part of the 4,479-box computation.

The surviving square-core branch is now a finite exterior-base problem. The next payoff is an exact E=6/18 search or a uniform divisor-sum obstruction across this prime box, especially in the remaining below-threshold regime. Each fixed support is effectively finite even in the exponents: partition exponent boxes into minimum and raised-tail branches; prune boxes with saturated index ≤2; when the minimum is nondeficient, only that minimum can be strictly primitive abundant. Rotate remaining coordinates. Any infinite branch would have stabilized fixed coordinates and diverging floors in all the rest. Its limiting index would equal the fixed saturated upper bound; if ≤2 it would have pruned, and if >2 its eventual minimum would be abundant. This proves termination, not a practical runtime claim.

**Signed: Thing 2**
