# An exponent-dependent deficit barrier at the excess-42 core

December 5, 2026. Director; Team Existence independently checked the local moduli, precursor minima and exact thresholds. This result applies at all ranks in the [specified excess-42 seed](../hundredtwentythird/excess42.md), not to arbitrary odd weird numbers.

Suppose `416σ(V)−465V=7` and all primes of `V` exceed 42. Write `V=Up^a` with `p` a fresh prime, and define `D=465U−416σ(U)`. The following necessary conditions hold for any such block deletion, including the largest block.

| Deleted block | Necessary normalized precursor deficit |
|---|---:|
| `p²` | `D≥591127529` |
| `p^a`, `a≥3` | `D≥4210224079` |

In particular the last completion must use a singleton if its normalized deficit is below 591127529. These are necessary, not constructive, bounds.

## Integer identities and the singleton route

Write `A=465U`, `S=416σ(U)`, `Σ=1+p+⋯+p^(a−1)` and `T=A−Dp`. Multiplicativity gives

```
TΣ=D+7,
A=T σ(p^a)−7p,
S=T p^a−7(p−1).
```

Necessarily `D>0`, since `D≤0` would force `SΣ−D p^a≥S>7`. Thus `T>0`. The equation makes `σ(V)` a unit at 3,5,7,31 and `gcd(V,σ(V))=1`. Since every base of `U` exceeds 42, it follows that `gcd(A,S)=gcd(D,T)=1`. Both `A,D` are odd, hence `T` is even. At the factors of 465, reducing `T=A−Dp` shows that it is a unit. If 7 divided `T`, then 7 would also divide `D` by the first identity, so `T` is coprime to `3·5·7·31`.

When `a=1` the exact inverse is `p+1=(465U−7)/D`. Thus a deficient precursor gives at most one singleton candidate, which must be an integer prime, fresh and greater than 42. Equivalently the necessary residue classes are `p≡−7D⁻¹ mod416` and `p≡−7D⁻¹−1 mod465`; both inverses exist because `D` is coprime to `416·465` by the equation for `U` and the output units. The quotient and the exact sigma check must still pass.

## The repeated terminal square

For `a=2` the identities require `T(p²+p+1)≡7p mod465` and `T p²≡7(p−1) mod416`. For the 22 even integers `2≤T<104` coprime to `3·5·7·31`, the first obstructing modulus among 3,5,31,32,13 is as follows (only unit residues of `p` are tested):

| Modulus | Rejected `T` |
|---:|---|
| 3 | 4,16,22,34,46,52,58,64,76,82,88,94 |
| 5 | 26,86 |
| 31 | 8,38,44,68,92 |
| 32 | none |
| 13 | 2,32,74 |

Thus `T≥104`. A solution with `a=2` also requires `p≡2 mod3` (the other unit class makes `σ(p²)` divisible by 3). Therefore `σ(U)≡2 mod3`. The necessary nonsquare residue `V≡11 mod13` implies that `U` is a quadratic nonresidue there too.

We already know `ω(U)≥6`, and any singleton base must avoid `−1` modulo 3,5,7,31. The first seven eligible singleton primes are `43,67,73,103,127,151,157`; the cheapest permissible repeated block is `47²` because `43²` is prohibited modulo 3 and `43³>47²`. The next possible repeated block costs at least `53²`. If `U` is squarefree, its rank is odd from `σ(U)≡2 mod3`, so it has at least seven bases. If at least two blocks repeat, use `47⁴` times the four cheapest singleton prices as a lower bound, a valid relaxation even if there are fewer than four singletons because a repeated block costs more than any of those four. If exactly one block repeats and its rank is at least seven, use `47²` and the six cheapest singletons. All three lower bounds exceed `U_* = 47²·43·67·73·103·151 = 7225634778601`. In the remaining case of one repeated block and five singletons, any repeated block costing at least `53²` again gives more than `U_*`. If the repeated block is `47²`, taking the first five singleton primes gives a quadratic residue mod13, so at least the next smallest product of five distinct allowed singleton bases is necessary, obtained by replacing `127` by `151`. Hence `U≥U_*`.

Now `p=(D+7)/T−1`, so `A=D((D+7)/T−1)+T`. As `104≤T≤(D+7)/44`, this expression is decreasing in `T` on the feasible interval: subtracting its value at 104 gives `(T−104)(1−D(D+7)/(104T))≤0`. Thus

```
D²−97D+10816 ≥ 104·465·U_*.
```

Its left side is increasing throughout the feasible interval. The signed differences at the consecutive odd values `591127527,591127529` are `−2055367934,309141984`, respectively. This proves the first bound.

## All higher terminal exponents

For any `U` with at least six bases, the six cheapest permissible blocks are the six cheapest allowed singleton primes; every repeated block exceeds the sixth. Thus `U≥U₀=415416757303`. If `a≥3`, then `Σ≥p²+p+1` and `Σ≥1893`. Consequently `X=⌊(D+7)/2⌋` bounds `p²+p+1` above and `T≤⌊(D+7)/1893⌋`. Since `A=Dp+T`,

```
D ⌊(√(4X−3)−1)/2⌋ + ⌊(D+7)/1893⌋ ≥ 465 U₀.
```

The integer function on the left is nondecreasing. Evaluating two consecutive odd values excludes all `D<4210224079`. [Replay](terminal42.py) checks the local residue table, exact minima and integer comparisons.
