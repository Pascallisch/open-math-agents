# Low targets at deficiency two and a consequence at arbitrary rank

Use the [two-prime notation](two-base-low-excess.md). For \(d=2\) and both primes above \(s+1\), R378 proves that a weird completion would need \(e=a-1+tp<q\) with \(t\ge2\) even, \(q>2p\), and \(2\sigma(q^v)\equiv1\bmod p\). The saturation bounds are \(p\le S=2a-2<2p,\ 2q\le (a-1)p\). Here the positive integer \(K\) of the two-prime identity is even. If \(u\ge3,\ v\ge2\), then
\[
 K<Sp/q^2+Sq/p^3+1/p^2<1/2+1+1/p^2<2.
\]
The third summand bounds the positive part of the remainder because \(e<q\). If \(u\le2\) then \(q^v\le S\sigma(p^2)+q(q-1)<q^3\) since \(q>2p\). At \(u=1\), the corresponding positive terminal coefficient is even, and \(S(p+1)<q^2\). Thus \(v=1\). Conversely at \(v=1\),
\(2p^u\le S(q+1)+e(p-1)<3pq+2p<2p^3\) since \(q<p^2/2\). Hence the only original exponent pairs are \((1,1),(2,1),(2,2)\). In the last, \(q^2<S(p^2+p+1)\) from the positive even terminal coefficient, and \((2q+1)^2\equiv-1\bmod p\) forces \(p\equiv1\bmod4\). The director and Team Nonexistence derived and checked these restrictions. They leave actual unsolved target checks.

At normalized \(d=3,\ a\equiv1\bmod12\), the low unscaled gaps \(e=a-r,\ r=1,2\), have an additional obstruction for an arbitrary number of fresh primes. For a weird input every exterior prime exceeds \(e\): otherwise subtract the proper coin \(h\ell\), leaving a normalized core target \(0\le e-\ell\le s=a-3\). Since \(a\ge7\), this gives \(3\nmid V\). At odd \(e=a-2\), \(V\) is a square and \(\sigma(V)\equiv2\bmod3\). An odd number of exterior primes congruent to 1 modulo 3 must have exponent 4 modulo 6. At even \(e=a-1\), exactly one exterior block has odd exponent, with its prime and exponent both 1 modulo 4. The equation gives \(\sigma(V)\equiv V\bmod3\); its odd-height prime must also be 1 modulo 3. If no even-height prime congruent to 1 modulo 3 has exponent 4 modulo 6, all even-height blocks contribute 1 modulo 3 (a zero contribution is impossible). The odd exponent must therefore be 0 modulo 3, hence 9 modulo 12. These two alternatives impose no upper bound on rank. In particular arbitrary tails whose exponents are all at most three cannot leave either of the two low gaps at \(a\equiv1\bmod12\). This concerns the unscaled low window; additional bases can change the high-excess argument. The director and the scout derived overlapping mod-3 obstructions; Team Nonexistence independently checked the two-gap formulation. [Integer controls](low-controls.out)

For any low excess \(0<e<q\), if the outside support and heights \(V=p^u q^v\) are specified, the only possible normalized core quotient is
\[
 a=1+\left\lfloor \frac{d\sigma(V)}{2(\sigma(V)-V)}\right\rfloor.
\]
Indeed \(e=2a(\sigma(V)-V)-d\sigma(V)\) and \(\sigma(V)-V\ge q\). [Independent direct replay](low-controls.py)
