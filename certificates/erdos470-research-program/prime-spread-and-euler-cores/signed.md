# Prime spread at every rank and every set of exponents

Write d(n)=2n−σ(n). Let C be an odd integer with D=d(C)>0 and k=∏p_i^e_i, where p_i are r≥3 distinct odd primes coprime to C, with e_i≥1. Suppose |d(Ck)|≤D. Set u=min p_i, W=max p_i−u, and n₁ equal to the number of exponents one. At u≥32r³ the integer

    F = D(Σp_i+n₁+binom(r,2))−2Cr²

satisfies the two strict inequalities

    D(W+1)²/[1000(u+W)] < F < 2Dr(W+1)²/u.                       (1)

In particular (W+1)²>u/(2Dr). All exponents, the rank and support of C, the spacing of the primes, and the sign of d(Ck) are unrestricted within the stated assumptions. The same estimate applies to the lower-rank equality d(Ck)=d(C) in the large-cofactor descent, to strict deficiency decreases and to positive excess through D. For r=3, exponent profile (1,2,2), the integer F is exactly D(Σp_i+4)−18C from the sharper special-case calculation.

Put f=∏p_i^e_i, g=∏S_(e_i)(p_i), η=d(Ck)/D and

    a_i=S_(e_i)(p_i)/S_(e_i−1)(p_i)=p_i+1/S_(e_i−1)(p_i).

Let S=∑1/a_i, H=r/S, h=1−∏(1−1/a_i), b_i=p_i+1_(e_i=1), and write bars for arithmetic means. Then

    2C/D = (g−η)/(g−f)=(1−η/g)/h,
    F/(Dr²) = [mean(b_i)+(r−1)/2]/r − (1−η/g)/h.                (2)

Since h≥1/(u+1), g≥u^r and |η|≤1, the absolute contribution from η/(gh) is below 2/u^(r−1).

## Upper bound

Let q₂=∑_(i<j)1/(a_i a_j) and q₃ the corresponding triple sum. Bonferroni gives h≤S−q₂+q₃. Here q₃≤Sq₂/3, q₃≤S³/6, and S≤r/u<1. Thus

    1/h ≥ 1/S+q₂/S²−S/6,
    (r−1)/(2r)−q₂/S² = ½ Σ_i[(1/a_i)/S−1/r]².

The absolute deviation inside the last sum is at most (W+1)/(ru): the largest 1/a_i is at most 1+(W+1)/u times the smallest. The exact identity mean(a_i)−H=mean((a_i−H)²/a_i) gives the upper bound (W+1)²/u. Since mean(b_i)≤mean(a_i), (2) now yields

    F/(Dr²) ≤ (W+1)²/(ru)+(W+1)²/(2ru²)+r/(6u)+2/u²
             <2(W+1)²/(ru).

For the last step use W≥2(r−1) and u≥32r³.

## Lower bound

AM–GM gives ∏(1−1/a_i)≤(1−1/H)^r. For every t>0,

    1/(1−exp(−t)) ≤ 1/t+1/2+t/12.

Indeed the equivalent inequality (t²−6t+12)exp(t)≥t²+6t+12 follows from the nonnegative exponential coefficients (n−3)(n−4)/n! in degrees n≥3. With λ=−log(1−1/H), one has 1/λ<H−1/2 and λ≤1/(H−1). The first inequality follows from λ=2artanh(1/(2H−1)). Taking t=rλ gives

    1/h < H/r+(r−1)/(2r)+r/[12(H−1)].

Let n₂ count exponents two and V=Var(a_i). For e_i=2 the difference a_i−b_i is 1/(p_i+1), and for e_i≥3 it is below 1/u². Also mean(a_i)−H≥V/(u+W+1) by the same exact identity used above. Therefore

    (u/rD)F > V₀−B,     V₀ = uV/(u+W+1),
    B = n₂/r+r²/12+r²/[12(u−1)]+(2r+1)/u
      < n₂/r+r²/12+1/100.                                       (3)

We verify B<99V₀/100. First suppose W≤u/20. Then u/(u+W+1)>19/20. For r≥4, each sorted difference a_j−a_i exceeds 2(j−i)−1. The pairwise formula for variance gives

    V ≥ r^(−2) Σ_(s=1)^(r−1)(r−s)(2s−1)²
      = (r−1)(2r²−2r−1)/(6r) ≥ r²/6.

It follows that 99V₀/100 exceeds (99/100)(19/20)r²/6, which is greater than r²/12+1.01 for r≥4. For r=3 compare the b_i, whose pairwise differences are integers at least one. Because 0≤a_i−b_i≤1/u, their variance loses at most the factor (1−1/u)². If n₁=0 the minimum variance of the b_i is 8/3. If n₁≥1 their minimum is 14/9 and n₂/3≤2/3. To obtain these minima it suffices to take the two gaps among the p_i equal to two, since increasing any gap increases all crossing differences. The eight choices for the singleton indicators then give the stated values or larger ones. At u≥864, these two estimates separately give 99V₀/100 > n₂/3+9/12+.01.

