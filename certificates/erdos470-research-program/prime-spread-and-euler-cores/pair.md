# Two exterior prime powers at comparable signed deficiencies

Write d(m)=2m−σ(m). Let C be odd, D=d(C)>0, N=C p^a q^b with p≥11 and q=p+w distinct odd primes coprime to C, and a,b≥1. Assume |d(N)|≤D. Set η=d(N)/D and let n₁ count the singleton exponents. Then the integer

    F=D(p+q+n₁+1)−8C

is nonzero, with one possible exception. At w≥4 it is positive. At w=2, with both exponents repeated it is negative exactly when a=b=2. With exactly one singleton it is negative exactly when the singleton is at the smaller prime. With two singletons its sign is the sign of 3+4η. Consequently, unless F=0,

    2p < D[(w+1)²+7].

In the sole exception both twin primes occur to the first power and there is an odd h satisfying

    D=8h, C=h(2p+5), σ(C)=2h(2p+1), σ(N)−2N=6h, h≡3 modulo 4.

Moreover some prime 3 modulo 4 occurs to odd valuation in both h and 2p+5. The exception is an unsolved divisor-sum equation. In particular any nonnegative terminal deficiency d(N) rules it out.

## Exact calculation

Let X=1+⋯+p^(a−1), Y=1+⋯+q^(b−1), x=1/X, y=1/Y, A=p+x, B=q+y. With g=σ(p^a q^b), f=p^a q^b we have g=ABXY and g−f=(A+B−1)XY. The signed identity gives 2C/D=(g−η)/(g−f). Thus

    F/D = [(B−A)²−1+4ηxy]/(A+B−1) − (x−1_(a=1)) − (y−1_(b=1)).

In order of increasing number of repeated exponents, the numerator after putting everything over A+B−1 is

| Exponents | Numerator |
|---|---|
| Both singleton | w²−1+4η |
| Smaller singleton | w(w−2)−(2p−w+2−4η)y |
| Larger singleton | w(w+2)−(2p+3w+2−4η)x |
| Both repeated | w²−1−(2p+3w−1)x−(2p−w−1)y+4(η−1)xy |

Each repeated exponent gives x≤1/(p+1) or y≤1/(q+1). At w≥4 the smaller-singleton numerator is at least w(w−2)−(2p+6)/(q+1)>0. The larger-singleton one is at least w(w+2)−2−(3w+4)/(p+1)>0. The both-repeated numerator is greater than w²−6−3w/(p+1)>0, using 8/[(p+1)(q+1)]<1.

At w=2 the two singleton-mixed numerators reduce to (4η−2p)y and 8−(2p+8−4η)x. For two squares, even at η=1 the numerator is −1−3/(p+1)+9/(p+3)<0. If one exponent exceeds two, a bound below for the numerator is

    3−(2p+5)[1/(p+1)+1/(p²+p+1)]−8/(p+1)² > 0.

Indeed the losses beyond 2 in this expression are at most 3/(p+1)+(2+5/p)/p+8/(p+1)², whose sum is below one at p=11 and decreases. In all cases the absolute value of the first rational term in F/D is at most [(w+1)²+3]/(2p+w−1), while the final two terms together have absolute value at most 2/(p+1). Integer nonvanishing proves the bound. In the smaller-singleton twin case one has the sharper exact identity F=[4d(N)−2pD]/[(2p+2)Y+1], forcing D≥[(2p+2)Y+1]/(2p+4).

Twin equality gives η=−3/4 and 8C=D(2p+5). Since C and 2p+5 are odd, v₂(D)=3. The required divisor sum of C has valuation one at 2. Its sole odd-exponent prime, and that exponent, must therefore both be 1 modulo 4. Thus C≡1 modulo 4, h≡3 modulo 4, and every prime 3 modulo 4 occurs to even valuation in C. This proves the common odd-valuation assertion.

The director derived the two-base extension. Team Nonexistence independently checked the four sign formulas and the exceptional family. [Independent exact replay](replay.py)

## A least odd weird number at arbitrary excess

Suppose N is abundant and all its proper divisors are deficient. Let X be its greatest prime power taken to its full exponent. For the same two selected bases p≥11 and q=p+w, replace the signed-deficiency hypothesis by X≥4p³. The zero exception then disappears, at **every** positive excess. Moreover

    2p < D(w+1)².

