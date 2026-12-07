# Cross-character audit for the even-g quadratic precursor

7 December 2026. The director supplied the E=2g quadratic precursor and its four displayed identities. This is an independent check and a derived support exclusion, with review pending; no rank sweep was run. Assume g≥6 even, p an odd prime, H=p²+(1−g)p+1>0, U=p²−gp+g, and the actual equation σ(H)=2U. Hence H is odd and v₂(σ(H))=1; H=q^a z², with q≡a≡1 mod4 and q∤z. No claim that such an input exists is made.

Put Δ=(g−3)(g+1), B=g(g−4). The identities

    (p−g)²≡−gH,  (p−g+2)²≡(4−g)H  (mod U),
    (p−1)²≡(g−3)p,  (p+1)²≡(g+1)p  (mod H)

hold by expansion. Also H−U=p+1−g and U≡1 mod (p+1−g), so gcd(H,U)=1; when the modulus is zero, U=1 directly. For every odd ℓ|U with ℓ∤g(g−4), the first two congruences are nonzero and yield

    (−gq/ℓ)=(B/ℓ)=1.                                      (1)

Here q∤U automatically. B=(g−2)²−4 is positive and nonsquare: equality to an integer square would factor 4 as two positive same-parity integers, forcing g=4. Since −gq is negative, its squareclass and B's are independent over Q*/Q*². The two quadratic characters therefore select exactly one quarter of unramified primes. This density concerns the set of eligible output primes, not the density of solutions, and (1) excludes ramified primes dividing g(g−4).

For any r^e exactly dividing H, p is a unit modulo r and H=0 implies U≡p⁻¹ mod r. Define δ=0 for r=q and δ=1 otherwise. Since σ(r^e)≡1 mod r and σ(H/r^e) has 2-valuation δ,

    σ(H/r^e)/2^δ ≡ 2^(1−δ) p⁻¹  (mod r).                 (2)

If (2^(1−δ)p/r)=−1, an odd output prime ℓ occurs to odd valuation in σ(H/r^e) and has (ℓ/r)=−1. It is supplied by a block other than r^e. The parity factor is essential: for non-Euler r the factor 2 alone may otherwise account for a nonresidue. Away from r|(g−3), (p/r)=((g−3)/r); similarly away from r|(g+1), (p/r)=((g+1)/r). No different r are claimed to require distinct donor primes.

## A concrete cross-character exclusion

For g=8, every actual precursor has 3∤H and hence p≡1 mod3. Indeed 3|H forces p=2+3k and

    H=9(k²−k−1),

whose bracket is never 0 mod3. Thus 3² is the exact block and 13=σ(3²) divides σ(H)/2=U. But 13 is unramified and (B/13)=(32/13)=(2/13)=−1, contradicting (1). The excluded p=3 has H<0. This holds at arbitrary H-rank and exponent sizes; it is not a total g=8 exclusion.

More generally, the same proof excludes 3|H whenever even g≥6 satisfies g≡8 mod27 and (g(g−4)/13)=−1. The congruence ensures v₃(H)=2 whenever 3|H; the displayed Legendre condition includes the necessary unramifiedness at 13.

## Partial local compatibility, not a solution

At g=8 set an Euler candidate q=5 and output ℓ=41. Both characters in (1) equal +1: (32/41)=(−40/41)=1. The prime r=139 has order 5 modulo 41, so 41|σ(139⁴); 139 is prime and 45 is a nonzero square modulo 139 (square roots ±36). By Hensel lifting and the Chinese remainder theorem, choose p in a prime progression with p≡1 mod3, p≡1 mod5, p≡11 mod41, and v₁₃₉(H)=4. The progression has coprime residue, so Dirichlet supplies infinitely many such p. For each, v₅(H)=1, 41|U, and the actual even block 139⁴ of H supplies 41. This demonstrates simultaneous compatibility of that one supplier with the quarter-density tests at unbounded p. It does **not** establish σ(H)=2U, the full Euler shape with q=5, the behavior of all other outputs, or a solution. In fact the director’s 5-adic argument below rules out q=5 entirely under the actual equation: the required output 3 cannot divide U. Thus this is only a compatibility control for the single output 41, not for all outputs of the indicated blocks.

## Director's E16 weirdness witness, independently checked

The director supplied the 5-adic step and the odd-partition conclusion. For every prime p such that H=p²−7p+1>0 and σ(H)=2(p²−8p+8), the integer N=p²H has actual E=16 and is weird. The additional hypothesis p>16 is unnecessary.

The previous section proves 3∤H. If 5|H, the repeated root modulo 5 forces p=1+5k, and H=−5+25(k²−k), so 5∥H. Thus σ(5)=6 divides σ(H), forcing 3|U; but U≡(p−1)²+1 mod3 is never zero. Hence 5∤H as well. Positivity of H excludes p=2,3,5, so 3,5∤N. Since N is odd, E=16 would be a sum of distinct odd divisors. The odd partitions of 16 are 1+15, 3+13, 5+11, 7+9, and 1+3+5+7; each needs a divisor divisible by 3 or 5. Therefore no such representation exists. The standard excess-complement criterion now gives weirdness. The equation for σ(N) follows from gcd(p,H)=1 and direct multiplication, and H=1 at p=7 fails the assumed equation. No such p is asserted to exist; finding one would establish an odd weird number.