If W>u/20, the two extreme entries give V≥(W−1)²/(2r)≥9W²/(32r). The function uW²/(u+W+1) increases with W, so V₀>u²/(1600r) by evaluation at u/20. At u≥32r³ this is at least .64r⁵, giving the same strict comparison with B.

Consequently (3) gives F>DrV/[100(u+W+1)]. Using V≥(W−1)²/(2r) and W≥4 yields the left side of (1). Since F is an integer, its positivity also gives the square-root spread bound. The threshold 32r³ is the same as the threshold 4(2r)³ used by the large-cofactor descent.

## A quadratic cofactor bound at positive excess

The same constants in (1) hold under the wider hypothesis |d(Ck)|≤D u^(r−2)/(100r). In (2) the absolute error is now below 1/(50ru). The last two terms of B after r²/12 are at most r²/[12(u−1)]+1/u+1/50<.023. In the closest three-base case with n₁≥1 one has (99/100)(19/20)(1−1/864)²(14/9)>1.459 while 2/3+9/12+.023<1.440. All other inequalities above have larger margins. The upper bound in (1) follows with the same constant.

In particular, for any odd N=Ck of excess 0<E≤u^(r−2)/(100r), the core C satisfies

    C>u²/[4r²(W+1)²].

Here D>0 automatically: if σ(C)≥2C then E≥2C(g−f)≥2u^(r−1). Also 2C/D=(1+E/(Dg))/h≥1/S≥u/r. Combine this upper bound D≤2Cr/u with (1) and the positive integral value of F. The allowed range includes E=2 for every r≥3 and u≥32r³. There are no parity, cofactor rank or exponent-pattern restrictions in this bound.

## Primitive abundance at arbitrary excess

The director showed that F>0 and the same upper bound in (1) apply at every positive excess when N is primitive abundant and its largest exactly dividing prime power X is sufficiently large. In fact

    X≥4(u/r)³,  u≥32r³   implies   0<F<2Dr(W+1)²/u.              (4)

Here all selected primes are distinct and r≥3, and X may lie in C. Any proper divisor is deficient, so C and Cu are deficient and 2C<D(u+1). Deleting one factor of the prime at X gives E<2N/X, since S_e(q)/S_(e−1)(q)=q+1/S_(e−1)(q) and qS_(e−1)(q)>q^e for e>1 (e=1 allows equality of the two denominators but strict deficiency remains). The upper bound for F persists since its signed positive excess contribution reduces F from its value at η=0.

For the sharper height bound use a=(g−f)/f and combine the exact equation (2) at η=−E/D with the deletion inequality. It gives

    2C/D < (1+a)/(a−1/X),
    urE/[D(g−f)] < ur(1+a)/[X a(a−1/X)].

If W≤u/20, set t=u/r≥288 and Y=(u+W)/r≤21t/20. Then a≥1/Y, and the right side is at most

    urY(Y+1)/(X−Y)
     ≤ (r²/4)(21/20)²(1+1/t)/(1−21/(80t²)) < 1.11r²/4.

This is the added cost in (3) beyond B for the zero signed parameter. For primes above three each consecutive block of i+1 primes has span at least 2 floor(3i/2): among any three consecutive odd integers at most two are prime. Reducing each pairwise distance by at most one gives

    V≥r^(−2)Σ_(s=1)^(r−1)(r−s)(3s−2)²=(r−1)(3r−5)/4.

For r≥6, (19/20)(r−1)(3r−5)/4 exceeds r²/12+1.01+1.11r²/4. For r=5 use W≥12 to obtain V₀≥121u/[10(u+13)]>12. At r=4, W≥10 gives V₀>10, while at W=8 the only admissible offsets are 0,2,6,8. The smallest variance of the b_i over the sixteen singleton choices is 29/4, giving V₀>7 after allowing the other corrections. At r=3 one has W≥6, so V₀≥25u/[6(u+7)]>4.13. If n₁≥1 then B<1.427. If n₁=0 the extreme separation is at least W−1/u, yielding V₀>5.9. All these bounds leave room for 1.11r²/4. Finally at W>u/20 the elementary estimates 2C/D<u+1 and a≥1/u bound the additional cost by r(1+1/u)u³/X≤1.01r⁴/4. This is below the available .64r⁵−B. This proves (4), including the case of any cube among the selected prime powers. The director supplied the arbitrary-excess transfer and the mod-six spacing bound. Team Nonexistence supplied the refined positive denominator estimate and constant four.

[Exact rational replay](check-all-rank-variance.py) · [Receipt](all-rank-terminal-variance.txt)
