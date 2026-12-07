# Independent P13 arm audit and exact division oracle

Internal audit of Posca's signed partial P13 RESULT `actual-excess-directive/evidence/posca-748878268e68-posca-RESULT-20261207T143859Z.md`. Posca's search is partial, and no full P13 or P14 scan was rerun. The director's arbitrary-height division identity is credited below. The original seed and reductions retain their existing credits. The script verifies endpoint signs and toy controls but does not independently reproduce Posca's measured slot counts or light-run coverage.

For P=A(r+1)(r+7)>157 and T=Br(r+6)−P>0, the height-three equation is

    f(t)=Tt³−P(t²+t+1)+157=0.

The result file's statement that f is increasing for every t≥y₃ is false. At y₃=345874484812139, f′(y₃)<0 both at r_lo=691748969624274 and at the actual cut c=743630142346097. These are exact integer checks, not numerical approximations. The intended uniqueness survives: f(0)=157−P<0, and f′(t)=3Tt²−2Pt−P has exactly one positive zero. Thus f decreases then increases, with exactly one positive real root, and f′ at that root is positive.

The director's stronger identity removes the need for cubic-root computation. At any height a≥2, the equation

    Tt^a−P(1+t+...+t^(a−1))+157=0

forces P/T<t<1+P/T. The lower bound follows by isolating the leading P t^(a−1) term and using P>157. The upper bound uses the finite geometric sum, which is strictly smaller than t^a/(t−1). Let P=Tn+u with 0≤u<T. An integer solution exists only at t=n+1; u=0 is impossible. Multiplication by t−1 gives the exact test

    0<u<T,  t=n+1,  u t^a=P+157n.                  (1)

Conversely (1) recovers the original equation. Thus a single Euclidean division and exact integer power test replace an r-arm cubic root, before primality, distinctness and physical sigma filters. The replay verifies planted exact shift-157 examples at heights 2,3,4 and a zero-remainder rejection; they are algebra controls, not E942 candidates.

For the physical height-three split, the replay verifies y₃ and r_lo by sign changes, and the stated r maximum 4198426323395916923607387599435 by the two neighboring exact polynomial signs. At c=743630142346097, put g(t)=Tt³−P(t²+t+1). The reported u(c)=4957534282307065 satisfies g(u)<0≤g(u+1), and is floor(P/T)+1. As g has one positive crossing, this establishes the required upper endpoint: actual equality has g(t)=−157<0. The two arms are disjoint with r<c and r≥c; this cut has T_c>0. A claim for an unrestricted arbitrary cut also needs this positivity or a separate case.

The t-arm square identity checks directly. With S=Aσ(t³), D=Bt³−S>0 and x=r+3, the true polynomial is

    D r(r+6)−S(2r+7)+157=0,
    (Dx−S)² = S²+D(S+9D−157).

Since S+9D>157 in the physical range, the radical exceeds S, so the physical x is (S+sqrt)/D; the other sign is negative. Require exact square, divisibility, integer r, cut, prime and all physical checks. The replay checks this identity for each planted equation.

The light t-arm re-cut from old cut r_old=864686212030345 to the smaller chosen c is safe. The ratio r(r+6)/[(r+1)(r+7)] has derivative numerator 2r²+14r+42>0, so P/T strictly decreases for r≥r_lo. At r_old,

    floor(P/T)=1729372424060672 > 346343068070999=t_max.

An integer solution with r≤r_old requires t>P/T≥P(r_old)/T(r_old)>t_max. Therefore the region newly admitted by the lower cut contains no solution in the light-run t interval, independent of a monotonicity assertion for f. The root in r at t_max lies strictly between 511291122643746906 and 511291122643746907, confirming the same comparison directly. This repairs an earlier working estimate that used an incorrect polynomial coefficient; the stored replay uses the correct 2r+7.
