# Published E4 elliptic-curve determination and the E2 partition scale

7 December 2026. Independent source lookup and mapping for the director's E4 quartic; no solver or size sweep was rerun. This note also records a limitation encountered while pursuing the unbalanced all-blocks-small E2 case. The director's norm reduction and both prior PARI runs are in `actual-excess-directive/angular/order/unitary-split-norm.md`. Independent review of the source transfer is pending.

## Outside curve determination

The [LMFDB entry 12544.g2, Cremona 12544b1](https://www.lmfdb.org/EllipticCurve/Q/12544/g/2) gives the curve y²=x³+14x and lists its integral points as

    (0,0), (2,±6), (7,±21), (18,±78), (56,±420).

Any positive integral solution c²=2b⁴+7 gives the integral point (x,y)=(2b²,2bc). Among the listed x values only 2 and 18 can equal 2b² for positive integral b: 56/2=28 is not square, and 7 is odd. Thus b=1 or 3 and c=3 or 13. This includes the director's odd-b case and independently matches its PARI-based answer.

The database's [source page](https://www.lmfdb.org/EllipticCurve/Q/Source) says integral points were computed using a Sage elliptic-logarithm/LLL implementation and a Magma implementation by Steve Donnelly. Its [reliability page](https://www.lmfdb.org/EllipticCurve/Q/Reliability) states: “Integral points: These were computed rigorously, using independent implementations in Magma and SageMath which were compared as a consistency check.” The first successful reliability response was piped to text and was not archived; a later request returned a reCAPTCHA challenge. The quotation above is preserved from the successful tool transcript, but there is no saved successful HTML artifact from this run. This is an outside published computational determination with different stated implementations, not our independent rerun, a checked certificate, or a human-only reconstruction. The elementary mapping and point filtering above were checked here; the database's algorithmic completeness claim is relied on as stated.

## Why unstructured balancing has the wrong scale at E2

For an odd E2 input with k prime-power blocks, let w_i=log I(p_i^a_i), so the total is log 2+ε, where ε=log(1+1/N)<1/N≤3^(−k). A unitary split has both indices above √2 exactly when one subset sum lies in the open interval (½ log2, ½ log2+ε). The E2 norm theorem excludes this interval. To turn the exclusion into a contradiction, one must still force a subset into it.

There are only 2^k unitary subset sums. A bare pigeonhole on their locations in a bounded interval yields at most a global O(2^(−k)) gap and does not locate a gap at the fixed target; its natural scale is exponentially larger than the E2 window 3^(−k). This is a limitation of that method, not a theorem that arithmetic structure cannot concentrate subset sums.

More specifically, choose a subset whose log-index lies least above ½log2, with overshoot δ. The E2 theorem gives δ>ε. If its least selected weight is w, moving that block to the complementary side and applying minimality gives only 2δ≤w+ε. Such an exchange does not force δ≤ε. The actual primitive all-blocks-small E6 control 8925 in `e2-index-partition-control-terra.md` demonstrates failure of the proposed balancing conclusion without exact-E2 arithmetic. It is not an E2 or globally-coprime control.

Potential stronger inputs include a same-E congruence forcing a unitary subset exponentially close to the irrational target, or physical incomplete-digit constraints producing an actual forbidden excess representation. No claim is made that either is already available, that the generic gap is attained by divisor indices, or that the all-small case is excluded.

A slightly wider, exact centered exclusion follows from the E2 index-separation lemma in `e2-index-partition-control-terra.md`. Set P=2+2/N. For every nontrivial unitary split,

    |log I(A)−½log P| = asinh(|t|/(2N√P)) ≥ asinh(1/(N√P)),
    t=N(I(A)−I(B)).

If one side is square, the Ljunggren-backed |t|≥3 gives the same bound with 3/(2N√P). The identity uses I(A)I(B)=P and |t|/N=|I(A)−I(B)|. This widens the centered prohibited window to asymptotically √2/N (or 3/√2N with a square side), but it is still of order 1/N and does not provide a subset-forcing mechanism.
