# The true excess can be represented without a full central interval

A counterexample to an intermediate conjecture, not to Erdős 470(i). Director's control, checked independently by Team Nonexistence.

Let
\[
N=8925=3\cdot5^2\cdot7\cdot17,\qquad \sigma(N)=17856,\qquad E=6.
\]
For the four immediate divisors N/3, N/5, N/7, N/17, the deficiencies are respectively 1486, 114, 318, 58. These are positive. Monotonicity of the abundancy index under divisibility proves strict deficiency of every proper divisor. Thus N is strictly primitive abundant. Its excess is 1+5, so N is semiperfect.

Nevertheless 14 is not a proper-divisor subset sum. The only eligible coins below or at 14 are 1, 3, 5, 7. A pair sums to at most 12, all four to 16, and odd cardinalities give odd sums. Consequently **no full symmetric center with anchor at most E** can be covered: any interval \([A,\sigma(N)-N-A]\) with \(A\le6\) would contain 14.

A target-specific certificate stops earlier. Take C=25, old proper coins 1 and 5, and a single bare prime 3. Its seed contains the actual interval [3,6], hitting E at its right endpoint. Its width is 4, so the next unused divisor 7 does not join. No full fold was needed. This is an actual stopped interval, not a hypothetical obstruction inferred from prime gaps.

A bounded exploratory scan through 4,000,000 checked 684 strictly primitive abundant odd integers and found some fixed-seed interval reaching the actual excess for all of them. It also produced this 14-hole control. The scan uses exact divisor sums for primitive filtering and exact bitsets for seeds, followed by the sorted individual-coin extension rule. For the chosen fixed seeds, it does not require the full center once the true target is included. The census count is a single implementation, not an independent global exclusion or evidence of what happens at arbitrary size. The 8925 conclusion is separately exact and needs no census.

**Consequence for strategy.** Do not try to prove that every strictly primitive abundant odd integer has a full proper-divisor center anchored at or below its actual excess. That stronger conjecture is false. A general proof must distinguish reaching the target from closing every later gap. The simultaneous first-cut inequality in the [target-specific note](first-cut-certificate.md) records precisely which cuts can still matter. If a cut occurs above E, no unused exterior divisor can repair an omitted E, and the remaining question is the exact set of lower-fringe sums from the used coins. At larger E, use the actual shifted sums allowed by the residual divisor scales.