At w≥4 the integer F is positive. At w=2 its sign is negative exactly in the smaller-singleton/larger-repeated case or when both exponents equal two. In particular twin singletons give positive F under this height condition.

Indeed let F₀ denote the real value of F with η=0, with all other arithmetic inputs fixed. If E=σ(N)−2N>0, the exact identity and the two divisor deletions used in [the higher-rank theorem](height.md) give

    0 < (F₀−F)/D = 4E/[D(g−f)] < 4p(p+1)/X ≤ (p+1)/p².

For w≥4 all four numerators at η=0 exceed w²/4 by the estimates above, so F₀/D>w²/[4(2p+w+1)]≥4/(2p+5). This exceeds (p+1)/p². At twins with two singletons or just the larger singleton the positive F₀/D is at least 3/(2p+3), also sufficient. For positive twins with both exponents repeated, at least one exceeds two. If the smaller prime is squared the zero-phase numerator is at least

    1−3/(p+1)−(2p−3)/(p²+5p+7)−4/[(p+1)(p²+5p+7)] > .64.

Each loss decreases for p≥11. With the smaller prime at exponent three or more the numerator is at least 1−(2p+5)/(p²+p+1)−4/[(p²+p+1)(p+3)]>.64. The denominator is at most 2p+7/6. In these branches a=(g−f)/f is at least 1/p+1/q+1/p²+1/q²+1/(pq)>2/p at q=p+2 (the last comparison follows by multiplication by p²q²). Using the exact deletion estimate from the higher-rank theorem now gives

    (F₀−F)/D < 4(1+a)/[Xa(a−1/X)]
              ≤ (p+2)/(4p²−1/2) < .64/(2p+7/6).

Thus positivity persists. Subtracting the perturbation preserves every negative sign. At signed parameter zero the fraction in the formula for F/D is positive and strictly below (w+1)²/(2p). The subtracted terms sum to at most 2/(p+1). Hence positive F/D is below (w+1)²/(2p), and negative F/D has magnitude below 2/(p+1)+(p+1)/p²<(w+1)²/(2p). Integer nonvanishing proves the assertion. A fourth power at either selected prime meets the height condition.

The director obtained the arbitrary-excess two-base result. Team Nonexistence improved its threshold to 4p³ and the last spacing constant. The director independently checked both improvements.

## Excess two without a height assumption

For any odd N with σ(N)=2N+2 and two selected primes as above, p≥11, the cofactor satisfies C>p²/[2(w+1)²]. There is no primitivity or height assumption. Indeed σ(C)≥2C would force E≥2C(g−f)>2. Thus D≥1 and η=−2/D lies in [−2,0). The four explicit numerators retain their signs away from the double-singleton twins: for w≥4 increasing the possible loss from 4 to 8 in the formulas leaves a positive value. At twins the mixed formulas retain their signs, both squares are negative, and the other both-repeated patterns have zero-phase numerator above .64 with additional loss at most 8/[(p+1)(q+1)]. Double-singleton twins have numerator 3−8/D, nonzero for integral D. Whenever F>0 the zero-phase upper bound gives F/D<(w+1)²/(2p). For negative F with a repeated exponent its magnitude divided by D is at most 2/(p+1)+8/p², using g−f≥f/p≥p². For negative double-singleton twins it is at most 5/(2p+3). Both bounds are below (w+1)²/(2p). Since |F|≥1 and 2C/D>p/2, the result follows. Team Nonexistence found this height-free specialization and the director checked it.

These excess-two cofactor bounds cover small base primes as well. For p<11 the only prime pair with p²/[2(w+1)²]≥1 is 5,7; even their saturated index 35/24 is below two, so C>1 there. For r≥3 selected primes in an odd excess-two number one has at every u

    C > u²/[13r²(W+1)²].

Above u≥32r³ the signed theorem gives the stronger coefficient 4 in place of 13. Below that threshold C>u/(2r) follows from D≥1 and the exact harmonic identity. At u>3, the available residues modulo six give W+1≥9r/4: check r=3,4 directly, then use W≥3(r−1)−1. Consequently 13r(W+1)²>64r³>2u, as required. At u=3 the bound follows from C≥1. This final small-prime extension is Team Nonexistence's. All these excess-two statements constrain possible solutions to the divisor-sum equation, even without imposing weirdness.
