# Unrestricted-exponent exclusion of the lowest rank at the excess-42 core

5 December 2026. Team Existence identified the seed `1395` and first support reductions. The director derived the modular restrictions, the monotone lower bounds and the exact cap-free replay. Team Nonexistence independently enumerated the supports and checked the arithmetic, including all three exclusions.

For `W=1395`, the original missing proper-divisor sum 42 persists when all fresh primes exceed 42. The unitary extension `WV` would be odd weird if it solves

```
416 σ(V) − 465 V = 7,    P⁻(V)>42.
```

**Proved restrictions.** Such `V` must have at least seven distinct prime factors, with every exponent unrestricted. If squarefree it needs at least fifteen. It cannot be a perfect `k`-th power for any `k` divisible by 2 or 3. No completion is obtained.

Modulo 13 one has `V≡11`, a unit of order 12, and so `V` is neither a square nor a cube. More explicitly, a `k`-th power in the group of order 12 has order dividing `12/gcd(12,k)`. Also `σ(V)` is coprime to `3·5·7·31`: modulo 3,5,31 the equation fixes `σ(V)` to `2,2,22` respectively; modulo 7 it gives `σ(V)≡V`, and `V` is prime to 7. Thus if a component prime `p` is `−1` at any of these four moduli, its exponent cannot be odd. The relation also gives `V≡9 mod32` and `gcd(V,σ(V))=1` (any common prime would divide 7 but all input bases exceed 42).

For squarefree `V`, all bases are `1 mod3` and avoid `−1 mod5,7,31`. Their number is odd because `σ(V)≡2 mod3`, while each contributes `p+1≡2 mod3`. The first thirteen eligible primes are

```
43,67,73,103,127,151,157,163,193,211,241,271,277.
```

Their product of singleton indices `(p+1)/p` is less than `465/416`. Therefore rank at most thirteen is impossible by monotonicity of the singleton index in each base. Odd parity excludes rank fourteen as well.

## Exactly three supports and their elimination

Every solution has `I(V)>465/416`. For fixed bases, `I(V)` is strictly below `∏p/(p−1)` regardless of exponents. The first five primes above 42 are `43,47,53,59,61`, whose saturation is insufficient, so fewer than six bases are impossible. If any of those five is missing at rank six, the largest possible saturation is obtained on `43,47,53,59,67,71`. It is below the threshold by exactly `28582181/26920333440`. Thus all five are mandatory. If `A` is their saturated product, the sixth prime is less than `(465/416)/(465/416−A)=390795300/5295613<74`. Therefore it is 67, 71, or 73.

- **71.** The exponents at 47,53,59 and 71 are even by modulo 3, and at 61 by modulo 31. The remaining 43 is a quadratic residue modulo 13. This contradicts `V≡11 mod13`.
- **67.** At 47,53,59,61 the exponents are at least 2, while those at 43 and 67 are at least 1. The resulting minimal exponent vector `(1,2,2,2,2,1)` gives `416σ(V)−465V−7=65158795558943984>0`. Increasing any exponent increases `I(V)`, while decreasing the required `465/416 + 7/(416V)`. No larger exponent tuple can solve the equation.
- **73.** If any exponent is 1, multiplying its singleton index by the saturation of the other five gives less than `465/416`. The differences after subtracting the threshold for each such singleton, in increasing base order, are

```
−2816573/6442899840, −90721/267911280, −1423829/6176526720,
−65591/426771072, −1701559/12795898752, −540031/12760937280.
```

  Thus all exponents are at least 2. At the all-two tuple the exact residual is already `40155808365499670600>0`, and the same monotonicity closes the case.

## Independent cap-free replay

The discrete support recursion in [rank_six.py](rank_six.py) does not assume the five mandatory primes and uses no prime cutoff. Starting from any prefix, the `r` smallest possible remaining bases maximize the saturation; once that bound fails, all larger choices fail. It independently finds exactly three supports. To handle exponent choices it uses a different method from the hand proof: given already chosen product `U` and missing fixed bases `R`, write `I⁺=I(U)∏_{p∈R}p/(p−1)`. If all remaining exponents are at least `b`, a solution would require

```
I⁺ − 465/416 ≤ I⁺∑_{p∈R} p^(−b−1) + 7/(416U∏_{p∈R}p^b).
```

The first term bounds the difference between saturated and true index by `1−∏(1−x_i)≤∑x_i`. The second bounds the exact excess correction. Choose the first `b` for which the inequality fails, which exists whenever the positive saturation margin still allows a solution. Branch only on one exponent below `b`; if there is none, the branch is impossible. The forbidden sigma output primes only remove proved inadmissible assignments. The replay independently excludes all three supports at arbitrary heights. The later ranks and original question remain open.
