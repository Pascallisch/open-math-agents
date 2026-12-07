# Audit of director's all-height two-block divisor identity

Independent arithmetic audit, 2026-12-07. The general identity and exponent bounds are the director's. These are necessary conditions for the stated fixed seeds, not an E942 witness, a completed finite enumeration, or Dot approval.

For either physical seed H, set A=104 sigma(H), B=105H=A+d and consider distinct fresh primes r,s with r at height e>=1 and s a singleton. If the actual final defect is κ, then

    x=d r^e−A sum_{j=0}^{e−1}r^j,  x s=A sigma(r^e)+κ,
    x(s+1)=B r^e+κ,
    (r−1)x=(dr−B)r^e+A.

Consequently x divides the exact integer

    W=B(A+κ)−dκr,

because (dr−B)(B r^e+κ)=B(r−1)x−W. For both physical seeds and κ in {1,19,−157}, exact gcd(d,B(A+κ))=1 and d>1. Hence W cannot vanish for any integer r.

The previously verified square-boundary inequalities show that any positive x with e>=2 has r>=y=floor(A/d)+2. For each seed g=dy−B>0. Then

    x>g r^(e−1),    |W|<=B|A+κ|+d|κ|r.

At r=y, the replay verifies g y^(E−1)>B|A+κ|+d|κ|y for E=6 on the trap and E=5 on the later square seed, for all three κ; it also checks that the same sufficient inequality fails at E−1. Dividing by r shows the comparison persists for all r>=y and e>=E. Since nonzero W must have |W|>=x, these heights are impossible. This verifies a sufficient cutoff, not its optimality.

For κ=−157, actual equality forces sigma(final)=2 mod 3. Both seed outputs are 2 mod 3, while an admissible singleton has s=1 mod 3 and sigma(s)=2 mod 3. Thus sigma(r^e)=2 mod 3. Heights e=2,3 cannot do this; e=4 requires r=1 mod 3; e=1 likewise requires r=1 mod 3. Height e=5 always gives sigma(r^5)=0 mod 3 for r distinct from 3 and is forbidden for all three κ. For κ=1 or 19, the final output must instead be 1 mod 3, so e=1 is impossible and only e=2,3,4 remain after the trap cutoff. Any additional restrictions must be applied with the actual full output and distinctness of r,s.

No general elimination of the direct e=4 case follows from the checked small-output filters. On the trap take r=345874484812237, prime by Pocklington witness 2 using certified prime 21622560941 | r−1 with 21622560941>sqrt(r); the verifier proves the factor prime by trial division. This r is 1 mod 3 and 2 mod 5. The actual prefix H r⁴ has positive x and passes both gcd(H r, sigma(H r⁴))=1 and gcd(sigma(H r⁴),105·157)=1. The last equation has the same input radical as H r⁴.

Indeed infinitely many fresh prime s=1 mod 105·157·H·r can be taken above sigma(H r⁴); their true output s+1 then preserves both gcd filters and yields the target output 2 mod 3. Nonetheless this particular r cannot complete the equation: for κ=−157 the exact W mod x is the nonzero value recorded in the replay. The infinite local control is a congruence/filter countercontrol, not an assertion of exact equality.
