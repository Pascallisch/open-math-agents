# The full proper-divisor fringe after adjoining a prime to a 3,5 core

Write `s(W)=σ(W)−W` and `P(W)` for the subset sums of the proper positive divisors of `W`. Let the full 3- and 5-part of an odd number be `H=3ᵃ5ᵇ`, with `a≥3,b≥2`. Set `G=gcd(H,σ(H))`. If `G>1`, **every weird completion of this exact core has at least `G` distinct primes greater than `s(H)−45`**. The exponents and rank of the rest of the integer are arbitrary, and the result also holds for imprimitive inputs.

In the infinite classes `4·5ʲ | a+1` and `2·3ʲ | b+1`, `j≥1`, the guaranteed count is at least `15^(j+1)+1`. Equality `G=15^(j+1)` holds at the least exponents in each class. Thus both the number of required exterior primes and their minimum size grow. The statement concerns the **exact** 3- and 5-exponents of the completed integer. [Original 3,5 rectangle](fixed-support-review.md) · [Prior fixed-power exterior test](two-fixed-powers-exterior-gap.md)

## A single fresh prime up to almost the entire proper sum

The known 3,5 rectangle has all proper sums from zero to `s(H)` except `F={2,7,11,22}` and their reflections. At any accepted prefix `W` maintain that every omission is among `F` and `s−F`, where `s=s(W)`. In particular `[23,s−23]` is represented and no two omissions have distance one or two. The low represented values are retained by divisibility, and reflection in the new proper sum controls the upper fringe once the new center is proved. Throughout `s/W≥565/675` by monotonicity, and `W≥675`.

At a **deficient** prefix `W`, every fresh odd prime `p≤s−45` can be adjoined with its entire positive exponent. More generally the proof applies whenever `p≤min(W,s−45)`. In the last bucket argument this upper bound on `p` ensures `W−p≥0`. Put `A=P(W)`. The offsets for adjoining one power are `O=pA+{0,W}`. Combined with the old proper divisors, these use exactly the full proper-divisor list of `Wp`. It suffices to bound the maximum gap of `O` by `s−45`, the width plus one of the old center.

If `2p≤s−45`, the two translates of `pA` each have spacing at most `2p`; their spans overlap since `ps>W`. If `2p>s−45` and `2p≤W`, then `p>d+45`, where `d=W−s`, because `W>3d+135`. Moreover `A∪(2+A)=[0,s+2]`: no two holes are at distance two, and `0,1,s−1,s` are present. For every `0≤i≤s+2` choose `i=x+2ε`, `x∈A`, `ε∈{0,1}`. The offsets `pi+ε(W−2p)` give a route from zero to `ps+W` with every increase at most `W−p≤s−45`. This bounds the sorted gaps even if the route is not increasing.

For `W/2≤p≤s−45` put `z=W−p∈[0,p]`. In each bucket `j=0,…,s+1`, the possible offsets are `pj` when `j∈A`, and `pj+z` when `j−1∈A`. There are no empty buckets because no two consecutive integers are missing. A gap from bucket `j` to the next could exceed `p` only if its ends are `pj` and `p(j+1)+z`. This requires both `j−1` and `j+1` missing. Their distance is two, and at the two endpoints `1,s−1∈A` prevents this exception as well. Within a bucket the gap is at most `p`. Hence the maximum spacing of `O` is at most `p≤s−45`.

Translate the represented center by these offsets to obtain `[23,s(Wp)−23]`. To raise the exponent from `i−1` to `i`, the additional coins are `Wp^(i−1)` and `pⁱ` times the proper divisors of `W`; their offsets are `p^(i−1) O`. The old width plus one is at least `p^(i−1)(s−45)` since `s(Wp^(i−1))≥p^(i−1)s`. The same center therefore holds for every exponent. This proves the invariant on the entire proper-divisor list. It also allows any stronger separately certified join to be used before this test.

## The number of stalled primes

Order the exterior primes increasingly and apply these folds until the first failure. When `G>1`, each positive excess of any accepted prefix is a multiple of 3 or 5: `H` is unitary in that prefix. None of those multiples is a low hole. Also `s(W)−E(W)=W>23`. Thus a nondeficient accepted prefix is perfect or semiperfect, in both cases making every multiple semiperfect. A weird completion must have a first failure, at a deficient `W` with `d=W−s>0` divisible by `G`.

In fact `2G|d`: a 3 in `G` forces `b` odd, while a 5 forces `4|a+1`, hence `a` odd. Either condition makes `σ(H)` even. Let `t` be the number of remaining distinct primes. All are at least the first one `p>s−45`. Abundance gives `d/(2W)<1−∏(1−1/r)≤Σ1/r≤t/p`, using the saturated exterior indices. Therefore

    t > d(W−d−45)/(2W) ≥ G(W−2G−45)/W > G−1.

For the first non-strict inequality, `x(W−x−45)` is increasing up to `d≤110W/675`, since `W≥675`. For the final strict inequality use `H>G(2G+45)`. Indeed LTE gives `G≤15(a+1)(b+1)/8`: the 3-part of `σ(5ᵇ)` is one for even `b`, and otherwise at most `3(b+1)/2`; the 5-part of `σ(3ᵃ)` is one unless `4|a+1`, and then at most `5(a+1)/4`. For `a≥3,b≥3`, the proposed upper bound `Z=15(a+1)(b+1)/8` satisfies `H>Z(2Z+45)` at `(3,3)` and persists on incrementing either exponent, as its right side rises by at most `(5/4)²` each time. When `b=2`, `G≤25`, so `a≥5` suffices; `(3,2)` and `(4,2)` have `G=5` and `G=1` respectively. This proves the stated count and `s(W)≥s(H)` proves the common prime floor.

