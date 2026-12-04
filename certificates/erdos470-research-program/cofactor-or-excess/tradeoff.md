# What a small cofactor costs in excess

Let an odd abundant number N have positive excess E=σ(N)−2N. Choose any r≥3 of its distinct prime divisors, let f be the product of their **full** prime powers, and write C=N/f, D=2C−σ(C), g=σ(f). Let u be the least selected prime and W the largest minus the least. At any size, multiplicity or total number of factors,

    E ≤ r² f/(10u²)   implies   C > 2u²/[r²(W+1)²].                (1)

In particular f≥u^r gives a condition in only r and u. Every odd excess-two number satisfies the cofactor inequality. An odd excess-two number would be weird, because its proper divisors cannot represent two. At r=2 the [separate two-base proof](../prime-spread-and-euler-cores/pair.md) gives the same cofactor inequality for every odd excess-two number. The converse of these tests is open.

More precisely, suppose C≤2u²/[r²(W+1)²]. If D≤0 then E≥2C(g−f). If D>0, the following two strict bounds hold together:

    E > 3Dr(g−f)/(25u),
    E > D(g−f)(W+1)²/[16r²(u+W)].                               (2)

Moreover E>(g−f)/r² whenever 2r² fails to divide D(Σp_i+n₁+r(r−1)/2), where n₁ counts the selected exponents one. Thus a compact group of large primes with a small remaining cofactor can only occur at a quantifiably large excess. There is no assumption of primitive abundance or a bound on the largest prime power.

## Exact phase and the range that needs proof

Set S_e(p)=Σ_(j=0)^e p^j, a_i=p_i+1/S_(e_i−1)(p_i), and b_i=p_i+1_(e_i=1). Let S=Σ 1/a_i, H=r/S, h=1−f/g, and V=Var(a_i) with equal weights. Bars denote arithmetic means. As in the [signed theorem](../prime-spread-and-euler-cores/signed.md), the integer F and its comparison value F₀ satisfy

    F = D(Σp_i+n₁+r(r−1)/2)−2Cr² = F₀−r²E/(g−f),
    F₀/(Dr²) = [mean(b_i)+(r−1)/2]/r−1/h.                      (3)

Use the second identity when D>0. The exact divisor-sum equation gives 2C/D=(1+E/(Dg))/h>u/r, since h≤S≤r/u. Under the small-cofactor assumption D≥1 then implies u>r(W+1)²/4. In particular u>3. Odd prime residues modulo six give W+1≥9r/4: at r=3,4 the spans are at least six and eight respectively, and generally W≥3(r−1)−1. Therefore S<1 and u/(u+W+1)>21/25, since r(W+1)≥21. These comparisons use no cutoff on u.

## Upper envelope

Let q_j be the elementary symmetric sums in the reciprocals 1/a_i. Bonferroni gives h≤S−q₂+q₃. The coefficientwise inequality q₂²≥3Sq₃/2 holds: a four-distinct-variable monomial has coefficients 6 and 4, a squared-variable/triple monomial 2 and 1, and the remaining coefficients on the right are zero. Also q₂≤S²/2≤S/2. Hence h(S+q₂)≤S² and

    1/h ≥ 1/S+q₂/S².

Put v_i=(1/a_i)/S. The difference (r−1)/(2r)−q₂/S² is Σ(v_i−1/r)²/2. Since v_i−1/r=(H−a_i)/(r a_i) and mean((a_i−H)²/a_i)=mean(a_i)−H, this sum of squares is at most (mean(a_i)−H)/(ru). The harmonic mean minimizes mean((a_i−c)²/a_i) over real c, so taking c=mean(a_i) shows mean(a_i)−H≤V/u. Thus

    F₀/(Dr²) ≤ V[1+1/(2u)]/(ru).

Write m and M for the extreme a_i. The identity V=(mean(a_i)−m)(M−mean(a_i))−mean((a_i−m)(M−a_i)) gives V≤(W+1)²/4−(W−2)/r. There is an interior base since r≥3, and both its distances from the extremes exceed one. Their product is at least M−m−1≥W−2. In the range u>r(W+1)²/4 the extra variance cost V/(2u) is smaller than 1/(2r). Consequently F₀<Dr(W+1)²/(4u)<1, the last step using D<2rC/u and the assumed bound for C.

## Lower envelope

The AM–GM and harmonic-mean estimate of the [signed proof](../prime-spread-and-euler-cores/signed.md) gives, at signed parameter zero,

    uF₀/(Dr) > V₀−B,       V₀=uV/(u+W+1),
    B=n₂/r+r²/12+r²/[12(u−1)]+1/u < r²/12+1.1.

Here n₂ counts exponents two. The last two small errors are below .1 since u>r(W+1)²/4≥81r³/64 at r≥3. At r=3, V₀>(21/25)(25/6), from extreme separation at least five. At r≥4 the modulo-six spacings give V₀>(21/25)(r−1)(3r−5)/4, by summing squared pairwise differences. These estimates imply both B<(2/3)V₀ and V₀−B>3r²/25. For r≥4 either comparison follows by expanding at r=4, where the constant, linear and quadratic coefficients in the difference are positive.

Thus F₀>3Dr³/(25u) and F₀>DrV/[3(u+W+1)]. The latter exceeds D(W+1)²/[16(u+W)] since V≥(W−1)²/(2r), W≥6 and u>r(W+1)²/4. By (3) the actual integer F is below one. It is at most zero, forcing E≥(g−f)F₀/r² and proving (2). If F cannot be zero modulo 2r² it is at most −1, proving the additional bound.

Finally (g−f)/f≥r/(u+W) from the single reciprocals in the expanded product. Since u/(u+W)>21/25 and D≥1, the first bound in (2) exceeds r²f/(10u²). If D≤0 then E≥2C(g−f)≥2f/u, and the small-cofactor assumption implies u≥r(W+1)/√2≥r² since C≥1. This proves (1) in that case too. At excess two, r²f/(10u²)≥r²u^(r−2)/10≥9·3/10>2.

Team Nonexistence found the sharper harmonic upper envelope and all-size excess-two cofactor estimate. The director used the sign of the integer F to obtain the arbitrary-excess alternative and the explicit range in (1). Team Nonexistence independently obtained the factor 16 and the divisibility improvement in (2), and sharpened the denominator in (1) from 12 to 10. [Exact numerical controls](review.py)
