# A singleton smaller prime and an arbitrary larger prime power

Let `p<q` be odd primes, let `a≥1`, and let `k=pq^a` divide an odd deficient integer `h`. Put `I(n)=σ(n)/n`, `d(n)=2n−σ(n)`, and `f_k(h)=1/k+Σ_{t|h, t≤k}1/t`. If `f_k(h)>2`, then a proper divisor `U|h` satisfies `d(U)=3`, `3∤U`, and its largest gap between divisor subset sums exceeds 3. Thus no such denominator witnesses a failure at a divisibility-minimal counterexample to the deficient maximum-gap identity. This extends the [semiprime result](../deficient-gaps-and-repeated-primes/semiprime-reciprocal-descent.md) to every exponent on the larger prime. The original odd weird-number question remains open.

We may take `a≥2`. Write `L=lcm{t|h:t≤k}`. Then `L|h` is deficient, `f_k(L)=f_k(h)`, and each complete prime power of `L` is at most `k`. Since `q>p`, write `L=q^a V=p^b q^a U`, with `p|V`, `b≥1`, and `gcd(U,pq)=1`.

## The separated primes and the small primes

Write `S_j(q)=(q^{j+1}−1)/(q−1)` and `T_V(x)=Σ_{t|V, t>x}1/t`. Grouping by the `q`-exponent gives

    q^a [f_k(L)−2] = f_p(V)−2 + (q^a−1)[q I(V)−2(q−1)]/(q−1)
                       − Σ_{j=1}^a q^j T_V(pq^j).                 (1)

Deficiency of `L` gives `I(V)<2q^a/S_a(q)`. The middle term of (1) is strictly less than `2(q^a−1)/(q^{a+1}−1)<2/q`. For `p≥53` the quantitative one-prime bound `f_p(V)≤2−2/p²` was established in the [semiprime proof](../deficient-gaps-and-repeated-primes/semiprime-reciprocal-descent.md). Therefore `q≥p²` is impossible at a strict violation, at every exponent `a`.

For `p<53`, exact maximization on the generating lcm at cutoff `p` gives `2−f_p(V)≥2/q` apart from five pairs. Requiring the generating lcm `V_0` to satisfy `I(V_0)(1+1/q)<2`, which follows from `qV_0|L`, removes `(11,13)` and `(17,19)`. At `(3,5),(5,7),(7,11)` the remaining allowance `2/q−(2−f_p(V))` is at most `1/15,2/105,1/1155`, respectively. Each is at most `1/(pq)`. A divisor `w|V` in `(pq,k]` contributes at least `1/(pq)` to the last sum of (1). Indeed choose `j≥1` with `pq^j<w≤pq^{j+1}` and use `q^j/w≥1/(pq)`. If no such divisor exists, all prime bases of `V` are at most `q`. A prime `r>q` dividing `V` would be in `(pq,k]` itself or would put `pr` there, since `p²q<k`. With bases at most `q`, a first crossing of `pq` in `V>pq` would supply `w≤pq²≤k`. Thus `V≤pq`. Exhausting the odd multiples of `p` up to `pq` coprime to `q` now gives `I(V)q/(q−1)≤65/36,28/15,572/315` in the three respective cases. The middle term of (1) is negative. The [integer verifier](check-larger-prime-power-descent.py) reproduces these upper bounds and all five comparisons. [Output](larger-prime-power-descent.txt)

## Four distinct divisors suffice

It remains to take `p≥53` and `p<q<p²`. Suppose `f_k(L)>2`. Saturating the two prime factors and using `I(L)>2−1/k` yields

    I(U) > (2−1/k)(1−1/p)(1−1/q) > 2−2/p−2/q > 2−4/p.         (2)

Put `c=L/k`. A strict failure requires `kΣ_{d|L, d>k}1/d<1`, by deficiency. The divisors `k v` for nonunit `v|c` already contribute `I(c)−1≥I(U)−1` to this sum. Hence an extra `4/p` is sufficient.

The increasing divisors of `k` are `1,p,q,pq,q²,pq²,…,q^a,pq^a`. Successive ratios are `p` and `q/p<p`. Each `t|U` with `p<t≤k` gives the divisor `kt/s>k`, where `s` is the largest divisor of `k` below `t`. It contributes `s/t≥1/p`. Since `s≥p` is coprime to `t`, the new divisor is outside the `k`-multiples. Distinct `t`'s give distinct divisors by projection onto the prime bases of `U`. There are consequently at most three such `t`. Moreover, no `t|U` lies in `(p,p²/4]`, since `q^a t>k` alone would contribute `p/t≥4/p`.

