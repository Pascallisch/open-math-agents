# Prime clusters in a least odd weird number at arbitrary excess

Let N be an odd abundant integer all of whose proper divisors are deficient. A least odd weird number would have this property. Choose any r≥3 distinct prime factors p_i of N, taking their full powers in f=∏p_i^e_i. Write C=N/f, D=2C−σ(C), u=min p_i, W=max p_i−u and X=max_{p^a exactly dividing N}p^a. Assume

    u ≥ 32r³,                       X ≥ 4(u/r)³.

There is no restriction on the positive excess E=σ(N)−2N. If n₁ exponents in f equal one, then the integer F=D(Σp_i+n₁+r(r−1)/2)−2Cr² satisfies

    D(W+1)²/[1000(u+W)] < F < 2Dr(W+1)²/u.

In particular (W+1)²>u/(2Dr) and C>u²/[4r²(W+1)²]. The height condition holds whenever one selected prime has exponent at least three. A prime power anywhere in N can also satisfy it. All choices of cofactor rank and exponents are allowed. Large remaining cofactors and clusters outside the hypotheses remain possible.

## Replacing the signed-excess hypothesis by a height condition

Use the harmonic-mean inequality and notation of the [signed theorem](signed.md). With g=σ(f), the integer F equals its real value F₀ at signed parameter zero minus r²E/(g−f). Thus the old upper bound still holds. For the lower bound, the same elementary calculation gives

    uF/(rD) > V₀ − n₂/r − r²/12 − r²/[12(u−1)] − 1/u − T,
    V₀=u Var(a_i)/(u+W+1),               T=urE/[D(g−f)].

Here a_i=p_i+1/(1+⋯+p_i^(e_i−1)) and n₂ counts exponents two. The two small rational errors total below .01. Removing one copy of a prime attaining X leaves a deficient divisor; the ratio of the neighboring geometric sums gives E<2Cf/X. For each i, the proper divisor C times the other r−1 prime powers is deficient. Its r−1 abundance factors have (1−1/a_j) as reciprocals. Hence

    2C/D < 1/[1−(1−1/(u+W+1))^(r−1)] ≤ 1+(u+W)/(r−1).

The last inequality is Bernoulli applied to the reciprocal power. The proper divisor Cu also gives 2C/D<u+1. Expanding g/f gives (g−f)/f≥r/(u+W) and (g−f)/f≥1/u. Consequently

    T < min{u(u+W)[1+(u+W)/(r−1)],  ru²(u+1)} / X.

Team Nonexistence sharpened the estimate at small W. Put a=(g−f)/f, t=u/r, Y=(u+W)/r. The exact identity 2C/D=(1+a+E/(Df))/a and E<2Cf/X imply E/(Df)<(1+a)/(Xa−1) whenever Xa>1. For W≤u/20 we have t≥288, a≥1/Y, Y≤1.05t, and X≥4t³>Y. The function (1+a)/[a(Xa−1)] decreases for a>1/X. Hence

    T < urY(Y+1)/(X−Y) < 1.11r²/4.

Indeed (21/20)²(1+1/t)/(1−1.05/(4t²))<1.11. Also V₀>(19/20)Var(a_i). Every prime here is 1 or 5 modulo 6. Across s positions the difference of the prime bases is at least 3s−1 by the alternating spacings 2,4 in those two residue classes. The difference of the a_i is therefore at least 3s−2, and their variance is at least

    r^(−2) Σ_(s=1)^(r−1)(r−s)(3s−2)² = (r−1)(3r−5)/4.

For r≥6, .99·.95(r−1)(3r−5)/4 exceeds 1.01+r²/12+1.11r²/4; expanding the difference at r=6 gives a positive constant, linear and quadratic coefficient. For the smaller ranks use V₀≥u(W−1)²/[2r(u+W+1)], which increases with W. At r=5, W≥12 gives V₀>12. At r=4, W≥10 gives V₀>10. The only other four-prime layout is (0,2,6,8), for which inserting all sixteen singleton-indicator choices into the offsets gives minimum variance 29/4. Replacing these shifted offsets by the actual a_i loses at most the factor (1−1/u)² on the variance, since their pairwise separations are at least one before perturbation. Thus V₀>7 in that layout. At r=3 the extreme prime bases differ by at least six, giving V₀>4.13. With a singleton n₂/3≤2/3; without a singleton the difference of the extreme a_i is at least W−1/u, giving V₀>5.9. In every case uF/(rD)>.01V₀.

For W>u/20 the signed theorem gives V₀>u²/(1600r)≥.64r⁵. The earlier wide-interval estimate gives T<1.01r⁴/4, again leaving more than .01V₀ after all losses. In both ranges Var(a_i)≥(W−1)²/(2r); substitution proves the displayed lower bound (W≥4, u≥864). Finally 2C/D=(1+E/(Dg))/[1−f/g]>1/Σ_i(1/a_i)≥u/r. The cofactor bound follows.

## Using the congruence in a search

For both this theorem and the signed theorem let m be the least **positive** residue of D[r+n₁+r(r−1)/2]−2Cr² modulo 2D, choosing 2D for residue zero. Every p_i is odd, so F≥m. A candidate necessarily satisfies (W+1)²>mu/(2Dr), which can be stronger than using F≥1. The reduction applies to any rank r≥3 under the respective hypotheses.

Team Nonexistence proved the signed variance theorem. The director extended it to arbitrary excess via primitive prime deletion and the height X, and Team Nonexistence tightened the height constant to 4 by using the exact abundance identity. The director independently checked the inequalities and the three small-rank cases. [Cohen, 1983, Theorem 1 and Remark 1](https://doi.org/10.1017/S1446788700019819) · [Exact replay](replay.py)
