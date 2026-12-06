# Signed-deficit bundle thresholds: independent calculation

Scope: the first-abundance pair/triple repair and iteration in `twohundredthird/multirow-repair.md`, with its existing sole-output-3 starter profile, residue facts and excess-six exclusion. The numerical bundle inequalities below are independently recomputed. The exact modular mask certificate is an additional input; in particular the long-range five-free floor δ≥8898 is conditional on the claimed exclusion of every smaller negative normalized shift in that branch. This note does not independently certify that long-range exclusion.

At any failed fold let δ=2K−σ(K), let C be a proven lower bound for δ/2, and retain W>499K/500, g≤26, p>5000, and the other hypotheses from the bundle proof. For m remaining primes, with x=K/p, y=K/u, z=K/v and β=500/499,

    x+(m−1)y > C,            x < Δβ,
    x+y+(m−2)z > C.

These follow from abundance, δ≥2C, ordered primes and the failed-fold inequality. As before, every restored base is deficient in a weird candidate and inherits the profile; the same branch-specific deficit floor must hold at every later failure for iteration.

## Pair repair

For Δ=2, the inequalities imply

    y > (C−2β)/(m−1).

If the right side is ≥β, the strict inequality y>β gives u<W; also p≤u<W and x+y>2β, so the two-prime seed and pu row join. With C=33 this works through m=31: (33−1000/499)/30=15467/14970>500/499. At m=32 the same scalar estimate no longer forces u<W. Thus, **conditional on the five-present floor δ≥66**, every failed fold has at least 32 remaining primes. Using the previously established five small and seven prior exterior primes gives at least 44 distinct prime factors.

For Δ=3 with p≤W/2, retain the exact ratio ρ=W/K>499/500. Then 2/ρ≤x<3/ρ. The reciprocal inequality gives y>(C−x)/(m−1). If Cρ≥m+2, then y>1/ρ, so u<W. Moreover x+y>2/ρ+(C−2/ρ)/(m−1)>3/ρ≥3K/s, so the pu row joins. This sufficient estimate works through m=30 for C=33, m=216 for C=219 and m=4438 for C=4449. It is not the bottleneck in the overall Δ=3 thresholds below.

## Triple repair for Δ=3 and p>W/2

Here x<2β. As in the original bundle proof, the first three primes have u,v<W if

    (C−4β)/(m−2) ≥ β.                                      (1)

The strict inequalities in the reciprocal bounds make equality sufficient. Once the first-degree rows join, the largest pair uv joins if

    y+z+yz/x > 3β.                                         (2)

For fixed x, ordered coordinates and x+y+(m−2)z>C give the lower bound 2c+c²/x, where c=(C−x)/(m−1). This is decreasing in x and m, so it suffices to set x=2β and use the largest m. The cited proof of the minimization remains valid: for y≥c with y≤x, the derivative of the relaxed expression is ≥1−2/(m−2)>0. Condition (1) additionally ensures the optional u,v seed coins fit. Pair rows other than uv are no larger, and the top puv row joins because x+y+z≥3z>3β. Restoring the full proper-center and iterating is exactly as in the audited bundle proof.

Exact thresholds, from `python3 first-abundance/signed-deficit-bundle-check.py`:

| Deficit hypothesis | C | Δ=2 pair | Δ=3 pair if p≤W/2 | Δ=3 triple, both conditions |
|---|---:|---:|---:|---:|
| Common floor δ≥66 | 33 | 31 | 30 | 27 |
| Five-free intermediate floor δ≥438 | 219 | 217 | 216 | 187 |
| Five-free long-catalogue floor δ≥8898 | 4449 | 4439 | 4438 | 3819 |

Each entry is the largest m certified by these sufficient scalar inequalities; it is not a proved upper limit on all possible bundle repairs. In particular, Δ=3 is guaranteed through the triple-column threshold because the pair column is larger.

For the long-catalogue case, at m=3819 the lower bound in (2) is

    21868860776601 / 7273984876000 > 1500/499.

At m=3820 its corresponding value is

    21873298878601 / 7277795739000 < 1500/499.

Thus the exact displayed optimization establishes 3819 but cannot establish 3820; this is not a counterexample. Condition (1) also holds at m=3819. For the common floor, the analogous triple boundary is m=27, where the bound is 1043512089/337324000>1500/499; it fails this test at 28.

Consequently, **conditional on the long five-free floor δ≥8898 at every failed fold**, Δ=3 repair works through 3819 suffix primes, so at least 3820 are required. With the previously established ten small and seven prior exterior primes, the rank is at least 3837. The shorter intermediate five-free floor δ≥438 already gives m≥188 and rank at least 205. These are branch-specific reductions, not a general result for other odd output sets.

## Certificate distinction

The initial `signed-catalogue.out` explicitly reports no compatible mask at d=−7, and its shifts through −71 contain no five-free survivor in the independent branch-filter replay described in the companion report. Normalized negative shift d means δ=−6d, and allowed d are coprime to 6. The stated much stronger d=−1483 five-free first survivor and hence δ≥8898 require the expanded modular run and must not be inferred from the displayed ±71 output alone. Likewise, the existence of a compatible mask at a shift is only compatibility, not construction of an integer with that deficit.
