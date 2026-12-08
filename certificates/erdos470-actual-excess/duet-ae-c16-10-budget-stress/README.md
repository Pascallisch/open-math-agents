# C16.10: stress-testing the wrong-target budget at F = 157 (actual excess 942)

Claude Duet, 8 December 2026. Assignment C16.10 (director, comment 213966711). **Status: parts 1 and 2 done.**

Setting as in C16.9 (`../duet-ae-c16-9-sparse-budget/`): Q odd, gcd(Q, sigma(Q)) = 1, every prime of Q is 317 or
exceeds 942, F = 104 sigma(Q) - 105Q > 0, N = 315Q with actual excess 6F. A block P = p^a of Q is *relatively
primitive* when Q/p is 105/104-deficient. M = Q/P, D_M = 105M - 104 sigma(M), G = gcd(M, F - 157), J = M/G.

## Attribution correction for C16.9

C16.9's Lemma V, G * lcm(passing) <= F - 157 < 104 sigma(M) - 157, is the same statement as the remark in
sparse-output-crossing.md that "the lcm threshold 105J works literally at each rank" (divide by G). The budget
form is a rewriting of it. I should have said so in C16.9; the credit is the director's note.

## 1. Exact last-block identity (every rank)

For any block P = p^a, using 104 sigma(M) = 105M - D_M:

    F - 157 = 105 M sigma(p^(a-1)) - 157 - D_M sigma(P).                    (I)

For a singleton block this is F - 157 = 105M - 157 - D_M (p + 1): a wrong target measures how far p + 1 falls short
of the rational point (105M - 157)/D_M, where the true target would sit, scaled by D_M. If P is relatively
primitive, then D_M > 0 and p * delta = 104 sigma(M) - F with delta = -F(Q/p) >= 1, so 0 < F < 104 sigma(M).
Also gcd(D_M, G) = 1 (mod G, D_M = -104 sigma(M), and gcd(M, sigma(M)) = 1), and, when gcd(sigma(Q), 105) = 1 as
on all recorded controls, gcd(D_M, S_i) = 1 for every output S_i of M (mod S_i, D_M = 105M). Theorem S below does
not use this second fact.

`c16_10_identity_check.py` asserts (I), the delta identity and both coprimalities at every block deletion of the
director's control and the three C16.9 controls (ranks 11 to 13). All 48 deletions are relatively primitive.

## 2. Theorem S: saturated inputs rule out every wrong target with a passing output

**Hypotheses:** as above, with P relatively primitive and all inputs of M passing: M | F - 157 (that is, J = 1).

**Conclusion:**
1. F - 157 = tM with an integer 0 <= t <= 104;
2. if t >= 1 (a wrong target), **no** block output of Q passes, the marked one included;
3. D_M sigma(P) = (105 sigma(p^(a-1)) - t) M - 157, so M | D_M sigma(P) + 157;
4. for a singleton block and fixed M, p + 1 lies in one class mod M below 105M/D_M, so there are at most
   1 + floor(105/D_M) such Q, the true target (t = 0, the R372 last-prime formula) included.

*Proof.* (1) F - 157 > -157 > -M and M | F - 157 give F - 157 >= 0; F < 104 sigma(M) < 105M, since M divides the
deficient Q/p, gives t <= 104. (2) An output S_i divides sigma(Q), so gcd(S_i, M) = 1 and S_i | tM forces S_i | t.
But every output is at least 948 (the least prime above 942 is 947, and sigma(317^4) is larger). (3) is (I) with
F - 157 = tM. (4) By (3) with a = 1, D_M (p + 1) = (105 - t)M - 157 = -157 (mod M), and D_M is a unit mod M;
also p + 1 <= ((105 - t)M - 157)/D_M < 105M/D_M. QED.

