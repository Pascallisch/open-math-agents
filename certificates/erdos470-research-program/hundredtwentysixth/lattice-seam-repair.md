# Closing the high two-singleton seams with a scaled divisor row

December 5, 2026. Director. Team Nonexistence independently checked both high-seam exclusions, the low repairs and the row-spacing invariant. These results apply at arbitrary precursor rank in the two-singleton branch, not to two terminal bases with unrestricted exponents.

Use the setup of the [two-singleton seam theorem](../hundredtwentyfifth/two-singleton-seams.md): an odd lattice-complete deficient precursor `M`, normalized size `m=M/G≥9`, normalized deficiency two, and fresh primes `m<p<q` both used once. The actual normalized excess is positive and even:

```
r=p−m+1≥3 (odd),
e=E(Mpq)/G=2[(m−1)(p+1)−rq],
L=mp−2r,  J=[L+1,mp−1].
```

As proved there, `p≤2m−1`, and the chosen normalized sumset `B=Y+pY` from two independent full old divisor rows has hulls `[0,L]` and `[mp,mp+L]`, with only isolated holes congruent to `m−1 mod p` within each hull. Also `q+B` is available. At `e≥q`, a failure is possible only in the two seams described there.

## Neither high seam can survive

**Second seam, for every precursor in scope.** If `e−q=mp−t∈J` and `e≡m−1 mod p`, then `2≤t≤2r−2` is even. The residue condition gives `q=kp+t−r` for an integer `k`. On inserting this into the actual excess formula and using `p=m+r−1`, one obtains exactly

```
[(2r+1)k−m]p = r(2r−1−2t).
```

The rightmost factor is odd and nonzero. Its absolute value is at most `2r−3<p`, as `r≤m` and `p=m+r−1`; also `0<r<p`. This contradicts the primality of `p`.

**First seam, using an independent q-row.** If `e∈J` and `e−q≡m−1 mod p`, comparison with `L+1` in the exact excess formula gives `q≤(mp−1)/(2r)`. Since `q>p`, necessarily `m>2r`. Lattice completeness represents `2G` with proper divisors of `M`, because `2≤m−2`. Scale those divisors by `q` to obtain `2Gq` entirely in an independent row. The remaining normalized target satisfies

```
e−2q ≥ (mp−1)/(2r)−2r+2 ≥0,
e−2q ≤ mp−1−q < L.
```

The first inequality uses `2≤2r−1` and `mp>(2r)^2`, and the second uses `q>p≥2r−1`. Moreover `e−2q≠m−1 mod p`, because it differs from the known isolated-hole residue `e−q` by `−q`, nonzero mod `p`. Thus `e−2q∈B`. This proof needs no small prime factor of `m`: `2Gq` is a subset sum, not an individual divisor.

Thus **every abundant completion with `e≥q` is semiperfect** in the two-singleton branch. The low `e<q` branch can still fail the chosen lattice test and retains its necessary congruence `2q+1≡0 mod p`. No unconditional two-prime exclusion follows.

## Two ways to repair the low branch on the 3-lattice

Assume `G=3`. If the low seam is not already filled by `B`, then `e=kp+m−1` with `k≥0` even, and hence `E=3kp+3(m−1)`. The earlier bound `q<(m−1)(p+1)/r` with `r≥3` and `e<q` imply `3k<m`. The exact repair is

```
E = p(3k+1) + [3(m−1)−p].
```

If the proper sums of `M` contain `[7,s(M)−7]`, the coefficient is represented for `k≥2` because `7≤3k+1≤m`; for `k=0` use divisor 1. The second term is in `[m−2,2m−5]⊂[7,s(M)−7]` since `s(M)=3m−6` and `m≥9`. The two representations use disjoint proper-divisor rows at `p` and `1`. Therefore this small center suffices to exclude all weird singleton-pair completions in the branch.

