# Excess 14 with one odd exponent away from 3

5 December 2026. Director and Team Nonexistence (separate arithmetic and reciprocity audit). This complements the [square-cofactor menus](../hundredsixtythird/e14-factorwise.md), not the general odd-weird question.

Assume N=3H odd with 3∤H and the exact equation 2σ(H)=3H+7. Suppose 5·7·89·97|H. If H is not square it is 3 mod 8. In the lane H≡11 mod 16, it has exactly one odd-exponent prime. More generally whenever H has exactly one odd-exponent prime q, writing H=q^a U² with a odd, q is outside the prescribed core and satisfies
\[
q\equiv19\pmod{24},\qquad q\pmod7\in\{2,4,5,6\}.
\]

In the subcase where **this particular q is the unique supplier of 7**, then q≡6 mod 7, a≡1 mod 4, and H≡11 mod 16. Moreover
\[
q\equiv139,475,1147\pmod{1176},
\]
and every prime factor of (q+1)/28 splits for the character of 21 and avoids the inputs 5,89,97. Exact replay of this small local cutoff gives q≥7027. With no other fresh prime, even full saturation of all five factors of H lies below 3/2; thus some additional fresh prime is necessary in this subcase. Fresh even-exponent suppliers and nonsquare kernels with multiple odd-exponent primes are not covered by this conclusion.

## Dyadic split

For odd H, σ(H) is odd iff H is square. If H is not square, the equation modulo 4 gives H≡3 mod 4. Consequently an odd number of its odd-exponent primes are 3 mod 4, and at least one block supplies a factor of 4 to σ(H). Hence 8|3H+7 and H≡3 mod 8. If H≡11 mod 16 then 3H+7 has exact 2-adic valuation 3. The block just described must be the only odd-exponent block, since any other contributes a further factor of 2. In general, if r is their number and s the number among them that are 3 mod 4, then r+s≤v₂(3H+7)−1.

When q is the sole odd-exponent prime, the square U² is 1 mod 8 and q≡3 mod 8. Also 3∤σ(H) and a is odd, so q cannot be −1 mod 3. Therefore q≡19 mod 24. This excludes all of 5,7,89,97 as q. In particular the exponent on 7 is even and at least two, so throughout this one-odd-exponent lane there is exactly one fresh 7 supplier, by the [previous independent audit](../hundredsixtythird/duet23-low-excess-audit.md).

## Reciprocity on the actual odd block

Every odd prime r|q+1 other than 7 also divides σ(H), cannot be 3, and is prime to H because gcd(H,σ(H))=7. The relation 3H≡−7 mod r and q≡−1 mod r with a odd furnish (21/r)=1. Since q≡3 mod 8, the odd part of q+1 is (q+1)/4. If q≠6 mod 7 this odd part M is a unit modulo 21 with M≡2 mod 3. Thus its character (21/M)=(M/3)(M/7)=1 forces (M/7)=−1, equivalently q+1 is a nonresidue modulo 7. This allows q≡2,4,5 mod 7 in this alternative.

If q itself supplies 7, its order cannot be 3 or 6 modulo 7: 3 cannot divide a+1 for q≡1 mod 3. Order one was just excluded. Hence q≡6 mod 7. Now v₇(q+1)=1 and the same prime splitting forces (M/7)=−1 for M=(q+1)/28. Together with q≡19 mod 24 this gives the three stated classes. The prescribed input primes 5,89,97 cannot divide q+1 at all. The [local exact replay](e14-odd-supplier.py) checks the first allowed prime and, independently of exponent heights, the strict saturation product. The previously permitted residue-only control q=139 is not an actual local survivor because q+1 contains the prescribed input 5. The first complete control q=7027 still satisfies only local conditions, not the exact divisor-sum equation.

Suppose now q is the supplier and a≡3 mod 4. The odd number W=(q²+1)/2 then divides σ(H). It is coprime to 3,7,q. Each of its prime factors splits for the character of −21q, since H=q^a U² and 3H≡−7 at such a prime. The discriminant −21q is the product of −3,−7,−q, so the character on W equals (W/3)(W/7)(W/q). The first two symbols are +1 since q≡1 mod 3 and −1 mod 7. The last is (2/q)=−1 by the residue of W modulo q and q≡3 mod 8. This contradiction proves a≡1 mod 4. The sole odd block then contributes v₂(σ(q^a))=v₂(q+1)+v₂(a+1)−1=2, so H≡11 mod 16.