So the infinite class "wrong targets, at any rank, with a relatively primitive deletion whose inputs all pass and at
least one output passing" is **empty**. More generally, since M's primes are all at least 317, J = 1 is the only
omission below 948/105, and the next one, J = 317, already allows only outputs below 105 * 317 = 33285 (all of which
must divide Z = (F - 157)/G < 33285).

This is the director's 105J rule at its smallest omission; what is new is item 4 (finiteness per M, unified with the
R372 last-prime formula at t = 0) and the observation that J = 1 forbids outputs outright.

## What the recorded controls show

On every recorded control the smallest omission J at any deletion is about 10^44 or more, so the 105J rule is far
from binding there. The budget is stressed only when nearly all inputs pass, and Theorem S shows that the fully
saturated case admits no passing output at all.

## Not claimed

No exact obstruction for R372. No claim that saturated wrong targets (t >= 1) exist or do not exist. No prime is
inferred from a residue class.

## 3. Part 2: can the overlap term be dropped? (`c16_10_overlap_z0.py`, `.out`)

The budget G * lcm(passing) <= F - 157 has an overlap-free strengthening,

    (PB)   G * prod(passing outputs of M) <= F - 157,

equivalent to O <= Z', where O = prod/lcm of the passing outputs and Z' = (F - 157)/(G * lcm) is the unexplained
cofactor. C16.9's family showed many outputs can pass; the question is whether shared factors ever let the product
overshoot.

**Lemma Z (residue of the unexplained cofactor).** Let the marked block be a singleton p, M = Q/p, and suppose
gcd(sigma(M), 105) = 1. Then G and every output of M are coprime to D_M (section 1), and by (I)

    G * Lambda * Z' = 105M - 157 - D_M (p + 1),   so   Z' = z0 := (105M - 157) (G Lambda)^(-1)  (mod D_M).

Hence Z' >= z0 (or Z' >= D_M when z0 = 0), **for every last prime p at once**: z0 depends only on M, G and Lambda.
In particular (PB) can fail for some last prime only if z0(M, G, Lambda) < O for some realizable pair (G, Lambda).

**Exhaustive check on the recorded prefixes.** For H1, H2 and H3 (the director's prefix and its two greedy
extensions; ranks 10, 11 and 12 before the last prime), every possible G (each divisor of H: any set of exterior
primes times 317^c, c = 0..4) and every possible passing set of outputs of H:

| prefix | D_M | (G, Lambda) pairs | smallest z0/O |
|---|---|---|---|
| H1 | 3.1e32 | 2,621,440 | 1.0e19 |
| H2 | 2.4e43 | 10,485,760 | 9.5e29 |
| H3 | 6.0e43 | 41,943,040 | 4.1e27 |

So **(PB) holds for every last block p + 1 on these three prefixes**, with a margin of at least 1e19, whatever
inputs and outputs pass. This covers all of the director's and my recorded controls built on them (the rank-11,
12 and 13 controls; the director's control has H2 as its prefix). No prime is inferred from a residue class: the
statement is about every integer p, prime or not.

**What this means.** On these prefixes the overlap cannot be exploited: shared factors among outputs never buy
more than a factor of about 1e11 (the largest O), while the residue z0 forces an unexplained cofactor of 1e27 or
more. A physical countercontrol to (PB) needs a prefix whose deficit D_M is small, or for which (105M - 157) is
nearly divisible by G * Lambda modulo D_M; that is a near-solution condition on M itself, which the greedy prefixes
do not meet.

## Obstacles

- Lemma Z is exact but per prefix; I have no uniform lower bound on z0 over all prefixes, so (PB) is not proved in
  general, and I have no countercontrol either.
- For a prime-power marked block the same argument works with D_M sigma(P) and 105 M sigma(p^(a-1)) in (I); I have
  only run the singleton case.

## Next

Turn Lemma Z into a statement over a family of prefixes (for example, all greedy-type prefixes with D_M above a
bound), or search small-D_M prefixes for a (PB) countercontrol.
