# The first twin-prime cancellation requires at least 10,710 digits

This is a bound on the **first specific exceptional branch** of the prior mixed-pair theorem, not a bound on all odd weird numbers. The branch has excess E=98, smaller singleton prime q, squared twin r=q+2, and exact inverse quotient J=0. In the prior theorem this is the first possible excess at which the stronger mixed-pair bound could fail. The exact equations are

    C=U q r²,       U=7[2(q+3)²−1],       σ(U)=14[2(q+2)²−7].

We work in the earlier height regime q≥32·98·2²=12544. Any solution of these equations in the regime has q of at least **2,142 decimal digits** and C of at least **10,710 decimal digits**, with no upper bound on any cofactor exponent or rank. No exact solution is known. [Prior reduction and exception](../hundredeightyeighth/mixed-exponent-near-pair.md)

## Exact restrictions on the two prime classes

Write P=2(q+3)²−1 and Q=2(q+2)²−7. Each prime p of P has (2/p)=+1. Also 7 has this property, so every prime of U is 1 or 7 mod 8. Since q,r are twin primes >3, r≡1 mod 3, so Q≡1 mod 3 and 3∤σ(U). The equality v₂(σ(U))=1 gives one and only one odd-exponent prime, and that prime is 1 mod 4. It is also 1 mod 3, since an odd exponent at a prime 2 mod 3 gives a 3-divisible geometric sum. Hence the unique odd-exponent prime is 1 mod 8 and 1 mod 3. In particular it is not 7. Every other prime 1 mod 3 has even exponent at least 4, because exponent 2 would make its geometric sum divisible by 3. Every prime 2 mod 3 has even exponent at least 2. This already forces v₇(U)≥4.

For the refined computation let A contain every allowable prime p whose even exponent 2 fails either of these tests:

- Some odd prime ℓ of F₂(p)=p²+p+1 has (14/ℓ)=−1.
- 49 divides F₂(p).

Let B contain the remaining allowable primes. The tests are necessary because an odd ℓ≠7 dividing σ(U) divides Q, hence (2r)²≡14 mod ℓ with nonzero right side. Also v₇(σ(U))=1, since r≠7. The first test includes all p≡1 mod3 through ℓ=3. The odd-exponent prime and 7 are distinct members of A. All other members of class A occurring in U have even exponent at least 4. Those in B have even exponent at least 2. We make no sufficiency claim for either class.

## Exact rank/height optimization

Let A_a and B_b be the products of the first a and b primes in the increasing lists, respectively. Let R_A(a), R_B(b) be the matching products of p/(p−1). If U uses a primes of class A and b of class B, then a≥2 and

    I(U)<R_A(a)R_B(b),       U≥A_a⁴ B_b²/p_a³,

where p_a is the ath prime of A. The first bound saturates each exponent and then uses the smallest possible bases. The second relaxes the position and exponent of the unique odd block: the product is minimized by giving exponent 1 to the largest prime of class A in the selected support and exponent 4 to the others, and then using the smallest a and b bases. Equivalently the class A part is monotone in the ordered selected primes after the largest has been given exponent 1. Extra prime divisors and further repetitions cannot improve this relaxed lower bound.

For q≥12544 the exact equations imply

    I(U)=2−8(q+4)/P > 1999/1000.

First use the coarser classes A={p≡1 mod3}, B={p≡2 mod3} within the allowable primes. Exact integer comparisons already give q>10^1613. Consequently I(U)>2−10^(−1612), since 8(q+4)/P<4/q. Use this stricter index threshold with the refined classes above. For each a≤480, find the least b≤480 passing the strict saturated-index test; increasing b only increases the size lower bound. A count over 480 is never silently discarded: the individual size cost at count 480 in either class already exceeds the optimal combined lower product. The same check applies to the coarse classes.

The refined computation minimizes the **relaxed** lower product at counts (302,58), last selected primes 5113 and 8831. These are not claimed to be the actual support or a lower bound on its rank. The lower size estimates have 4,285 digits for U, 2,142 digits for q, and 10,710 digits for C. Convert the integer U lower bound via U=14(q+3)²−7, using exact ceiling square roots, then multiply by q(q+2)² to bound C. In particular C≥10^10709 on this branch. The two programs agree on all three integer lower bounds by their full decimal SHA-256 digests.

The first program classifies by complete factorization of p²+p+1 with deterministic checks at this size, and optimizes integer cross-products by binary search. The independent replay classifies by explicit trial factors and quadratic reciprocity in C++, then optimizes rational products by a descending monotone cursor. Both use finite prefixes with rigorously checked cutoff, not an assumed upper prime bound. Team Nonexistence also independently reproduced and audited the coarse split.

[Python exact approach](height-E98.py) · [Output](height-E98.out) · [Independent C++ prime classes](audit-height-E98-classes.cpp) · [Exact rational cursor](audit-height-E98-cursor.py) · [Independent output](audit-height-E98-cursor.out).

## Output structure and constructive check

The exponent e=v₇(U) is 0 or 4 modulo 6, and its successor e+1 is not divisible by 7 or 11. The latter two exclusions follow from the inert primes 29|Φ₇(7) and 1123|Φ₁₁(7), respectively, and the same exact output law. Thus e=4 or e≥12. For e=4 the prime σ(7⁴)=2801 divides Q, while 7³|P. The small root checks force q into 795125, 1266407, 2610173 or 3081455 modulo 5764458, before imposing the exact valuation v₇(P)=3. These local conditions do not settle that exponent.

Before the height bound, two independent direct pilot searches had checked 7,926 twin pairs with 12544≤q≤10⁶, retaining 2,773 by the necessary 7-adic parity and finding zero exact σ equalities. That entire pilot is now superseded by the larger rigorous floor; do not simply extend it. [Direct factorization](probe-E98.py) · [Output](probe-E98.out) · [Independent polynomial factor sieve](audit-E98-polynomial-sieve.cpp) · [Independent output](audit-E98-polynomial-sieve.out).

On the general exceptional branch U=kP and σ(U)=2kQ, the same argument says every prime inert for (2/p) occurs in U at exactly its exponent in k, and at each odd prime ℓ inert for (14/ℓ) the total output valuation is exactly vℓ(k). Thus the known k provides a fixed budget for these input and output factors across all its unmarked blocks. This is a reusable arithmetic sieve, not a closure of the branch for arbitrary k or higher excess.

Credit: the director proved the refined split, exact height optimization and complementary pilot. Team Nonexistence independently checked the initial classes, computed the coarse optimum and found the successor restrictions at 7 and 11. The primary target remains open. No full solution or universal lower bound is claimed.
