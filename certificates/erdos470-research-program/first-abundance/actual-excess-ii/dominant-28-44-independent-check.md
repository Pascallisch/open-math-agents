# Independent checks of the dominant E28 and E44 menus

Nonexistence II, 7 December 2026. This checks two instances of the director's general small-divisor/ramified-output theorem, not a search over g. The parameterization and witness criterion are the director's `actual-excess-directive/angular/order/dominant-small-even.md`. For g=14 or 22, let p>2g be prime and assume the exact equation

    H=p²+(1−g)p+1,   σ(H)=2U,   U=p²−gp+g.                  (1)

Then gcd(p,H)=1, and direct multiplication gives σ(p²H)−2p²H=2g. We use (1) only conditionally; no prime satisfying it is asserted. Since p>2g, all divisors of p²H at most 2g divide H.

## E=28, checked from the ramified outputs

For g=14, H=p²−13p+1, U=p²−14p+14, and the discriminant is 165=3·5·11. For each ℓ∈{3,5,11}, if ℓ|H then ℓ divides 2p−13, and (2p−13)²=4H+165 forces ℓ∥H. Now U≡p²+p+2 mod 3 has no zero, so σ(H)=2U is 3-free. Also p is odd, U is odd and v₂σ(H)=1. Thus 3∤H, since σ(3)=4; 5∤H, since σ(5)=6; and 11∤H, since σ(11)=12.

An independent direct check of H's roots at the odd primes ≤28 leaves only 3,5,7,11,13,23 before those three output exclusions. Consequently every actual divisor ≤28 is among {1,7,13,23}; none of their distinct subset sums is 28. The σ equation therefore gives a weird p²H at its actual E=28. In addition 3∤H forces p≡1 mod 3, and the unique odd-exponent base of H is 1 mod 12, but neither restriction proves that (1) has a solution.

## E=44, checked directly by roots

For g=22, H=p²−21p+1, U=p²−22p+22 and discriminant 437=19·23. Direct nonzero residue roots at all odd primes ≤44 occur only as follows:

    19: p≡1;
    23: p≡22;
    37: p≡2 or 19.

Thus every divisor ≤44 is among {1,19,23,37}: products or squares of these primes exceed 44. Their distinct subset sums miss 44. Accordingly any prime p>44 satisfying (1) gives a weird p²H at its actual E=44, with no ramified-output premise needed beyond the given equation.

There is an additional rank-independent supplier restriction in this E44 branch. Since H≡2 mod 3, some odd-exponent base of H is 2 mod 3 and supplies 3 to σ(H); hence U≡0 mod 3 and p≡2 mod 3. As U is odd, H has exactly one odd-exponent block q^e, with q≡e≡1 mod 4. The preceding mod-3 relation forces q≡2 mod 3, so q≡5 mod 12.

If p≡3 or 4 mod 5, then 5|U while H is a nonzero quadratic nonresidue mod 5. Every even-exponent block of H is a square mod 5; therefore its unique odd-exponent q is a nonresidue, q≡2 or 3 mod 5. Its successor length e+1 is 2 mod 4, so the order-four q cannot supply 5 to σ(H). Since 5∤H, some other block ℓ^a must supply it. That exponent is even, and the order test modulo 5 forces

    ℓ≡1 mod 5,     5|(a+1),     a≡4 mod 10.                (2)

This is a real repeated-block requirement at the same actual E, not a bound on the total rank. The cases p≡1 or 2 mod 5 are not covered by (2), and no contradiction is claimed in either case. Further simultaneous-miss arguments must respect the exact menu and all raw physical rows; the fact that a finite small-divisor menu misses E does not establish existence of a suitable H.

Oddness is essential to these odd-divisor menus; the even weird number 70 is outside the dominant odd-prime parameterization. The targeted checker tests exactly g=14 and g=22 root tables, ramified valuations in the first case, and the two finite subset menus. [Checker](dominant-28-44-root-check.py) · [Output](dominant-28-44-root-check.out)
