# Deficiency-free low-target design: 3 times a prime-square core

Take N=3h², h squarefree, gcd(h,30)=1, all prime factors of h greater than 6. If σ(N)=2N+6, N is odd weird: every divisor at most 6 is 1 or 3, whose subset sums omit 6. This is the literal low-target cut; no claim of an exact solution is made. The equation is

  2σ(h²)=3(h²+1).                                         (1)

This is an unrestricted-rank candidate family outside the fixed 1365 deficiency-six core. For each q|h, put F(q)=q²+q+1. As 3∤h, v3(σ(h²))=1. Precisely one q satisfies q≡1 mod3, and F(q) supplies exactly one factor 3. For every odd prime ℓ≠3 dividing σ(h²), (1) yields h²≡−1 mod ℓ; hence ℓ≡1 mod4 and ℓ∤h. In fact ℓ≡1 mod12 because every non-3 prime factor of a Φ3 value is 1 mod3.

Since F(q)≡3 mod4 if q≡1 mod4, and 1 mod4 if q≡3 mod4, the factorwise output condition forces the unique 3-supplying q≡1 mod12, while all other primes r satisfy r≡11 mod12. Thus inputs 7,11,23 are impossible: F(7)=3·19, F(11)=7·19 and F(23)=7·79. This is an exact output-prime obstruction, not just an aggregate Jacobi test.

A more directed subfamily takes q=13 and requires 47|h. These have F(13)=3·61 and F(47)=37·61. Equation (1) then forces 61²|h²+1. Writing h=611 z, the two exact Hensel classes are

  z≡1414 or 2307 mod 3721,

because 611 is a unit and the roots of −1 mod 61² are 682 and 3039. In particular 61 cannot divide h. If z is a final prime, these classes can be combined with z≡11 mod12, and its Φ3 output factors must all be 1 mod12 and avoid h. They are necessary conditions only.

For an actual fixed square-root prefix A and a final prime r, set S=2σ(A²), D=3A²−S. The exact inversion of (1) is

  D r²−S r−(S−3)=0,
  K²=S²+4D(S−3),   r=(S+K)/(2D) when D>0.

D>0 is forced for a final positive r, because σ(A²)/A² must be strictly less than the target ratio in (1); equivalently the left quadratic has no positive solution for D≤0 when S>3. Require K a nonnegative integer, 2D|(S+K), r prime, fresh, r≡11 mod12 and the actual output tests. These are exact conditions, not a finite-rank search.

Control A=13·47=611 gives S=826062, D=293901 and discriminant 1653496692480. Its integer square root is 1285883, with remainder 1602791; hence there is no integer terminal r. Its real positive root is <4, independently violating the required r>47. This is an obstruction only for the three-square-base prefix A=611, not for all larger prefixes.
