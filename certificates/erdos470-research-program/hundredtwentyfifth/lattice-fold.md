# Divisor-sum coverage after restricting to the excess lattice

December 5, 2026. Director, independently checked by Team Nonexistence. This argument uses only the residue class containing the actual excess, so it does not require a center in all integer divisor sums.

Let `G` divide `M` and `σ(M)`, put `m=M/G` and `b=(σ(M)−M)/G`, and suppose all of `G[0,b]` is represented by proper-divisor subset sums of `M`. Call this **complete on the G-lattice**. Since a unitary extension has both its integer and its divisor sum divisible by `G`, its excess is always a multiple of `G`. Thus any abundant extension with this completeness is semiperfect, regardless of holes in other classes.

## Arbitrary powers of a fresh prime

For a fresh prime `p`, the sufficient conditions

```
p≤b+1,     m≤(p+1)b+1
```

preserve completeness for `Mp^a` at every `a≥1`, with no deficiency or abundance requirement. In normalized units, first use only proper rows `p^j[0,b]`, `0≤j≤a`, represented on disjoint sets of divisors. They fill `[0,b(1+p+⋯+p^a)]`: the `j`-th step fits since `b∑_{i<j}p^i+1≥p^j` by `b≥p−1`. The unused full old coins, at levels `0≤j<a`, are `mp^j`. Even the largest fits before any such coin is added:

```
b∑_{j=0}^a p^j +1 ≥ (p+1)b p^(a−1) + p^(a−1) ≥ mp^(a−1).
```

The first inequality uses `b∑_{j=0}^{a−2}p^j+1≥p^(a−1)`, valid also at `a=1` with an empty sum. Adding these unused coins gives every normalized value through the new proper sum.

**One-block completion theorem.** If `M` is deficient and an odd fresh `p` gives an abundant `Mp^a`, completeness holds at that exponent without imposing both sufficient conditions separately. Let `d=m−b>0`. Since the new index is bounded above by `(2−d/m)p/(p−1)`, abundance forces `pd<2m`. For `d≥2`, if `p≥b+2=m−d+2`, then `pd−2m≥(d−2)(m−d)≥0`, impossible. Also `pb> (p−2)m≥m`, so the second soft condition holds. For `d=1`, the full old lattice sums are exactly the interval `[0,2m−1]`: adding the optional coin `m` to `[0,m−1]` abuts. Since `p<2m`, all lower full rows and the last proper row of the power fold by the same interval-length rule. Their rationalized endpoint is exactly the new normalized proper sum. Thus every abundant one-prime-power completion is semiperfect.

One may also iterate the soft conditions across arbitrarily many distinct fresh bases. If a candidate first fails such a fold at its last fresh base, the one-block theorem already handles that last base. If it fails with more bases left, the failure concerns only the stated sufficient tests, not the impossibility of a different representation.

## Repeated powers of a prime already in the core

The row proof generalizes. Suppose `q` occurs to exact exponent `e₀` in `M`, and let `Q=q^(e₀+1)`. Replace that exponent by `(n+1)(e₀+1)−1`. The divisor levels now split into disjoint consecutive blocks of length `e₀+1`, each a `Q^j` scaled copy of the old divisor set. Only the last largest coin is improper. Both the new integer and its divisor sum are divisible by `G` (the divisor sum is `σ(M)(1+Q+⋯+Q^n)`). Therefore the same proof with `Q` in place of `p` preserves completeness whenever `Q≤b+1` and `m≤(Q+1)b+1`.

For the [gap-two core](../hundredtwentythird/output-alignment.md) `M=5·3^a`, `G=3`, we have `m=5·3^(a−1)` and `b=4·3^(a−1)−1`. When `a≥3`, `Q=25` satisfies these inequalities. Consequently **every `3^a5^c` with `a≥3` and odd `c≥1` is complete on the 3-lattice**, and so are its fresh extensions satisfying the soft inequalities at each block. This statement concerns the proper sums, not a claim that every such integer is abundant.

## Two fresh bases at a first failure

Suppose `M` is odd and deficient, has least prime 3, and has even `σ(M)`. Suppose `m≥9` and exactly two fresh bases `p<q` remain at the first failed soft fold, at arbitrary positive exponents. Because `3|M`, its proper divisor `M/3` gives `b≥m/3`. Hence `m≤(p+1)b+1` is automatic, so failure forces `p≥m−d+2`. Saturation of both bases yields

```
2 < (2−d/m) p/(p−1) · q/(q−1) ≤ (2−d/m)(p+1)/(p−1),
therefore d(p+1)<4m.
```

Here use `q≥p+2` for the final inequality (even `q≥p+1` suffices). As `G` is odd and `σ(M)` even, `d` is even. If `d≥6`, then

```
d(m−d+3)−4m = (d−4)m−d(d−3) ≥ d(d−6)/2 ≥0
```

by `m≥3d/2` from the same lower bound on `b`, a contradiction. If `d=4`, then `p≥m−2` and `q≥m+2`, since odd `m` divides `M` and cannot be a fresh prime. Comparing the saturated index to two reduces to

```
(m−2)^2(m+2) − m(m−3)(m+1) = 8−m <0.
```

This also forbids abundance. Thus the only remaining two-base first-failure case is `d=2`, where `p≥m+2`. This is a structural reduction, not an exclusion of that remaining case.
