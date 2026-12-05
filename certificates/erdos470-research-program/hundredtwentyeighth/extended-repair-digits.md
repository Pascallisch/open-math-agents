# An extended repair digit and a three-prime deficiency-two reduction

December 5, 2026. Director, following the previous [repair-prime crossing bridge](../hundredtwentyseventh/center-crossing-bridge.md) and Team Nonexistence's finite-deficit criterion. This applies to certified lattice precursors, not arbitrary odd integers.

## The same repair coin extends beyond the old divisor sum

Retain the notation of the earlier bridge: M is deficient and complete on the G-lattice, m=M/G, d=(2M−σ(M))/G, S=2m−d, and its proper divisor sums represent the integer center [F,G(m−d)−F]. For a fresh prime z in the band

```
G(d−1)+F ≤ z ≤ G(m−d+1)−F,
```

the full old divisor set and the single independent coin z jointly represent every multiple of G in [0,GT] for

```
T = S + floor((z−F)/G).
```

The old lemma reaches [0,GS]. For every integer e with S<e≤T, the inequalities put Ge−z inside
```
[M+F, σ(M)−F] = M+[F,G(m−d)−F].
```
Indeed at e=S+1 the lower endpoint follows directly from the upper band on z, and the maximum T ensures the upper endpoint. Use the full M coin, the proper-center subset, and z. This uses the same set of available divisors per row, so no new overlap is introduced. With row weight w the full old digits and just the available repair coin zw again produce all digits through GT independently of every other row. In particular the interval recurrence for the nonrepair prime powers may start at T, rather than S. The first abundant exponent of the repair prime z still has exact excess at most σ(X), where X is the deficient product of M and the nonrepair rows; T≥S makes coverage through that amount automatic. This argument works at unrestricted rank and powers.

## Consequences for d=2 and three fresh bases

Assume G=3, m≥9, d=2, and that the [two-base closure](../hundredtwentyseventh/two-base-closure.md) applies to M. In particular any two-base subproduct of a hypothetical weird completion is strictly deficient: a perfect or semiperfect divisor precludes weirdness. At the first failed soft fold write p<q<r for the three fresh primes, with exponents a,b,c respectively. Then p≥m+2 by failure, oddness, and freshness, and S=2m−2.

For any repair-band prime z, the new digit length satisfies T(z)+1≥z. In fact this is equivalent to 2z+F≤3S+3, which follows from z≤3m−3−F. Consequently if the largest base r is in the band, the two earlier rows p,q both fit and r may be designated the final crossing. This rules out that entire branch at every exponent. The band lower bound is no issue in the subclasses of interest, but is kept explicit here.

Suppose instead that the middle prime q lies in the band. Designate it the repair prime and put X=Mp^a r^c. The first row p fits as p<q≤T(q)+1. It suffices to show r≤T(q)σ(p^a)+1. There are two overlapping ways to do so when the pair p,q cannot become abundant even at saturation.

1. If p≥2m−1, the saturated ratio of Mp^a q^b divided by 2 is at most 1−1/(4m²); evaluate the monotone index at p=2m−1,q=2m+1. Abundance after the third base forces r<4m². Since q≥2m+1 and F≤3m−3−q, we have q−F≥m+5, hence T≥S+2=2m. And σ(p^a)≥p+1≥2m. Thus the r row fits.
2. If p≤2m−3, write k=p−m and H=m(p−1)−kq. Pair saturation at most 2 is exactly H≤0. Set n=2mp^a q^b and D=n−Sσ(p^a)σ(q^b)>0. The exact formula is
```
D = 2 [−H p^a q^b + (m−1)(p^(a+1)+q^(b+1)−1)] / [(p−1)(q−1)].
```
When H≤0 this gives D>2(m−1)q^b/(p−1). Consequently Sσ(p^a)D/n>2(m−1)²/[m(p−1)]≥(m−1)²/[m(m−2)]>1. Saturation in the last prime of the actual pair gives rD<n, so r<Sσ(p^a). Again the r row fits.

More generally, when q is in the band, **the conjectured completion is semiperfect whenever (T(q)σ(p^a)+1)D≥n**, using the actual finite pair D rather than its saturation. The terminal step is the first q-power crossing with the reordered deficient pair X, not a claim about where the original sequence was generated.

Thus a certified d=2 three-base first failure now has the following necessities: the largest prime misses the repair band, and if the middle prime is in the band then p≤2m−3, H>0, and the actual pair has 0<D<n/(T(q)σ(p^a)+1). If the middle prime is outside the band, this argument alone does not exclude the completion. If the actual pair is deficient but its saturation is abundant, saturation cannot be substituted for an actual available semiperfect subproduct. This distinction remains essential.

## A bounded-prime-ratio, unrestricted-rank consequence

For G=3 the inequality T(z)+1≥z holds for **every** normalized deficiency d≥1 and every banded z, since
```
2z+F ≤ 6m−6d+6−F ≤ 3S+3.
```
Consequently an abundant extension of M by **any number** of distinct fresh odd primes in the repair band, each at any positive exponent, is semiperfect. Process the full prime powers in ascending order, and stop at the first prefix whose abundancy reaches two. A perfect prefix already suffices. Otherwise let z be its largest prime and let X be the deficient preceding prefix. The independent repaired z row gives T(z) as the starting digit ceiling, and every base in X outside M is at most z, so all row-fold inequalities hold. Use the exact first z-power crossing and then scale its semiperfect divisor certificate to the original number.

The same conclusion holds when one merely bounds **every new prime by the band's upper endpoint**, provided M has least prime 3 and the band's lower endpoint is at most m−d+2 (equivalently F≤m−4d+5). If the first nondeficient prefix ends at z in the original band, apply the preceding argument unchanged to all smaller rows including those below the band. If it ends below the original band, all its fresh primes are at most m−d+1. Then the original soft folding inequalities hold at each step: b=(σ(M)−M)/G starts at m−d, does not decrease after an addition, and the size inequality follows from the proper divisor one-third of each prefix. The lattice completeness at the crossing gives semiperfection. This proof uses the original center only, not a moving repair band or a bound on the number of primes.

For a least odd weird candidate any proper divisor is deficient, since a smaller semiperfect number would transfer its proper-divisor sum and a smaller weird number contradicts minimality. Thus in applying the row bridge in an arbitrary order to a least hypothetical example, the deficient-prefix premise needs no separate pair test. One must still locate a lattice-complete divisor of the candidate and prove an admissible repair prime/row ordering. Those questions, and primes outside the indicated ratio band, remain open.
