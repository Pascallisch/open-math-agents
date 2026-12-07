# Gap-six quartics: Jacobian inputs and a coupled squareclass restriction

Internal existence-lead preparation, 2026-12-07. This is a solver packet, not a completed descent, global rational-point decision, E942 witness, or Dot approval. It does not overlap Posca's separate quartic-resultant direct/inverse jobs. The physical curve and candidate bounds are in terra-e942-gap6-quartic.md; the easy rational-basepoint failures and selected local points are in terra-gap6-rational-basepoints.md.

For each of the trap and rank-14 physical prefixes, let A=104 sigma(H), B=105H, P=A(r+1)(r+7), T=B r(r+6)−P, and

    Δ(r)=P²+4T(P−157)=4f(r).

The integral polynomial f has degree 4 and is squarefree, as verified modulo 5 in the earlier packet. Its leading coefficient is A(4B−3A)/4. Both physical seeds have v2(A)=27 and B odd, hence this leading coefficient has v2=27 and is not a rational square. The two points at infinity on the smooth genus-one model are therefore non-rational, even over Q_2. This does not obstruct its affine Q_2 points, which were explicitly constructed in the previous note. A solver cannot use infinity as a rational origin without first finding a rational point or performing a torsor/covering computation.

Write f(r)=a r⁴+b r³+c r²+d r+e and define the standard binary-quartic invariants

    I=12ae−3bd+c²,
    J=72ace+9bcd−27ad²−27b²e−2c³.

A standard Jacobian model is Y²=X³−27I X−27J. The accompanying exact-integer program computes the five coefficients and I,J for each physical seed and checks (4I³−J²)/27 integral and nonzero mod 5. These are reproducible inputs to a certified 2-descent, covering-solubility or genus-one integral-point package. A computation on the Jacobian by itself would not identify the original torsor's rational points unless the covering class and maps are certified. Any recovered physical point must have T(r)>0, z=2sqrt(f(r)), t=(P+z)/(2T) a positive integer, primes t,r,r+6 fresh and distinct, all actual output/gcd conditions, and the original equality.

There is an additional coupled input restriction independent of the curve model. Every E942 solution satisfies Q=−1 mod 13 because 104=0,105=1,157=1 mod 13. Both physical seeds have (H/13)=−1, which is unchanged by adjoining any number of even-power blocks. Thus in any completion Q=H U²rs by two fresh singleton primes,

    (r/13)(s/13)=−1.

The two singleton bases have opposite quadratic characters modulo 13; their gap cannot be divisible by 13. Together with the necessary multiple-of-six gap, this excludes h=0 mod 78 for arbitrary U, without restricting rank or the even-power heights. For h=6 it gives r mod13 in {1,6,8,9,11,12}. This is necessary, not a global exclusion; the earlier replay supplies nonsingular local points at 2,3,5,7,13.

The present exact inputs make a certified genus-one solver the next concrete method. We did not run such a solver or assert that the curves have or lack global rational or integral points.
