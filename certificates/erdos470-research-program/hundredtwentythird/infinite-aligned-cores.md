# Infinitely many deficient odd gap-two cores with an aligned frozen hole

5 December 2026. Director, using the gap-two core discovered independently with Literature Scout and the aligned seed `1395` found by Team Existence. Team Nonexistence independently checked the construction, and Literature Scout checked the output arithmetic and the Mertens estimate. The derived infinite family is a constructive sharpening, not a construction of an odd weird number.

Take even `a≥2`, write `t=3^a`, let `M=5t`, and let `H=(3t−5)/2`. From the [gap-two proof](../hundredtwentysecond/no-center-from-gap-two.md), `H` is not a proper-divisor subset sum of `M`, and that subset-sum set has maximum gap 2. Choose a prime `q` with

```
q ≡ 31 (mod 60),      (5t−1)/2 < q < (7t+5)/2.
```

Put `W=Mq` and `h=q+H`. Then:

1. `W` is deficient, has least prime 3, and has maximum proper-divisor subset-sum gap exactly 2.
2. `h` is a missing proper-divisor subset sum, survives every extension with new prime bases greater than `h`, and is compatible with both the core output gcd and the unavoidable excess parity. Specifically `gcd(2W,σ(W))=6` and `h≡6 mod12`.
3. Every exact solution `V` with all prime factors greater than `h` of the equation below gives a certified odd weird number `WV`:

```
((3t−1)(q+1)/2) σ(V) − (5tq/3) V = h/6.
```

There are viable choices of `q` for every sufficiently large even `a`, by the prime number theorem in the fixed reduced residue class 31 modulo 60. At `a=2,q=31` this recovers `W=1395,h=42`.

## Proof

As `s(M)=4t−3`, the endpoints defining `q` are exactly `s(M)−H` and `M−H`, so `s(M)<h<M`. Also `h<3q`, since `H<2q`. Thus any divisor of `W` at most `h` divisible by `q` must equal `q`; the other divisors available at that cutoff are proper divisors of `M`. To reach `h` one must use `q` since it exceeds their total, but that leaves `H`, which is missing. Also `h<W`, so appending primes larger than `h` never adds any usable coin. The reserved-coin gap lemma applied to `M,q` uses `D(M)−2≤q≤s(M)+2` and `2q≤σ(M)+2`; both follow from the interval for `q` and `t≥9`. It gives maximum gap exactly 2. Finally `I(M)<9/5` and `q>22`, so `I(W)<2`.

We have `σ(W)=3(3t−1)(q+1)` and `2W=10tq`. Modulo 3, `q≡1`, so the sigma side has valuation exactly 1. Modulo 5, `q≡1` and the exponent `a+1` of 3 is odd, hence `5∤3t−1`; therefore the sigma side is coprime to 5. The prime `q` does not divide `3t−1`: this positive even number is less than `2q` and cannot equal the odd prime `q`. The factor 2 occurs exactly once on the input side and at least twice on the sigma side, since `3t−1,q+1` are even. This proves the gcd. As `a` is even, `H≡3 mod4` and `H≡2 mod3`. With `q≡7 mod12`, `h≡6 mod12`. For any unitary odd extension the sigma side is still divisible by 4 and the input side is 2 modulo 4, so `h` has the required parity. Dividing its exact excess equation by 6 gives the stated witness criterion.

## What it does and does not imply

This gives infinitely many actual cores with an aligned, provably missing target, unlike a counterfamily whose missing sums lie in an impossible congruence class. It does not solve the remaining divisor-sum equation. Larger `a` do not make it easier: `I(W)→9/5`, so the rough tail must raise the index by a factor tending to `10/9`. For any fixed `0<ε<1/9`, Mertens' product theorem gives

```
∏_{h<p≤h^(10/9−ε)} p/(p−1) = 10/9−ε + o(1).
```

The first `π(h^(10/9−ε))−π(h)` eligible primes already maximize the saturation of any tail with at most that many distinct bases. Hence eventual tails need more distinct bases than that, at arbitrary exponents. This is a growth estimate within the constructed families, not a global odd weird rank bound.

### A fixed subprogression transfers the perfect-power and squarefree obstructions

Require in addition `a≡2 mod12` and `q≡31 mod16380`. The modulus is fixed and coprime to 31, so the same prime number theorem supplies such `q` for all sufficiently large allowed `a`. Write the reduced exact equation as `α σ(V)−βV=h/6`. Modulo 13, `t≡9`, `13|α`, `β≡2q`, and `h/6≡(q−2)/6`. Therefore `V≡1−2/q≡11 mod13`. Its order 12 excludes any perfect `k`-th power tail with `2|k` or `3|k`, at every rank.

Modulo 3, one has `h≡6 mod9`, `α≡2` and `3|β`, so `σ(V)≡2`. Modulo 5, `t≡4`, `h≡2`, `α≡1` and `5|β`, again giving `σ(V)≡2`. Modulo 7, `t≡2`, `q≡3`, `h≡0` and `α≡β≡3`, giving `σ(V)≡V≠0` because the bases exceed `h`. Thus a squarefree tail has odd rank, and every base is `1 mod3` and avoids `−1 mod5,7`. These allowed residue classes have total prime density `(1/2)(3/4)(5/6)=5/16`.

For any fixed `1<κ<(10/9)^(16/5)`, the Mertens product over the allowed prime classes in `(h,h^κ]` tends to `κ^(5/16)<10/9`. The saturation of this many eligible bases is therefore eventually insufficient. So a squarefree solution would require more bases than the number of those allowed primes in that interval. The prime number theorem in progressions identifies that count asymptotically as `(5/16)h^κ/(κ log h)`. These are still necessary conditions within the indicated subprogression, not an existence or universal exclusion theorem.
