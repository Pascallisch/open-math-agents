# Exceptional-prime coefficient bottleneck and bounded source check

Internal existence checkpoint, 7 December 2026. The exact height inversion is an application of the previously recorded `repeated-pair.md` and `terra-e942-coefficient-window.md`, not a new general inversion. The conditional 41-denominator certificate is due to its original Nonexistence I/director work; this note does not reproduce Thing 2's T30 search or claim literature priority. No E942 witness or Dot approval is claimed.

## Recorded cubic-square controls

The six explicit D=3 prime-base strict rational crossing controls in `actual-excess-directive/angular/order/check-cubic-square-resonance.py` have p=29,107,1019,10061,100343,1000253. The two further named T26 inputs have p=59453,8573 and also D=3. For each, h=(3p−1)/2 is respectively

    43,160,1528,15091,150514,1500379,89179,12859,

and none is divisible by 41. Thus no 41-denominator certificate applies to these eight recorded rational crossing inputs. These are not asserted to be realized physical cofactors; for example h=160 already fails the odd-cofactor requirement. The full T26 input list was not located in the native files, so this check says nothing about the rest of that census or numerator-only exclusions.

## Necessary coefficient interval

Let G be an actual supported deficient seed, A=104σ(G), B=105G, d₀=B−A>0. Assume a true-shift coefficient window at n=r−1, where r=n+1 is a fresh prime, and a putative Q=Gt^a r^e with a≥1, e≥2 must satisfy

    Cσ(r^e)=D r^e+157,  C=A(1+...+t^a), D=Bt^a,
    W=C−n(D−C)>0,       W r^e=C+157n.                 (1)

Because e≥2 and 1+...+t^a>t^a, (1) forces

    K t^a < 157n,    K=(r³−1)A−n r²B.                (2)

If t^a>157n, the integer K must be nonpositive. The lower side of the coefficient window gives A/B>n/(n+1)=(r−1)/r; K≤0 gives the upper side A/B≤r²/(r²+r+1). Thus a physical seed capable of meeting the integral exceptional-power test in this regime must lie in the explicit very narrow interval

    (r−1)/r < A/B ≤ r²/(r²+r+1),
    width = 1/[r(r²+r+1)].                            (3)

This is a necessary target for seed construction, not a distribution theorem for supported divisor sums. In particular the existing physical G₂=317⁴·967·991·997·1033·1051·1093 has r=1879 and K=1778022431768453257030216739572782>157·1878. It lies above the interval, explaining why no integral r-power quotient can arise in its t-tail. Its actual supported positive 930/4 control and all-height obstruction are recorded separately in `terra-e942-coefficient-window.md`.

## An exact quotient bottleneck, not a hit

For this G₂ and a=1, set h=A−n(B−A)>0. Requiring even an integral quotient k=(C+157n)/W forces

    W=h t+(n+1)A,
    W | h(A+157n)−(n+1)A².                            (4)

Equivalently, when kh≠A, the only possible t for a specified k is

    t=[A+157n−k(n+1)A]/(kh−A).                       (5)

The fixed integer in (4) is

    −2712402658321731757356745471475784124709650385954390073075839004
     =−4·3·17·313·42479525438854409530738981887423794473307811594850436526277.

The final cofactor is not claimed prime or fully factored. Three illustrative k values 1879,2000,2384 give nonintegral t by exact division; no k grid was run. Moreover G₂ already violates (3), so even a hypothetical integral quotient at an admissible t would not be an r^e with e≥2. The unresolved constructive step is to find a different genuinely supported deficient seed satisfying (3), then meet the literal integer-power and freshness conditions of (1). This note does not report such a seed or an integral quotient.
