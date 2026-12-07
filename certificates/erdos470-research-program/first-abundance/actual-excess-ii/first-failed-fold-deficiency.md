# The same-prefix obstruction at the first failed fold

7 December 2026. The director requested the rank-free obstruction for the sparse fixed prefix H_b. The proper center, old-height restrictions and T_b bounds are Nonexistence I's prior audit; the gap-ten refinement and two/three-tail transfer were proposed by the director and checked in `sparse-prefix-three-tail-audit.md`. This note uses the same physical prefix, remaining cofactor and true excess throughout. It does not assert an odd weird input exists.

Let H be the fixed prefix in that audit, g=954, and consider a divisibility-minimal odd weird multiple N of H with actual E≥g. The old-height result writes N=H_b times distinct fresh prime-power blocks, with H_b=(H/x)x^b, b≥1, and the 5- and 7-blocks fixed at height one. Put the exterior bases in increasing order. Start with the proper center [g,s(H_b)−g] and use the audited gap-ten fold. Since E≥g and E≤s(N)−g, if every fold succeeded N would be semiperfect. Thus at some first failure of the *sufficient gap-ten test*, the preceding prefix P is a proper multiple of H_b, the next exterior prime is q, and

    10q > s(P)−1907 = P−d−1907,   d=2P−σ(P)>0.              (1)

Failure of this sufficient test does not by itself prove the actual fold fails. Minimality gives deficiency of P and every proper intermediate H-multiple. The proper center and gap≤10 survive at P by the preceding successful folds.

Write N=PR, with R the product of all remaining fresh full prime-power blocks, starting with q, and n=ω(R). Since P contains the fixed 3², 5 and 7 blocks, 3|P, 12|σ(P), and P is odd. Hence

    d≡6 (mod 12),       E≡6 (mod 12).                       (2)

The exact true-excess relation is

    E=σ(P)σ(R)−2PR,     E≡−2PR (mod σ(R)).                   (3)

Saturating the same remaining blocks, Bernoulli gives the strictly stronger actual-E inequality

    Σ_(r|R) 1/r > (dR+E)/(2PR+E) > d/(2P).                 (4)

All r|R are at least q, so n/q exceeds the middle term. In particular, from (1),

    n > qd/(2P) > d(P−d−1907)/(20P).                       (5)

These inequalities are rank-free, and do not use the complete-low-fringe hypothesis in `nonexistence/sparse-tail-first-abundance.md`. That theorem is an earlier sufficient semiperfection criterion, assumes all positive D-multiples below g are represented, and uses a reciprocal suffix bound to keep *every* fold successful. Here the H fringe actually misses the positive multiples 312,630,942,948. We instead retain E≥g, stop at a first failed sufficient test, and constrain the true deficiency of that very same prefix. The reciprocal step itself is related to the earlier lemma and is not claimed as new.

Because H|P, monotonicity of the abundancy index implies d/P≤d(H)/H, and P≥H. The exact H arithmetic gives

    (d+1907)/P ≤ (d(H)+1907)/H < 10^(−16).                 (6)

Therefore (5) implies n>d(1−10^(−16))/20, in particular

    d<21n,  with d≡6 mod 12.                                (7)

There must be at least two remaining exterior bases. If n=1, minimality makes N the first nondeficient power q^a after P, and the already-proved unrestricted terminal-prime theorem applies: P has the proper center, P≥64g² and d≥6, so E≥g would make N semiperfect. More precisely, for n≤10^14, (6) and integrality sharpen (7) to d≤20n. Thus for n=2 the only possible d are 6,18,30; for n=3 they are 6,18,30,42,54. These are necessary restrictions at the first failure, not claims that the values occur.

The actual excess in (4) supplies another same-cofactor restriction. If n≤10^14, then q>10^17>n by the previously certified exterior-prime lower bound, so rearranging (4) and (1) yields

    10(q−n)E < R[(20n−d)P+d(d+1907)].                      (8)

Equation (3), E≡6 mod12, E≥954 and (8) must hold simultaneously. No independent force is claimed from (8) alone; it can be weak when R is large.

## Shared-supplier consequence and its limit

Suppose m|gcd(P,σ(P)), gcd(m,6)=1. Then 6m|d by (2), and (7) rules out this first failure whenever m≥ceil(7n/2). In particular, a large input prime already appearing in σ(P) can exclude a whole interval of suffix ranks at once. This is conditional on such a shared supplier: exact arithmetic for the genuine deficient prefix H gives gcd(2H,σ(H))=6, so no larger common divisor is automatic even at the starting prefix.

At the other extreme, if the first failure occurs immediately at P=H_b, the prior audit proves d(H_b)≥d(H)=146728917395267749377485995945664779655561298. Hence (7) forces at least

    6987091304536559494165999806936418078836253

remaining distinct exterior bases. This bound is conditional on an actual minimal weird N and E≥954; it is not an exclusion at arbitrary later prefixes, where d can decrease. `first-failed-fold-deficiency.py` verifies the constants, gcd and small-n residue lists. The argument uses no new numerical sweep or external filing.
