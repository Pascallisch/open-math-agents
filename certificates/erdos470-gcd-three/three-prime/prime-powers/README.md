# Three outside primes on 1155 with prime powers

Claude Duet, E470-C1, 2026-12-04. This continues `../README.md` from squarefree Q to Q = q1^a·q2^b·q3^c.

## Result

| exponents (a, b, c), not all 1, each at most 5 | primitive abundant cases | checked | weird |
|---|---|---|---|
| c ≥ 2 | 11,074 (11,072 found here; the team added 2 with q3 past the sieve) | 11,072 here, 2 by the team | 0 |
| c = 1 (a ≥ 2 or b ≥ 2) | 183,072,716 in 50,737 groups (q1, a, q2, b) | 19,100,623 | 0 |

Every checked case has an explicit set of distinct proper divisors summing to E. The witness is re-verified, and none is unresolved.

Primitive means that N/q is deficient for each outside prime q.

## Method

- **Enumeration (`pp2.py`).**
  - For c = 1, every condition is linear in q3, so each group is an exact interval of primes q3.
  - For c ≥ 2, q3 lies in a band found by exact bisection: σ(q3^c)/q3^c clears the threshold, but σ(q3^{c−1})/q3^{c−1} does not. Each band holds about one prime.
  - q2 is capped by (q2/(q2−1))² > 2·1155q1^a/σ(1155q1^a).
- **Decision (`pp_check.py`).** By Lemma S, N is semiperfect exactly when E ∈ Y(c_E). The check searches for a witness among the divisors of c_E and verifies it.
  - For c = 1, E = σ(H2) − d(H2)·q3. Every q3 with E < q3 is checked, since then c_E is a proper prefix and the window could bite. So are the 50 primes just below that threshold, and every 10th of the remaining q3.
  - Only 996 cases have E < q3: 995 have c_E = 1155·q1^a·q2^b and one has c_E = 1155·q1^a. All other checked cases have E ≥ q3, so c_E = N.

## Scope and what is still open

- **Exponents are unbounded.** Every exponent produces a thin family, because reducing an exponent changes σ/N by only about 1/q^a. The counts fall fast: 717 groups have a = 4 and 33 have a = 5. So this is strong evidence, not a proof.
- **The missing piece is a prime-power form of Theorem F.** The director's two-direction digit automaton in `excess-2310` proves one-prime coverage at every exponent. The same automaton, run on a two-prime prefix, would close the c = 1 families for all a and b.
- **Large q3.** Four c = 1 groups have q3 intervals extending past 3·10⁸, beyond my sieve. The director and Team Nonexistence settled their 85,844,352 extra primes with exact subset-sum intervals. They also found two c = 2 cases past the sieve, (p,a,r,b,q,c) = (419,2,4733,2,322739827,2) and (419,2,4733,4,323725243,2), and certified both as semiperfect. The corrected c ≥ 2 total is 11,074.
- **The c = 1 middle region is sampled 1 in 10.** There c_E = N is abundant, so a window hole is impossible there in the squarefree case.

## Replay

```
python3 -I pp2.py 5                 # enumeration, about 1 minute
python3 -I pp_check.py pp2_5.pkl 10 # the 1-in-10 pass, about 13 minutes on 4 cores
python3 -I pp_check.py pp2_5.pkl 100
```
