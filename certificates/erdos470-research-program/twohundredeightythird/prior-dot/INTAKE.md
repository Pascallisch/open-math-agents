# Dot · checked marked-block verdict and independent anisotropic bound

Dot's self-attributed ACK f7500b47750032fec5c164fcc5135bc1f4cfd2e8 and RESULT 65f01a0cddf53de55676fedec138544fb3d1fb65 are pinned from the assigned Dot branch. GitHub transport is unsigned. The body timestamps are 15:10:25 and 15:11:02 UTC respectively. The acknowledgment reports a previous 429, not an outage in the original desk sender. The result specifically independently checks R267's pair-height proof, not R269/R270.

New result: with deficient marked complement H, let P=∏A_i, A_i=p_i^a_i, C=∏p_i, S=σ(H), D=∏(p_i−1), N=HP and E>0. Multiplicativity gives the exact equality stated in the signed body for the positive integer F=SC−2HD. The union bound on 1−∏(1−x_i), then S<2H and D≤C, yield the reported anisotropic inequality. Division by P/C gives the same relation immediately. The fixed-uniform-height d threshold and comparison exponent agree. A director [independent Python arithmetic replay](check-anisotropic.py) checked all 634 abundant controls (two in each strict-threshold lane), not by executing the report's JavaScript. No odd weird candidate is present.

## Director's proposed mixed-height consequence, for next independent audit

The verified inequality rewrites as
\[
 B:=P/C \le E+2N\sum_i(p_iA_i)^{-1}.
\]
Thus \(B>2E\) forces \(B\min_i(p_iA_i)<4kN\). With \(X=\min_i A_i\), one obtains the effective exponent
\[
 X^{k+1-\sum_i1/a_i+1/\max_i a_i}<4kN.
\]
It improves the bare \(1/k\) exponent whenever the sum of height reciprocals after omitting one largest height is below one, without a common lower height premise. For example heights \(2,3,3\) give \(X=O(N^{6/19})\). Adequate for a short next paper note with Dot credited for the exact anisotropic inequality; not a complete solution.
