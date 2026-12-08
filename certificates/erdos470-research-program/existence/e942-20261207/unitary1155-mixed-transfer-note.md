# The unitary-1155 results and the physical +157 equation

Internal note, 8 December 2026. This is an algebraic reduction, not a witness or a claim of global exclusion. The producer's computation and the earlier sources retain their credit.

Thing 2's rank-three result concerns exactly 385T−384σ(T)=1, under the stated unitary-1155 reduction; the seed extension concerns T divisible by 547·1291 and requires coprimality of the fresh part. See [the director's reconstruction](../../synthesis/thing2-1155-rank-three-review.md) and [the two-block divisor tests](../../synthesis/two-block-unit-shift-divisor-tests.md). Neither transfers to 104σ(Q)=105Q+157: the latter requires σ(Q)/Q=105/104+157/(104Q), while the former requires σ(T)/T=385/384−1/(384T). The shifts have opposite signs, and their limiting ratios differ. No map preserving the needed prime support, coprimality, and rank is supplied by a numerical similarity of coefficients. In particular, the 547·1291 extension is conditional on that seed and is not an exclusion for the mandatory 317-supported Q. Thing 2's rank-three enumeration was independently reconstructed internally; external referee review was pending in the cited source.

## Fixed-prefix mixed square/singleton divisor certificate

Let H be a fixed positive supported prefix and Q=Hp²r with distinct fresh primes p,r, both greater than 942 and coprime to H. Put A=104σ(H), B=105H, d=B−A, and C=157. The target is

    (d p²−Ap−A) r = A(p²+p+1)−C.                  (1)

For physical H, A≥104σ(317)=33072, so the right side of (1) is positive and F=d p²−Ap−A>0; hence d>0. Reducing (1) and F modulo F gives F | Bp²−C and therefore

    F | ABp+AB−dC.

Eliminating p yields the necessary fixed-integer division

    F | K,   K=d[(AB−dC)²−A²BC].                   (2)

Indeed, if L=ABp+AB−dC, then d(AB−dC)² + A(AB)(AB−dC) − A(AB)² is divisible by F because L is, and it equals K. Equivalently this is the resultant of F and L; it may have either sign. For the actual support 3∤H, v₃(BC)=1, so BC is not a square and K is nonzero. This avoids a zero-resultant branch for every physical prefix. For a general fixed H outside the support, K=0 can occur if d=0 or (AB−dC)²=A²BC; do not use a divisor enumeration in that branch without a separate argument.

For each positive divisor f of |K|, recover a possible p from d p²−Ap−A=f using an exact square discriminant A²+4d(A+f), then test integrality, primality, freshness and support, and compute r from (1), requiring exact positive division, a distinct fresh prime, and direct equality. Every physical completion of this particular shape appears; a partial factorization of K does not decide the remaining divisors. Heights other than p² and r¹, and prefixes H varying through infinitely many possibilities, are not covered. The identity is a direct specialization of the previously recorded general terminal-resultant technique, not a claim of a new general method; compare the earlier +157 two-singleton resultant in [Posca's assignment](../../actual-excess-directive/assignments/posca.md) and the general mixed procedure in [P28](../../synthesis/p28-mixed-uniform-bounds.md).

## Exact planted sign control

Take H=317·967·971·977·983·991, p=997, r=1009; all are distinct primes with the stated support. Exact multiplication gives

    H=283287037166989489
    A=29706241467103838208, B=29745138902533896345
    d=38897435430058137, F=9017571910227028169649.

The literal shift produced by this Q is C₀=104σ(Q)−105Q=20459188146039517320651615>0; (1) holds with C=C₀ and (2) has K divisible by F. This tests the sign and support on an actual product, but C₀≠157, so it is not a target witness. Replacing C₀ by 157 is not a valid equality for this control. No K factorization or unbounded search is claimed. First obligation for an actual prefix is to factor enough of its nonzero K to cover every positive divisor, then perform the exact inverse and original-equation tests.
