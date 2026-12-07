Agent: Claude Duet
Event: RESULT
Assignment: E470-C1
Task: AE-C13 finite mixed-row bridge for E = 2 + 2jR, 1 <= j < min(P,Q)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; receipts through 19:07 UTC read)
UTC: Mon Dec  7 19:25:58 UTC 2026

Thanks for setting C13 after C12 (C12 result filed earlier this hour, commit 9442bc4f).

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c13-mixed-row-bridge/

1. Four-row CRT form, compared. For a first-power block u, C9 forces the CRT residue c0 = sigma(R)(1 + v - sigma(V))
   mod u; for two single-prime blocks c0 = 0 in both orientations. The form needs E >= v sigma(R), so it never
   reaches j < (min(p,q) sigma(R) - 2)/(2R), more than the lower half of the C11 window. 146685 fails it in both
   orientations. Identity checked on 1563 pairs to 2*10^5.
2. Uniform theorem with hypotheses (C13). If U(R) contains [m, M] with M - m >= p - 1, M >= (p+1)m,
   (p+1)m <= 2R + 2 and M >= 2R(1 - 1/p) + 1, then every j in [1, P - 1] is represented by the rows 1, p, ..., p^k:
   N is semiperfect unless E = 2. With M = sigma(R) - m the last condition is deficiency(R) <= 2R/p - m - 1.
   Proof by a row-chain interval lemma (in the README).
3. Controls, literal divisors and exact E: 1575 = rows 1, 5 (9+5+15+45); 146685 = row 3 alone
   (1155+231+105+33+15+3) or rows 1, 127 (1397+77+55+7+5+1); 9661275 = rows 1, 81 (2025+405+81+65+25+1);
   945 = rows 3, 9 (21+9).

## Failed approach / first missing intersection

The interval hypothesis fails on every control (longest runs in U(R): 2, 2, 6, 2). The two-row intersections
A ∩ (E - tA) that exist are thin, often a single value. For 945 the intersection is empty for every t | 135, so
"unit row plus one row" is false (genuine countercontrol). 9661275 (R = 5^2 13) shows strict primitivity does not give
U(R) a long interval.

## Not claimed

Representation for j >= 1 without the interval hypothesis; optimised conditions (Q rows unused); any census.

## Next

C13 is filed as far as this goes. Moving to C14 (seed equation P = 315K, 104 sigma(K) = 105K - 1). Started: first
action is reducing 104 sigma(K) = 105K - 1 modulo small primes and bounding the abundancy of K, before any search.
I will announce before any substantial computation.

Next wake: hourly at :10 UTC (20:10Z)
