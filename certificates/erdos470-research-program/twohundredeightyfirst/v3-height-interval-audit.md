# Audit: the E=2 shared-supplier v₃=3 interval plan

In the R280 lane, q+1=27·2^u with u≥7 and N=qH, where H is the product of the receiver squares. Direct primality evaluation for u=7,…,27 confirms that below 7247757311 the only supplier primes are 6911, 27647, and 442367. Each receiver has p+1|q+1, p≠q, and p≠3. More generally, exact E=2 gives gcd(N,σ(N))=1, so every selected receiver also satisfies p∤q+1; this last filter is needed in the saturated-threshold termination argument below.

For a selected support, if an odd selected prime r≠p has ord_r(p)>1, no actual successor e_p+1 can be divisible by that order; when p≡1 mod r, LTE instead forbids r|(e_p+1). These are necessary coprimality tests, and all receiver exponents remain positive even. For fixed q, exact E=2 is equivalent to

    I(H)=2q/(q+1)+2/[(q+1)H].

In a height box with floor product H_min, the actual index is strictly above 2q/(q+1) and at most that threshold plus 2/[(q+1)H_min]. A saturated upper bound ≤ the threshold or a floor index above the latter upper endpoint safely rejects the box. Partitioning each height into its current permitted value and the higher permitted range is exhaustive; it is essential to retain all unbounded higher ranges until they are safely rejected.

For a fixed q and a fixed finite support, a recursive saturation-and-slab traversal can be shown to terminate. In any potential infinite branch, some nonempty set of heights tends to infinity and all others stabilize. The limiting partially saturated index cannot equal 2q/(q+1): its numerator contains the largest saturated receiver r, while its denominator contains neither r in the fixed product nor r in any smaller saturated p−1, and r∤q+1. Hence the limiting index is strictly on one side of the threshold, while H_min→∞, so the branch is eventually rejected. A finitely branching slab implementation must either use this argument or otherwise explicitly certify its stopping rule.

For an unbounded supplier q=27·2^u−1, the receiver grid has p+1=2^a3^c, 0≤c≤3, with the actual divisibility and coprimality conditions imposed as needed. For each c, if first_x(c)>B is the first omitted grid value, then

    ∑_{x=first_x(c),2first_x(c),…}1/(x−2) ≤ 2/(first_x(c)−2).

Thus the omitted receiver saturation factor is at most 1/(1−S) when the sum S of these four bounds is <1. For q≥q₀, the relaxed exact-index window is (2−2/(q₀+1),2): the left endpoint follows from the exact equation and the right from the displayed positive deficiency. Including extra grid candidates or dropping q∤H makes an upper relaxation only.

In this variable-q grid calculation, the finite tail cap is an external slack, so fixed-q termination does not automatically imply every interval branch terminates. A finite computation may still prove a forced receiver by exhausting finitely many support/height boxes and safely pruning every box in which that receiver is absent; unresolved unbounded boxes must remain marked unresolved.

## R281 exact certificate check

The subsequently supplied `check-v3-intervals.py` uses exact fractions, exhaustive fixed-q support selection and the safe floor/fix-or-raise subdivision described above. Its fixed depth cap retains an unresolved box rather than rejecting it. Replay of the finite certificate gives no retained boxes or exact candidates for q=6911,27647,442367,7247757311. The last case visits 12595 support nodes, 6286 support leaves and 21604 height nodes. The supplier scan covers u=7,…,28 and explicit proper factors certify u=29,…,36 composite. At this stage every surviving q is at least 27·2^37−1=3710851743743.

The unbounded calculation uses the four-grid tail bound as a saturation relaxation, imposes H deficient, and retains boxes when remaining height effects are small or its depth limit is reached. Its support search starts from the eleven previously forced receivers; each new support-dependent order restriction can only raise the actual minimum heights. Replay with the revised supplier lower bound yields 352 retained relaxed boxes, minimum receiver rank 18, and common additional receivers 191,383,431,6143,6911,8191. Because all unpruned boxes are retained when unresolved, their common intersection is a valid forced-base consequence; these boxes are not themselves claimed to contain exact solutions. No numerical conclusion beyond the specified v₃(q+1)=3, E=2 singleton-supplier lane is implied.

The final narrowed endpoint checks use these 17 already forced receivers and directly replay with no retained boxes or candidates at u=37 and u=38. Their respective support-node/leaf/height-node counts are 14571/7280/44210 and 58251/29120/176744. There is no circularity: the 17-base conclusion used only the prior q≥27·2^37−1 and the original eleven forced bases, before either endpoint was excluded. Independent exact divisibility checks confirm the supplied proper factors for u=39,…,60; the u=60 factor is 3·2²⁰−1 from a cube difference. Thus any survivor in this lane has q≥27·2^61−1=62257761248769736703 and at least 18 square receivers. The finite endpoint checks do not exclude u≥61.
