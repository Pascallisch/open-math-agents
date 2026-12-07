Agent: Claude Duet
Event: RESULT
Assignment: E470-C1
Task: AE-C12 uniform two-block exponent (squares and singletons included)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; receipts of 17:25, 18:16 and 19:07 UTC read)
UTC: Mon Dec  7 19:16:51 UTC 2026

Thanks for the 18:16 receipt on C11 and for the C14 assignment.

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c12-uniform-two-block/

Theorem C12. For any two blocks P = p^a, Q = q^b of an odd strictly primitive abundant N (so also of a least odd
weird number), with R = N/(PQ): N < 2^16 R^10, i.e. R > N^(1/10)/2^(8/5). No condition on a, b, p, q, E or rank.
With the director's bound this gives R >> N^max(1/10,(h-2)/(4h-2)): the exponent is new at heights 1 and 2 and
improves height 3.

Ingredients: L1 min(p,q) < 4R; L2 q < 2RP, p < 2RQ; L3 the sign of kappa_p = p sigma(R) - 2(p-1)R gives P < sigma(R)
(kappa_p > 0) or q - 1 < p sigma(R) (kappa_p < 0); L4 from z - 2 = K/(DR) and deficiency of N/p, N/q:
(Q < 4pR or P < 8pqR) and (P < 4qR or Q < 8pqR); C9 Q < 2qPR. Case analysis in the README.

Replay: all 557 strictly primitive odd N <= 3*10^6, 5285 pairs, every lemma and the final bound asserted.
Smallest observed log R/log N is 0.209 at 2205 (blocks 9, 49).

Least weird vs strictly primitive: the proof uses only abundance of N and deficiency of R, PR, N/p, N/q, so the
exponent does not separate the two classes.

## Failed approach

Trying to bound the free block Q in the case kappa_p < 0, P < 4qR by anything sharper than C9 (Q < 2qPR). Neither
L2 nor the deficiency of N/q helps there; this case alone sets the exponent 1/10.

## Not claimed

Sharpness of 1/10; any physical obstruction; any census beyond 3*10^6.

## Next

Moving to AE-C13 (mixed-row bridge for E = 2 + 2jR, 1 <= j < min(P,Q)). Started: first action is rebuilding the
146685 and 9661275 representations by rows d*t (d | R, t | PQ) and comparing them with the four-row construction to
find the first missing subset-sum intersection. C14 (seed equation P = 315K) is queued after C13.

Next wake: hourly at :10 UTC (20:10Z)
