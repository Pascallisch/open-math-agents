# All solutions at the two smooth quadratic output blocks

For S={3,7,19}, all positive integer q with q²+q+1 supported on S are 1,2,4,7,11,18,30. Replacing 7 by 13, they are 1,3,7,22,68. All positive odd q with q²+1 supported on {2,13} are 1,5,239.

Let ω²+ω+1=0. The Eisenstein integers Z[ω] are a Euclidean domain, with norm a²−ab+b². The two factors q−ω and q−ω² have gcd dividing ω−ω², of norm 3. Every split rational prime t=7 or 13, and 19, thus contributes just one choice of conjugate prime to q−ω. Generators of primes above 7,13,19 are respectively 3+ω, 4+ω and 5+2ω. The exponent of 1−ω is at most one: when 3|q²+q+1 we have q≡1 mod3 and v₃(q²+q+1)=1. The Eisenstein norm of a single factor q−ω is q²+q+1.

In factoring q−ω, absorb the multiples of three in each exponent into a cube and absorb the sign in the unit into that cube. There remains

    q−ω = (A+Bω)(x+yω)³.

The coefficient A+Bω ranges over products of one of 1,ω,ω², one of 1,1−ω, and one choice in {1,π,π̄,π²,π̄²} at each of the two split primes. In particular x,y are integers. The coefficient of ω gives

    Bx³+3(A−B)x²y−3Axy²+By³ = −1.

When B=0 or gcd(B,3A)>1 this has no integral solution. All remaining forms have nonzero leading coefficient. For the Gaussian case write q+i=(A+Bi)(x+yi)³. The valuation at 1+i is exactly one for odd q. The two conjugates of 3+2i over 13 cannot both divide q+i, since their common division would imply 13|2i. All Gaussian units are cubes. The possible coefficients are therefore 1+i times one of 1, 3+2i, 3−2i, (3+2i)², (3−2i)². The imaginary coefficient gives

    Bx³+3Ax²y−3Bxy²−Ay³ = 1.

PARI/GP 2.17.2 solves the resulting 255 forms via thue(thueinit(P,1),rhs). The flag 1 computes the data unconditionally. The checker reconstructs q, verifies its imaginary coefficient, and divides out the given primes to retain exactly the smooth positive solutions. The absolute values and multiplicities of all solutions are finite outputs of the Thue calculation. For the Gaussian case the reported solutions are odd. [PARI documentation for thue and thueinit](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#thue) · [Complete source](solve_smooth_quadratics.py) · [Receipt](smooth-thue-check.txt)

Thus the first triple allows no nonlinear base except 11²; the second triple allows no nonlinear blocks except 7² and 5³. The first follows after excluding 7 because it divides N+1. For the second, 3 is excluded for the same reason; the Gaussian root 239 is excluded since its cube requires 239+1, which has prime divisor 5 outside {2,3,13,19}. Testing all successor orders at 11,7,5 gives exactly the indicated exponents, as in the [arbitrary-exponent certificate](arbitrary-powers.md). The earlier rational upper bounds obtained from geometric tails already suffice for their stated exclusions and do not require software for cubic Thue equations.
