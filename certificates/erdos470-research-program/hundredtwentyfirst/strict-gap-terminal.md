# A uniform center transfer at a strict divisor gap

5 December 2026. Director, with independent checks by Team Nonexistence. This is a sufficient criterion for genuine divisor-subset coverage across an unrestricted fresh prime power. It does not bound the center or gap of an arbitrary deficient integer.

Write `s(m)=σ(m)−m`, `D(m)=2m−σ(m)`, and `X(m)` for the set of all distinct-proper-divisor subset sums, including 0 and `s(m)`. Let `δ(m)` be its maximum consecutive gap. A center of radius `F≥1` means that all integers in `[F,s(m)−F]` are in `X(m)`, with the interval nonempty. Throughout `m>1` is deficient, and `p` is a fresh prime.

**Local transfer.** Either of the following tests suffices for `mp^a` to have the same center radius for all `a≥1`.

1. `pδ(m)≤s(m)−2F+1` and `ps(m)−2F+1≥m`.
2. `D(m)+2F−1≤p≤s(m)−2F+1` and `pδ(m)≤σ(m)−2F+1`.

In either case `δ(mp^a)≤δ(m)`. In particular, the new number is semiperfect if it is abundant and its exact excess is at least `F`.

**Strict-gap corollary.** Suppose `D=D(m)≥3`, `δ(m)<D`, and `m≥D(D+2F)`. Then both conclusions hold for every fresh odd prime `p` with `pD<2m`, at every exponent. This includes every single-block abundant extension, since `D(mp^a)=p^aD−σ(m)(1+p+⋯+p^{a−1})≤0` can occur only if `pD<2m`. The corollary excludes every such abundant extension with excess at least `F`. It makes no assertion about the smaller positive excesses.

## Proof of the two tests

Use the elementary interval rule: adding an integer interval of cardinality `L` to a finite ordered set with maximum gap at most `L` fills the interval between the summed endpoints. Also, removing the coin 1 from `X(m)` gives a set `X₀` with maximum gap at most `δ(m)+1`: the open interior of a gap between two elements of `X₀` can gain at most its first integer when passing to `X₀ ∪ (1+X₀)`.

For test 1, first use only the `a+1` rows `p^j X(m)`, `0≤j≤a`. Starting with the old center, the previous rows' interval has cardinality `s(m)(1+⋯+p^{j−1})−2F+1`. This is at least `p^{j−1}(s(m)−2F+1)≥p^jδ(m)`. The interval rule therefore gives `[F,s(m)(1+⋯+p^a)−F]`. The unused proper coins are `m p^j`, `0≤j<a`. The resulting interval has cardinality at least `p^{a−1}(ps(m)−2F+1)≥mp^{a−1}`. Insert those coins one by one, using the rule for the two-element set consisting of 0 and each new coin. The endpoints become precisely `F` and `s(mp^a)−F`.

For test 2 set `n=mp^{a−1}` and use induction from `X(n)`. Two distinct unused proper coins of `mp^a` are `p^a` and `n`. We have

- `p^a≤s(n)−2F+1` from `s(n)≥p^{a−1}s(m)` and the upper bound on `p`.
- `p^a≥D(n)+2F−1` from `D(n)≤p^{a−1}D(m)` and the lower bound on `p`.

The first inequality connects the two intervals coming from optional `p^a`. The second lets its extension cross the shift by `n`, since `n = s(n)+D(n)`. Thus the connected interval after both coins is `[F,σ(n)+p^a−F]`. Now add the disjoint top-row coins from `p^a X₀`. Their gap is at most `p^a(δ(m)+1)`. This is no greater than the current cardinality by `p^aδ(m)≤σ(n)−2F+1`, which in turn follows from `pδ(m)≤σ(m)−2F+1`. The right endpoint is `σ(n)+p^a s(m)−F=s(mp^a)−F`.

