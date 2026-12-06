# Checkpoint 30: corrected coupling and counts

The primitive-divisor theorem gives an odd prime successor m for every even input exponent, but the earlier small-length envelope proved only that at least one such successor is ≥7. It does not assert that every even block has length ≥7. The cited Nagell–Ljunggren exception list nevertheless rules out a perfect-power odd-prime repunit for every odd prime input p<10000 and every odd prime length m≥3, when the sole output exceeds 313: the only positive odd-prime-base exception is (p,m,output)=(3,5,11). Together with the cited two-small-base Goormaghtigh theorem, this gives at most one even input base below 10000, with the stated dependence on those external results.

Split the exceptional small base before applying the exact rational envelope:

| small base | forced output lower bound | correction factor | further bases ≥10007 | total even blocks |
|---|---:|---:|---:|---:|
| 3 | 1093 | 9/8 | ≥1136 | ≥1137 |
| 5 | 19531 | 5/4 | ≥91 | ≥92 |
| ≥7 | 317 | 11/10 | ≥1339 | ≥1340 |
| none | 317 | 1 | ≥2292 | ≥2292 |

At p=3, lengths 3 and 5 give outputs 13 and 11²; at p=5 they give 31 and 781=11·71, so each has length at least 7. In the ≥7 row, p=7 is a Mersenne already counted in the singleton baseline and costs at most 49/48; p≥11 costs at most 11/10. The baseline and finite prime bounds are overcounts; the small output floor 317 is a safe relaxation.

Using the rational baseline M(L) in the incoming envelope.py, the four respective starting bounds are <1.785390, <1.982051, <1.749661 and <1.590601. Repeated multiplication by 10007/10006 gives the exact integer thresholds in the table. Hence every odd abundant number with sole odd output ℓ>313 has at least 92 even input exponents, conditional on the cited NL and Goormaghtigh theorems. The checkpoint's assertion that every even length is ≥7 needs correction; the corrected proof does not bound the number of large blocks or solve the two-output problem.
