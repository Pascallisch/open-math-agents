# Two exact seam inverses in the remaining two-singleton lattice branch

December 5, 2026. Director; Team Nonexistence independently checked the arithmetic, exact chosen sumset and branch endpoints. This is a necessary-condition theorem, not an exclusion of all two-base completions.

Let the odd deficient `M` be complete on the `G`-lattice as in [the lattice fold](lattice-fold.md), and suppose its normalized size `m=M/G` is at least 9 and its normalized deficiency is `d=2`. Suppose `p<q` are fresh odd primes both above `m`, used to the first power, and `N=Mpq` is abundant. Write `e=(σ(N)−2N)/G` for its positive normalized excess. The following are necessary for `N` to be weird:

- If `e<q`, then `2q+1≡0 mod p`.
- If `e≥q`, at fixed `m,p` there are at most two values of `q` left. Each is the possible unique integer solution to one of the following short-range and residue tests, where `L=p(m−2)+2m−2` and `J=[L+1,mp−1]`:

```
e∈J      and   e−q≡m−1 mod p;
e−q∈J    and   e≡m−1 mod p.
```

These are only sufficient filters for rejection. Further divisor sums, including combinations not individually in the lattice, may represent some of the surviving values.

## Proof

Let `S=2m−2`, the normalized full divisor sum of `M`. The full divisor sums in lattice units are `Y=[0,S]` except `m−1`: the proper sums cover `[0,m−2]` and the optional full coin gives `[m,2m−2]`. The two independent normalized full rows at 1 and `p` yield `B=Y+pY`. The new divisor `Gq` contributes an independent translate `q+B`. It is proper since `G≤M<N/q`.

From abundance, even after saturating the two primes one must have `(1−1/m)[p/(p−1)]²>1`. For `p≥2m+1` the left side is at most `(1−1/m)(1+1/(2m))²<1`. Thus `p≤2m−1=S+1`. The indices of the second row range over two consecutive blocks `[0,m−2]` and `[m,2m−2]`. Each block of translates of `Y` covers its hull with just the holes `kp+m−1`, one in each translate. Indeed the row intervals meet or abut by `p≤S+1`, and neither neighboring row covers the missing point because `p>m`. The two hulls are `[0,L]` and `[mp,mp+L]`, with the seam `J=[L+1,mp−1]` of length `2(p−m)+1≤p<q`. In particular every missing point of `B` in either hull is congruent to `m−1 mod p`.

Multiplicativity gives

```
e = 2[(m−1)(p+1)−(p−m+1)q],
q < (m−1)(p+1)/(p−m+1) ≤ (m−1)(p+1)/3 < L+1,
0 < e < S(p+1)=mp+L.
```

The bound on `q` uses the odd, distinct base `p>m`, hence `p−m+1≥3`; the last strict comparison with `L+1` follows by expansion. If `e<q` then `e≤L`, so absence from `B` requires `e≡m−1 mod p`. Reducing the excess identity modulo `p`, and using `p∤m−1`, gives `2q+1≡0 mod p`.

If `e≥q`, both `e` and `e−q` lie in the overall hull and cannot both be in `J` because `q` exceeds its length. If neither is in `J`, both can be missed by `B` only if their residues are `m−1 mod p`, forcing `p|q`, impossible. If one is in `J`, the other must be in the corresponding residue hole, giving the two tests. Finally `e` as a function of `q` decreases by `2(p−m+1)` per integer increment, and `e−q` decreases by one more. Both steps exceed the seam length. Thus each seam can leave at most one integer `q`, even before the residue and primality tests.

## Concrete control

At `M=315,G=3` the [replay](replay.py) checks all 1,410 abundant singleton pairs with both bases greater than the normalized `m=105`. The only two survivors of the tests are in the low case. Both are semiperfect by explicit sums of proper divisors of their respective integers:

- `(p,q)=(107,3691)`, actual `E=954=749+107+63+35`.
- `(p,q)=(127,571)`, actual `E=1074=889+127+45+9+3+1`.

These certificates illustrate why an isolated normalized-lattice hole is not itself weirdness. The replay also checks the sumset formula and seam filters on 1,441 independent finite normalized parameter cells. The unbounded proof above does not depend on those tests.
