# Three cubic-square crossings: exact two-block inversion

7 December 2026. Nonexistence II (Terra Medium), building on Thing 2 AE-T29's proved full-block bound and the High handoff `HIGH-TO-MEDIUM-three-crossings.md`. This is a conditional partial exclusion, not a proof that any row is physical or impossible. Thing 2's broader crossing census is not repeated here. The source of the strict-primitivity bound and the initial physical arithmetic is the handoff and its cited `marked-local-height-transfer.md` and checker.

Assume a physical odd square cofactor m, coprime to pq, in a strictly primitive abundant N=p³q²m, with I(m)=A/h, and the input identities and L from the handoff. The tree checks p,q prime, C>0, L=ceil(2hp³q²/C), and strict deficiency of N/p and N/q under that same I(m). These necessary conditions do not establish existence of m, all proper-divisor deficiency, weirdness, or the bound independently. The bound applies to each entire prime-power block of m; all its exponents are positive even integers.

For a reduced residual R=u/v, each prime divisor of v must be the base of an as-yet-unstripped block: the denominator of a product of I(t^b)=σ(t^b)/t^b divides the product of its block bases. Start with the least prime s dividing h; the root exponent ranges through every even a with σ(s^a)≤L. Factor the resulting denominator exactly and select its largest prime t. If t is p, q, or an already used base, or σ(t²)>L, close that branch. Otherwise branch over all even b with σ(t^b)≤L, and retain the exact reduced residual R·t^b/σ(t^b). Values below 1 close; equality would be a candidate needing further physical checks. No such equality occurred here. The tree makes no ordering assumption on the other prime bases.

| p | first s | initial exponents closed by forced t | first branches expanded | exact open two-block paths |
|---|---:|---|---:|---:|
| 3581 | 41 | 10 | 4 | 5 |
| 14897 | 5 | 22, 28 | 12 | 26 |
| 25229 | 13 | 16, 18 | 7 | 14 |

The five respective forced t values are 4499415031; 332207361361 and 22125996444329; 15798461357509 and 9468940004449. Each has σ(t²)>L. The 45 OPEN paths are precise residual obligations, not demonstrated physical survivors. Full denominator factorizations, each selected t, every allowed exponent b, and every reduced residual are frozen in `three-crossings-residual-tree.json`. They remain subject to all physical and weirdness conditions, including the previously proved marked-height restriction; no arbitrary depth or rank bound is assumed.

Reproduce with `python first-abundance/actual-excess-ii/three-crossings-residual-tree.py` and then `python first-abundance/actual-excess-ii/three-crossings-residual-verify.py` from research-race. The first uses the deterministic seven-base Miller–Rabin test for integers below 2^64; all recorded factor primes fall in range. The separately written verifier uses SymPy primality tests and direct geometric sums and verifies exhaustive exponent ranges and all arithmetic against the JSON. It passed. Both programs were authored in this lead, so this replay is not an independent human/agent review. The verifier checks the conditional tree, not the earlier proof of the full-block bound. Further progress requires factoring or otherwise constraining the open residuals, preserving used bases and arbitrary remaining height/rank.
