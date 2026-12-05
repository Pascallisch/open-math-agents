# A genuine d=4 lattice precursor and an all-exponent family exclusion

M=45=3²·5 is an actual odd deficient, 3-lattice-complete precursor:

    σ(45)=78=2·45−12,   s(45)=33.

Every multiple 0,3,...,33 is a proper-divisor subset sum; the only missing ordinary sums are 2,7,11,22,26,31. Thus G=3 and normalized d=D/G=4. `d4_lattice_45_family.py` checks the actual divisor sums. This is a precursor, not an odd-weird-number candidate by itself.

In fact it is the only odd D=12 core divisible by 3 with at most two prime bases. A pure 3-power would require (3^a+1)/2=12. If M=3^a5^b, multiplying the deficiency equation by 8 gives

    3^a5^b+3^{a+1}+5^{b+1}=97,

whose unique positive-exponent solution is a=2,b=1. If the other base q≥7, saturation gives I(M)<(3/2)(7/6)=7/4, so D(M)>M/4; D=12 forces M<48. The only remaining two-base values 21,33,39 have deficiencies 10,18,22.

## One additional fresh prime power cannot retain D=12

The director supplied the following all-exponent extension, independently checked here. There is no M=3^a5^b p^e with a,b,e≥1, fresh prime p≥7, and D(M)=12. This does not exclude three-base cores with another factorization or four-base cores.

Put x=3^a, y=5^b, z=p^e, R=σ(p^e), and H=3^a5^b. If e=1, I(H)<15/8 and D(H)≥6 imply from p=(σ(H)+12)/D(H)=2H/D(H)−1+12/D(H) that p<17. Thus p∈{7,11,13}. The exact equation is

    y[(15−p)x−5(p+1)] = 3(p+1)x−p−97.

For p=7, a=1 gives y=2; for a≥2, y=3+2/(x−5), strictly between 3 and 5. For p=11, a=1,2 give no positive power of 5, while a≥3 gives y=9+108/(x−15), between 9 and 18 inclusive. For p=13, a≤3 is impossible; x=81 gives 25<y<125, and x≥243 gives 21<y<25. None is a positive power of 5.

For e≥2, the equation becomes

    y=(3x−1−96/R)/(T x−5),  T=15−16z/R.

As e varies, exact endpoint bounds are

    71/57≤T<9/7    (p=7),
    59/133≤T<5/11  (p=11),
    41/183≤T<3/13  (p=13).

For p=7, x=3 gives negative y and x≥9 gives y<5. For p=11, x≤9 gives negative y and x≥27 gives 5<y<25. For p=13, x≤9 gives negative y, x=27 gives 25<y<125, and x≥81 gives 5<y<25. The rational endpoint checks are in the script.

For every p≥17, the exact expression for D(Hp), regarded as a function of x,y, has positive coefficients and is minimized at x=3,y=5, where it is 6(p−4)≥78. Moreover D(Hp^e) strictly increases with e because I(H)<15/8<2(p−1)/p. Thus no e works.

Correction of an interim message: the first draft incorrectly simplified the p=11 and p=13 singleton rational expressions. The formulas and proof displayed above are the corrected ones; the director identified the algebra error. The finite controls in the script supplement, but do not replace, the all-height inequalities.