There is a weaker target-only repair. Suppose no two proper-sum holes of `M` are at distance one or two, and just the single integer `p−3` is represented by proper divisors of `M`. Its reflection in `s(M)` also is and equals `3(m−1)−p`. For `k≥2`, the old coefficients `3k−1` and `3k+1` are in the old hull and cannot both be holes. The plus choice uses the preceding identity. The minus choice uses

```
E = p(3k−1) + M + (p−3).
```

Its full old coin `M` is independent of both proper rows. For `k=0` use the plus choice with 1. Thus an entire ordinary divisor-sum center can be replaced by this single membership condition plus hole spacing.

## Hole spacing survives the certified 3-lattice folds

Suppose an integer set `A` spans `[0,s]` and has no two holes at distance one or two. If `B` is finite with minimum 0 and maximum gap at most `s−1`, then `A+B` has the same hole-spacing property. For `t=1,2`, every possible starting point `x` with `x+t` in the new hull is in some interval `[b,b+s−t]`, `b∈B`; these intervals meet or abut by the gap bound. If both `x,x+t` were holes, the same translate of `A` would contain two such holes, impossible.

For a complete 3-lattice core with least prime 3, put `b=s/3≥3`. At any certified soft fold by a fresh odd `p` with `p≤b+1`, we have `2p≤s−1` and `p≥5`. Adding the ordinary proper rows `p^j X(M)` preserves spacing by the previous lemma, since their gap at most `2p^j` is at most `s∑_{i<j}p^i−1`. After these rows the interval span is at least `s p^a`; because `s≥M/3`, even the largest optional old full coin `M p^(a−1)` has size at most that span minus one. Adding the optional coins preserves spacing as well. The same proof applies to grouped exponent rows with multiplier `Q=25` when that multiplier satisfies the fold inequalities. Thus starting from the verified spacing of the `5·3^a` core with `b≥3`, this spacing persists through the specified folds. The extra requirement `p−3∈X(M)` at the eventual low seam is not automatic from spacing and is the remaining local proof obligation.

## A certified family where the low repair is automatic

Begin with `M₀=5·3^a`, `t=3^a`, whose ordinary proper center has radius `F=(3t−3)/2` by the [exact gap-two core calculation](../hundredtwentysecond/no-center-from-gap-two.md). Assume the first nontrivial row multiplier `Q` in a chain of certified 3-lattice folds satisfies `2Q≤t+1`. It may be a fresh odd prime or the grouped existing-prime multiplier 25 when allowed. Later row multipliers must satisfy the lattice fold inequalities but are not required to satisfy `2Q≤t+1`.

At the first fold, `s(M₀)−2F+1=t+1`, so the old centered interval is long enough to add each scaled proper row while retaining radius `F`, since its gaps are at most `2Q^j`. Also `Q≥5`, `s(M)≥M/3` and `F≤M/3`, so `Qs(M)−2F+1≥M`, enough for the full optional coins. After the first nontrivial fold the new `b=s(M)/3` is at least `(Q+1)b₀+m₀>2F+1`. Thus every later certified `Q≤b+1` satisfies `2Q≤3b−2F+1`, preserving the same ordinary radius. Hole spacing persists as above, and the increased normalized size satisfies `F≤m−2`.

For such a descendant, any abundant completion by two fresh singleton primes is semiperfect. If the first terminal base satisfies the soft fold, use the one-block lattice theorem (or semiperfection of the first prefix if already abundant). Otherwise the [two-base reduction](../hundredtwentyfifth/lattice-fold.md) forces normalized deficiency two with the smaller terminal base above `m`. Then `p−3∈[m−1,2m−4]⊂[F,s(M)−F]`, so the target-only low repair applies, and the high repair is unconditional. The assertion is restricted to this certified initial-multiplier subclass and singleton final bases. It does not cover repeated terminal powers or arbitrary first multipliers.

The [exact replay](replay.py) checks the former high seams in several formal normalized settings, including the prime `m=2053` where no small divisor was available but the scaled packet still works. It also replays real low repairs for `M=315` and verifies lattice completeness and spacing on several folded controls. A formal normalized setting is not a claimed realized precursor.
