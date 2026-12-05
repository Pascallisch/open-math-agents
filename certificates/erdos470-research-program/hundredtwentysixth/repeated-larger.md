# The larger repeated prime is semiperfect when the smaller prime is a singleton

December 5, 2026. Director, with independent exact endpoint and row checks by Team Nonexistence. No congruence restriction on the smaller prime is needed.

Let the odd deficient `M` of normalized size `m=M/G≥9` be complete on the `G`-lattice with normalized deficit two. Let `m<p<q` be fresh odd primes, with `p` used once. Suppose `Mpq` is strictly deficient but `Mpq^b` is abundant for some `b≥2`. Then `Mpq²` is semiperfect, and every higher power inherits semiperfection.

Let `r=p−m+1≥3`. The normalized precursor `Mp` has size `mp` and deficit `2r`. Strict deficiency at exponent one and the upper limit for the repeated upper prime give

```
(m−1)(p+1)/r < q < mp/r.
```

These endpoints differ by exactly 1. Thus `τ=mp−rq` is an integer in `[1,r−1]`. Also `q>p` and `q<mp/r` give `r<m`, hence `p=m+r−1≥2r` since all quantities are integers. In particular `p≤2m−1`, so the old full subsets at 1 and `p` again yield `B=Y+pY` as in the [singleton seam theorem](../hundredtwentyfifth/two-singleton-seams.md). Its hull is `[0,S′]`, with `S′=2mp−2r`; the only broad seam is `[mp−2r+1,mp−1]`; all other holes have residue `m−1 mod p`.

At exponent two the normalized actual excess is

```
e₂=2τ(q+1)−2r,
e₂−j q−mp=(2τ−j−r)q+τ−2r.
```

Check both `e₂` and `e₂−j q`, choosing `j=2` when `τ≥2` and `j=1` when `τ=1`. Both are in `[0,S′]`: `e₂>0`, `S′−e₂=2(r−τ)q>0`, and the lower shifted value is positive by `q≥2r`. Neither lies in the broad seam. For `j=0,2`, the coefficient `2τ−j−r` is a nonzero odd integer. If positive, the offset from `mp` is at least `q+τ−2r>0`; if negative, it is at most `−q+τ−2r≤−2r`. For `j=1` when `τ=1`, the coefficient is `1−r≤−2` and gives the same negative conclusion. Hence both queries are inside one of the solid hull intervals of `B`. They cannot both be isolated holes because their residues differ by `j q` mod `p`. Choose a query which is represented. If it is the shifted one, add the independent packet `j Gq`, realized by scaling a proper-M lattice representation of `jG` up by `q`.

This represents the exact positive excess of `Mpq²` with distinct proper divisors. Scaling a semiperfect representation by further powers preserves semiperfection, so the same holds for all `b≥2`. The proof does not cover two repeated bases. In the opposite orientation (the smaller prime repeats but the larger is a singleton), a deficient singleton pair and eventual abundance force the larger singleton to exceed `2m−1`: applying the same open width-one interval with the primes exchanged, if the singleton is at most `2m−1` its `r≤m`, and the lower endpoint `(m−1)+m(m−1)/r` is at least `2m−2`. The required smaller odd prime cannot then be strictly smaller than the singleton.

## Remaining repeated-power window in the certified subclass

For the [certified initial-multiplier subclass](lattice-seam-repair.md), a weird completion by two distinct fresh bases at arbitrary positive exponents must have a first failed soft fold, since otherwise the last one-block fold applies. Thus the normalized precursor deficit is two. Its singleton pair must be strictly deficient, since a perfect subproduct or an abundant semiperfect singleton pair would already force semiperfection. With `k=p−m≥2` even, exact singleton deficiency and saturation at both primes require

```
(m−1)+m(m−1)/(k+1) < q < m+m(m−1)/k.
```

The width is `1+m(m−1)/(k(k+1))`. The upper-prime repetition with the lower one a singleton has now been excluded. The remaining possibilities are both exponents repeated, or smaller repetition with larger singleton `q>2m−1` in this window. The window itself is just a necessary condition, not an exclusion of those cases.
