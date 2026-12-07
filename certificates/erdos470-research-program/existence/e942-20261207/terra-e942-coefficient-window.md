# True-shift coefficient window for two terminal blocks

Internal constructive note and two physical controls, 7 December 2026. The earlier general terminal inversion and fixed-prefix two-repeat procedure are in `repeated-pair.md`; its antecedent and Alekseyev source discussion apply here. The coefficient-window specialization below is not claimed as a new general inversion or an E942 solution. The first actual seed, the second seed and the numerical checks are recorded explicitly. No Posca P17/P18, Thing 2 T30 or bounded candidate grid was run.

## General window and converse

Take A,B,κ positive integers, B>A, d₀=B−A, and an integer n≥1 satisfying

    A−κ>n d₀,     h=(n+1)B−(n+2)A>0.                 (1)

For t≥floor((n+1)B/h)+1 and any a≥1, write V=1+t+...+t^a, C=AV, D=Bt^a, d=D−C. The strict geometric bound V/t^a<t/(t−1) and (1) give

    n < (C−κ)/d < C/d < n+1.                          (2)

Indeed the lower inequality follows from V≥t^a and A−κ>n(B−A); the upper follows from (n+2)At<(n+1)B(t−1). In particular d>0 and C>κ.

Suppose a last prime power r^e must satisfy the *true* shifted equation

    Cσ(r^e)=Dr^e+κ.                                   (3)

For e=1, r=(C−κ)/d lies strictly between consecutive integers. For e≥2, rearranging (3) gives d r^e=C(1+...+r^(e−1))−κ. Since C>κ and 1+...+r^(e−1)<r^e/(r−1), it follows that C/d<r<C/d+1. Thus the only possible integer base is r=n+1. If n+1 is composite, no last prime power exists at any height.

If r=n+1 is a fresh prime, put W=C−n d>0. Multiplying the exact equation by r−1=n gives the exact converse criterion

    W r^e = C+nκ.                                    (4)

For any fixed t,a, a single exact division by W followed by a prime-power test decides every e≥2. If (4) holds, r is distinct and coprime to the true input prefix, and all specified support conditions are checked, (3) is the literal target equation; no formal divisor sum is substituted. This is a useful candidate generator, but the window alone does not guarantee the division or the required prime.

## Two supported seeds

For G₁=317⁴·967·991·997·1033·1051·1087, the actual values are

    G₁=11385835826494228706595218569,
    σ(G₁)=11489257767149218629199593472,
    A=1194882807783518737436757721088,
    B=1195512761781894014192497949745.

Both gcd(G₁,σ(G₁)) and gcd(σ(G₁),105·157) are 1. At κ=157, (1) holds with n=1896 and the threshold is t≥16207634. The sole putative base at e≥2 is 1897=7·271, so no fresh prime power r^e completes the target for any t at or above that threshold and any a,e≥1.

For the similarly supported G₂=317⁴·967·991·997·1033·1051·1093,

    G₂=11448683126364482038922331091,
    σ(G₂)=11552617644541585643698855936,
    A=1201472235032324906944681017344,
    B=1202111728268270614086844764555.

Its two gcd checks are also 1. The window has n=1878, threshold t≥16663073, and sole possible repeated base r=1879, which is prime and fresh. The director observed a uniform closure here as well: with V≥t^a,

    r²W−(C+nκ)
      ≥ [((r³−1)A−n r²B)t^a]−nκ.

The bracket equals 1778022431768453257030216739572782, exceeding nκ=294846. Thus r²W>C+nκ for every t,a, so the unique-base test fails for every e≥2; e=1 already fails (2). This excludes exactly these two-block completions at the stated t floors. It does not exclude additional fresh blocks or t below the floors.

## Literal controls

For both seeds, t=1000000000000000079 is a certified prime, a=930 gives an actual deficient Q₀=Gt^930 of 16,769 digits, and the true σ(Q₀) passes both project gcd checks. For G₂, the one-division quotient floor is 2384 with nonzero remainder, far below 1879²=3530641, illustrating (4). The fully multiplied Q=G₂t^930·1879⁴ is also a real supported integer: its literal σ(Q) passes both gcd checks, F=104σ(Q)−105Q−157>0, and actual E(315Q)=942+6F>942. This positive control is not an E942 witness; no semiperfection or missing-excess certificate is asserted. The script records SHA256 of the actual F rather than printing its thousands of digits.

Finally, a separate induced-coefficient algebra control A=9778, B=14265, t=101, a=2, κ=157 has n=2, r=3 and e=2, and satisfies (4) and the true shifted equation exactly. Its coefficients do not claim an E942 seed; it checks the converse without turning a formal congruence into a candidate.
