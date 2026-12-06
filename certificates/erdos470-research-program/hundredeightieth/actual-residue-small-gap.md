# Use the crossing residue even when the interval rows do not meet

This continues the archived [prime-power gap test](../small-gap-prime-powers/prime-power-gap.md), now independently reviewed by Dot. Let H>1 be odd deficient with proper divisor sum s, S=σ(H)=H+s, d=H−s. Let P consist of all proper-divisor subset sums, including 0 and s. Suppose P covers [F,s−F] for an integer F≥1, s≥2F. Take an upper bound Δ on consecutive gaps of P, and write w=s−2F+1. For a fresh odd prime q, a first nondeficient extension with positive excess E has 0<E<S, E≡S mod q, and qd<2H.

If q≥5 and E≥F is not represented, then necessarily

    q | H+F−t for some 1≤t≤qΔ−w.

For q=3 the same implication allows a second possibility, `q|F−t` in the same range. An empty range means there is no such missing E. Thus coverage at the actual crossing needs less than the hypothesis that all adjacent translated rows meet.

### Proof

Take actual disjoint proper-divisor rows P and qP in Hq^e. Their subset sums include R=qP+[F,s−F], with span [F,A], A=(q+1)s−F. Any hole in this span comes from consecutive u,v∈P and has the form E=qu+s−F+t, with 1≤t≤q(v−u)−w≤qΔ−w. Since E≡H+s mod q, we obtain q|H+F−t. For q≥5, qd<2H implies H<qs/(q−2)≤5s/3, so A≥S and this applies to the entire target band. For q=3, add the extra proper divisor H, disjoint from both rows, as in the base proof. The spans [F,A] and [H+F,H+A] meet or are adjacent because H<3s, s≥2F. They cover [F,S]. Any hole in the second span satisfies E=H+qu+s−F+t, giving q|F−t.

Equivalently set `θ_q(k)=1+((k−1) mod q)`, the least positive representative. For q≥5 the actual band is safe whenever `qΔ ≤ w+θ_q(H+F)−1`. For q=3 use the minimum of θ_q(H+F) and θ_q(F) in the same inequality. Near the seam this saves up to q−1 units of coverage requirement without supposing that any literal hole disappears. Dot's H=225, q=7, F=83 relaxed-coverage control really has row holes; they cannot be hits in the actual high-excess band, because 7 does not divide H+F−1. Its true crossing has E=74<F and is represented by 45+25+3+1, so it is also an explicit check of the separation of the two cases.

### Bounded-slack finite test, all exponents

If `Δ(2H−1) ≤ d(w+L)` for an integer 0≤L<H+F, it suffices to consider q=3 and fresh odd primes dividing either `S−g` for a small hole 1≤g<F, or any of H+F−1,…,H+F−L. Retain only qd<2H. The first set follows from E≡S mod q and the second from the new high-band criterion. For each retained q the first nondeficient exponent is the least e with `(2H−dq)q^e≥S`, so it can be found exactly without an exponent cutoff. Test the actual positive excess using the proper divisors up to that excess. A perfect first crossing or an excess representation certifies all higher extensions by scaling. A first crossing with positive excess and no representation would furnish an odd weird witness subject to independent verification.

The individual and uniform variants still require the hypothesized center and one fresh base. They do not apply to arbitrary sequences of fresh bases. The important distinction is that the new factor list depends on the *arithmetic residue of the actual excess*, not on claiming larger subset-sum intervals.

For a literal high-band test take H=105, q=11, F=34. Then s=87, Δ=2, w=20 and qΔ−w=2. The set R has holes 65 and 66 below S=192. Neither matches the actual crossing residue, and at height two E=126 is represented by 77+11+35+3. The [exact cross-check](check-slack.py) reconstructs the holes and the distinct proper divisor omission. A separate bounded check at F=23, H≤50,000 and L=min(512,H+F−1) finds 217 qualifying cores and 3,053 crossings. The extra core contributes no fresh-base crossing in that census.