Let `C` be the full part of `U` on primes less than `p`, and `B` its full part on primes at most `p/4`. If `B>p`, multiplying prime factors of `B` one at a time until first crossing `p` gives a forbidden divisor in `(p,p²/4]`. If `B≥4` and some prime `r|C` exceeds `p/4`, start the same chain at `r`. It crosses because `rB>p`. Thus `C>p` would force `B≤3`. At most three distinct bases of `C` exceed `p/4`. Four bases would already give six different pair products in `(p,k]`, since `p>16` and `k>p²`. At most three bases of `U` exceed `p`, since they themselves lie in `(p,k]`. Saturation would now give

    I(U) ≤ (4/3)(1−4/p)^(−3)(1−1/p)^(−3) < 2−4/p,

contrary to (2). The last inequality holds at 53 by rational arithmetic and each factor decreases as `p` grows. Hence `C≤p`. Further, `C` has at least four divisors. An odd integer with at most three divisors has index at most `13/9`, while `(13/9)(1−1/p)^{-3}<2−4/p` already at 53.

If `r|U` is a prime above `p` with `r≤k/p`, multiplying `r` by four divisors of `C≤p` contradicts the count. If `r>k/p`, then `r²>k`, so `r` has exponent one in `L`. Put `y=k/r<p`. For `y<3` the [one-prime collar](../deficient-gaps-and-repeated-primes/prime-power-reciprocal-gap.md) gives `f_k(L)<2`. For `y≥3` at most three divisors of `C` are at most `y`, because multiplying them by `r` gives divisors in the counted interval. All divisors of `L/r` at most `y` belong to `C`. The contribution of the `r`-row plus `1/k`, multiplied by `r`, is therefore at most `1+1/3+1/5+1/3=28/15≤2r/(r+1)`. Deficiency gives `I(L/r)<2r/(r+1)` and the claimed failure is again impossible. This proves

    U=C≤p−2.                                                     (3)

## The remaining exponents of the smaller prime

When `b=1` all divisors outside the `k`-multiples are at most `k`, by (3). The exact tail identity is

    L[f_k(L)−2] = d(c)−d(L).                                   (4)

Here `c=U`, and (2) gives `d(U)<4`. The factor `p+1|σ(L)` makes `d(L)` positive even. A strict failure therefore forces `d(U)=3` and `d(L)=2`. If `3|U`, then `3|σ(U)=2U−3` and `3|σ(L)` by coprimality, contrary to `d(L)=2`. Now `U>1`, since `d(1)=1`. Its least prime is at least 5. The gap from 1 to that prime in its divisor subset sums exceeds 3, proving descent to a proper deficient divisor. Also `U` is square because `σ(U)` is odd.

Suppose `b≥2`. The divisors `p²q^{a−1}t` for `t|U`, `t>q/p`, lie above `k` outside its multiples. If `q≤4p` they contribute at least `(q/p)(I(U)−4/3)>4/p` by (2). If `q>4p` and `U>q/p`, the term `t=U` alone contributes `q/(pU)>4/p` by (3). We may thus assume `q>4p` and `U≤q/p`. If `b≥3` the one divisor `p³q^{a−1}>k` contributes `q/p²>4/p`, using `q<p²`. Therefore `b=2`.

Equation (2), `U≤p−2`, and `q≥pU` give `0<d(U)<2U/p+2U/q≤2−2/p`, so `d(U)=1`. Set `d_0=d(pU)=p−(2U−1)>0`, an even integer below `2p`. Put `V=p²U`, whence `d(V)=(p+1)d_0−p`. Every divisor outside the `k`-multiples is at most `k`, since `p²q^{a−1}U≤k` and `q^a U≤k`. Thus (4) forces `d(L)<d_0`. The exact equation

    S_a(q)d(V) = 2V S_(a−1)(q)+d(L)

gives `d(V)<2p`, since `q≥pU`, `d(L)<2p`, and `S_a=q S_{a−1}+1`. Consequently `d_0<3` and its positive even value is 2. Then `d(L)=1` and `d(V)=p+2`. For odd `a`, `σ(q^a)` is even and `d(L)=1` is impossible. For even `a`, `S_a(q)≡1` and `S_{a−1}(q)≡0 modulo q+1`. The equation would give `q+1|p+1`, contrary to `q>p`. This closes every `b`.

Team Nonexistence supplied the extension, the four-divisor argument, the small-prime allowances and the even-exponent terminal congruence. The large-`q` estimate uses the previously attributed quantitative one-prime margin. Director and referee review are pending.