For the congruence subclasses put `g=15^(j+1)`. LTE gives `g|G`, and `H>1000g(2g+45)` at `j=1` and thereafter by growth of its least `a`. Suppose `t=g`. Since the stall has `K=s−45>0.76W` and `2g|d`, abundance forces `d=2g`. Put `M=2g+45`, thus `K=W−M`. If the first `g` eligible integers greater than `K` have offsets `aᵢ` with maximum `A`, the actual reciprocal sum is at most `g/K−Σaᵢ/[K(K+A)]`. Hence `Σaᵢ≥gM(1+A/K)` suffices for a contradiction to `Σ1/r>g/W`. At `g=225`, the first 225 integers coprime to 2310 have total offsets at least 119543 and maximum last offset 1100 over all 2310 possible starting residues, as certified below. These satisfy the required comparison. For `g≥3375`, each block of 210 has 48 eligible residues. As in the [earlier mod-210 proof](../core-3003-square/core-pair-repair.md), spacing modulo six gives `aᵢ≥35(i−1)/8−65`, and `A≤5g+210`. Thus `Σaᵢ/g≥35(g−1)/16−65>2.1g`, whereas `M(1+A/K)<2.02g`. This proves `t≥g+1`, in particular at least 226 primes above 3,177,622,848,780 in the first class.

## The last stalled prime at every rank

Suppose `W` is any **deficient** accepted prefix and `p>s(W)−45` is the only remaining prime. At the first positive nondeficient power `Wpᵉ`, provided no earlier power is perfect, the following exhaust the possible weird cases. In particular they exhaust the one-stalled-prime case of a primitive odd weird input.

| Deficiency `d` | Prime `p` | Actual excess of `Wp` | Additional condition |
| ---: | --- | ---: | --- |
| 1 | `W+2` | `W−3` | Always weird if the prime exists |
| 1 | `W+22` | `W−23` | 22 is missing in `P(W)` |
| 1 | `2W−23` | 22 | 22 is missing in `P(W)` |
| 2 | `W−2` | 2 | Always weird if the prime exists |

These are conditional constructions. No eligible deficient `W` with the required prime is asserted. The odd almost-perfect construction at `W+2` and the deficiency-two construction at `W−2` are already known. [Prior terminal theorem](../second-largest-prime/terminal-prime-power.md)

Here `dp<2W`. Since also `p>W−d−45`, the monotonic quadratic inequality used above gives `d≤2`, as `3(W−48)>2W` for `W≥675`. If `e>1`, deficiency at `Wp` and saturation would require `1≤2W−dp≤d−1`. At `d=1` this is empty; at `d=2` the quantity is even. Thus the first crossing has `e=1`, and `E=2W−d(p+1)` is even.

At `d=2`, saturation gives `p<W`; put `u=W−p`, which is even. The stall gives `u<47`, so `0<E=2(u−1)≤90<s−23`. If not represented it must be 2 or 22. The latter gives `p=W−12` divisible by 3. The former is the fourth row of the table.

At `d=1` and `p<W`, putting `u=W−p` gives `u<46`. The full unscaled `W` row represents `p` if `u−1∈P(W)`, by complementing the choice in the proper divisors. Otherwise the positive odd `(u−1)` is 7 or 11. Then `2u−1` is 15 or 23, both in `P(W)`, so the full unscaled row represents `2p` by including `W` and complementing `2u−1` in the proper divisors. To represent the whole `Wp`, use respectively `p` times all proper `W` divisors or all except 1. For `p>W` the excess is `E=s−(p−W)<p`. Hence it is represented exactly when `p−W` lies in `P(W)`. Both `p−W` and `E` are even, so an omission forces one of them to be 2 or 22. The choice `E=2` gives composite `p=2W−3`. The remaining possibilities are precisely the first three rows. Finally, 22 is represented exactly if at least one of `7,13,17,19` divides `W`, by their complements `15,9,5,3`. Without them the only extra divisor at most 22 beyond the 3,5 grid is the possible coin 11, whose complement 11 is missing from that grid.

At `G>1`, the deficient prefix in the count proof has `G|d` and cannot have `d=1,2`. Thus even without the numerical count such a completion needs at least two stalled primes. [Independent finite checks](check-three-five-full-fringe.py) · [Receipt](three-five-full-fringe.txt)

The higher exponents have an exact answer without assuming primitivity, provided `W` is deficient. If the first positive prefix `Wp` is semiperfect, all its multiples are. In each of the three deficiency-one rows that actually give weird `Wp`, all `Wpᵉ`, `e≥1`, are weird. Indeed no positive multiple of `p` belongs to the full divisor sums of `W`. The first one would need `p−W∈P(W)` and `2p>σ(W)`. Write `Eᵢ=σ(Wpⁱ)−2Wpⁱ`. A representation of `E_(i+1)=σ(W)+pEᵢ` has the form `x+py` with `x` in the full divisor sums of `W`. Since `σ(W)−x≥0` is a representable multiple of `p`, it must vanish and then `y=Eᵢ`. The excess is smaller than the input at every exponent by `I(W)p/(p−1)<3`, so top coins cannot intervene. Thus failure of representation persists. At the deficiency-two row the next excess is `E₂=W+3p`, represented by the two indicated proper divisors because `3|W`. Every higher power is semiperfect. This classifies all exponents in the deficient-prefix, single-stall branch. The actual existence of the underlying almost-perfect or deficiency-two prefix remains open.
