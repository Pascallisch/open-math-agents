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

## Every odd prime dividing A has a unit local point

For both physical seeds gcd(A,3·157·B)=1. Let ell be any odd prime divisor of A; then ell>=5 and ell does not divide 6·157·B. Modulo ell, the full coupled equation becomes

    t² r(r+6)=−157/B.

For nonzero r,r+6 the quadratic-character sum over F_ell satisfies sum_r chi(r(r+6))=−1. Indeed substituting u=r+3 reduces it to the standard count for u²−9, or equivalently to counting (u−v)(u+v)=9. Therefore (ell−3)/2 eligible r have positive character and (ell−1)/2 have negative character. Both counts are positive. One can choose r so the right side divided by r(r+6) is a square, then choose nonzero t. The derivative of the original equation with respect to t is −2B t r(r+6), a unit, and Hensel lifts to a Q_ell point with t,r,r+6 units.

Thus **every odd prime divisor of A** is locally soluble in this way, without factoring the potentially huge A. This eliminates one natural source of local obstruction, but says nothing about primes outside A, the real place, or a global rational point. The independent terra-gap6-A-primes-local.py checks the character counts and explicit nonsingular residue controls at ell=11,13,79,311 for both seeds; the proof covers all odd prime factors.

## Irreducible quartic fields

The two normalized quartics are irreducible over Q, an additional certified input for a quartic-field or 2-cover computation. The trap polynomial modulo 31 has ascending coefficients [16,4,15,2,7]; the rank-14 polynomial modulo 29 has [7,13,10,15,18]. In each case the exact finite-field replay checks that the degree-four reduction has gcd 1 with both X^ell−X and X^(ell²)−X. Any reducible quartic over a finite field has a factor of degree one or two, so these reductions are irreducible. The leading coefficients remain nonzero modulo the respective primes; Gauss's lemma then gives irreducibility over Q. This is a field certificate, not evidence that the genus-one torsor has or lacks rational points.

## Exact bounded decision test and cost

The saturation-derived r intervals in terra-e942-gap6-quartic.md make an unconditional finite decision procedure available even without a rational point: enumerate r in the interval with r mod 840 in {31,271,451,691} and r mod 13 in {1,6,8,9,11,12}; form Δ(r), require a nonnegative integer square z²=Δ, require t=(P+z)/(2T) to be integral and in one of the required mod-105 classes, then certify t,r,r+6 prime, freshness, all actual divisor sums and gcd filters, and equality. These are necessary and sufficient checks inside the proven interval.

The 24 CRT residue classes modulo 10920 have exactly 9227310600870145564523995551 slots in the trap interval and 707434447796834860153981657 slots in the rank-14 interval, before any primality or discriminant test. The counts are computed by endpoint arithmetic, without scanning. Thus this is effective but not an affordable naive search. A certified genus-one descent or a divisor theorem may reduce the work; no such completion is claimed. General effective hyperelliptic bounds also apply to the squarefree quartics, e.g. Bérczes–Evertse–Győry, “Effective results for hyper- and superelliptic equations over number fields,” https://doi.org/10.5486/pmd.2013.5748, https://arxiv.org/pdf/1301.7168, but no numerical use of those bounds is claimed here.
