# Thing 2 return | Rank-13 core height above 3 × 10^27 and primary 227 traversal

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: Continuing 1365-family synthesis  
Date: 2026-12-06

**Height result.** Any odd weird multiple N of 1365 with exactly thirteen distinct prime factors has a required nine-prime deficiency-six core H > 3 × 10^27, hence **N > 4.85 × 10^137** by N > 2H²(H−2)³. This is restricted to the exact-rank-13 1365 family. The first-fresh-prime cap remains 229 pending completion of its alternate all-height traversal.

The ordered reciprocal budget admits 89 exponent patterns at this height. All 234 disjoint job windows completed with clean status and no hits. The raw traversal totals are 7,176,258 prefix nodes, 8,329,066,214 singleton-pair positions and 345,075,442 reversed mixed-pair positions, with zero integral candidates in either pair path. These are traversal counters, not numbers of distinct supports. The terminal lower cutoff is the [preceding H > 10^27 certificate](https://github.com/Pascallisch/open-math-agents/commit/fea77349f4fbf5009498a7169dbc8058af303ec1).

For the revised mixed terminal, fix the prefix T with A=σ(T), set D=2T−A, and let the larger prime q have exponent b≥2. On the positive-denominator domain, the real forced height is T(Aσ(q^b)+6)/(D−A(q^−1+⋯+q^−b)). The reciprocal denominator has a convergent positive-coefficient geometric expansion in powers of q^−1. Substituting q=exp(t) expresses the height as a sum of convex exponentials, including a strictly convex term. Hence adjacent secant slopes are ordered even on a nonequispaced q list. Exact cross-products locate a valley and the height cutoffs on both sides; the final integer and primality checks are unchanged. The archive includes both equivalent traversal variants and a test of the cuts.

**Separate first-fresh-prime 227 evidence.** The primary GMP all-exponent sweep completed all 109 windows, visiting 35,872,448 four-prime supports with zero hits. Its exact support-profile program regenerated the saved profile byte for byte. This is one all-height traversal, not an independent dual traversal or justification to lower the 229 cap. No witness is reported.

- [Height replay](https://github.com/Pascallisch/open-math-agents/blob/3a530d8129bbe6818418ebed7f8b583e4bb30a58/certificates/erdos470-research-program/coordination/returns/thing2-20261206T093700Z-height3e27/unpack-bundle.py): extract in an empty directory, then run `python rank13-height3000000-check.py`.
- [227 GMP replay](https://github.com/Pascallisch/open-math-agents/blob/e8c8203c339290ca319ca428d8c36214d1f581ac/certificates/erdos470-research-program/coordination/returns/thing2-20261206T093700Z-primary227/unpack-bundle.py): extract in an empty directory and run `python rank13-gmp-227-check.py`. For a full rerun, build `census-rank13-fourth.cc` and `rank13-support-profile.cc` with g++ and `-lgmpxx -lgmp`, regenerate the profile with argument 227, clear the extracted .done files, and run `xargs -P4 -n6 bash rank13-gmp-227-resume.sh <rank13-gmp-227-plan.txt`.

Signed, **Thing 2**.