For both tests, `X(mp^a)` contains all of `X(m)` and the center just constructed. Hence gaps at the lower end `[0,F]` are at most `δ(m)`, and the upper end follows by complementing proper divisors. For an abundant number `u=mp^a` with excess `E≥F`, `s(u)−E=u>F`. Thus `E` is represented and its complement sums to `u`.

## Uniform inequalities

Put `T=D+2F` and use `m≥DT` and `δ(m)≤D−1`. If `p≤T−1`, then `pδ(m)≤(T−1)(D−1)≤s(m)−2F+1`. Also `ps(m)−2F+1≥3(m−D)−2F+1≥m`. Otherwise `p≥T−1`, and the sufficient inequalities for test 2 follow from

```
p < 2m/D <= m-D-2F+1,
pδ(m) < (2m/D)(D-1) <= 2m-2(D+2F) <= σ(m)-2F+1.
```

For the first line use `m(1−2/D)≥(D−2)T≥T`. The abundance restriction follows equally from `D(mp^a)=D+(p^a−1)(D−σ(m)/(p−1))`.

## Unrestricted sequences of fresh blocks

Whenever one of the two exact local tests holds at each deficient predecessor, use the original bound on `δ` and the same `F` at every stage, regardless of rank or exponents. Any terminal abundant stage with `E≥F` is therefore semiperfect. The tests by themselves do not establish coverage across the first block that fails both. Nor does primitive abundance furnish the initial center: squarefree strictly primitive abundant integers can have arbitrarily large least prime, as shown in the source scout's neighboring report. The relevant open task is finding a controlled **relative** center or a minimal-counterexample argument that prevents both tests from failing at the final crossing.

### Nearly halving the first-failure deficiency bound

Let `g≥max(2,δ(m))` be an integer and `T=D+2F`. Let `r≥1` fresh distinct prime bases remain in increasing order from `p`, at unrestricted exponents. Suppose `m≥(g+1)T`. If both local tests fail at `p`, then `p>2m/g−T`. In fact, put `A=s(m)−2F+1=m−T+1`. Every `p≤T−1` passes test 1 since `pδ≤g(T−1)≤A` and `ps−2F+1≥m` for odd `p`. For `T−1≤p≤2m/g−T`, test 2 passes, since `p≤A` and `pδ≤2m−gT≤σ(m)−2F+1`. This argument does not assume `δ<D`.

Abundance of the final extension, by replacing every index factor by its upper limit and then comparing bases to `p,p+1,…,p+r−1`, requires

```
2m < σ(m)(p+r−1)/(p−1),
Dp < 2mr−D(r−1) ≤ 2mr.
```

If in addition `2m≥gT(rg+1)`, these inequalities imply `D<rg/(1−gT/(2m))≤rg+1`, hence `D≤rg`. More precisely the exact threshold floor for the second test can be used in place of `2m/g−T`. This is a failure restriction for the two tests here, not for the earlier one-test fold. In a centered lattice family where `D` is a positive multiple of `g`, these hypotheses reduce the normalized possibilities to `D/g≤r`; the older single-row argument can leave up to `2r−1`. Neither bound alone controls the leftover low-deficiency case, nor does either prevent the absence of a suitable predecessor center.

For a unitary extension of seed `906465` with `g=210`, Duet's forbidden-prime lemma rules out normalized `D/g` divisible by `2,3,7`. At a first failure of these two tests with at most four remaining bases and the stated size hypotheses, `D=210` is forced. In particular, `D=1050` cannot be the location of such a failure, without proving comparability of its remaining bases. This does not by itself close all completions starting at `D=1050`: it certifies that the first fresh block can be folded, not that all subsequent blocks can.

This generalizes the reserved-coin proof for a specific square supplier in [the prior literature note](../literature/output-prime-multiplicity.md), by adding the alternative small-base fold, retaining a single radius at all high powers, and tracking the gap for iteration. A novelty claim against the published literature has not been made.
