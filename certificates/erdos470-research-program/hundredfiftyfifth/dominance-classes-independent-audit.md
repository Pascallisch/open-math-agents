# Independent audit of twelve dominance classes

For the unique odd-exponent block in the exact 8633/8064 precursor, the previously derived identity AU=r+kR_a with k>0 shows that r^a≥U forces k<A=8633. Independently replaying the mandatory cyclotomic output signs, exact geometric sums modulo A and 16128, and unit-square compatibility modulo 16128 and 5, gives no 0<k<A for the following base exponents:

    5, 11, 23, 29, 35, 55, 65, 69, 71, 79, 87, 89.

The independent checker `check-dominance-classes-independent.py` reuses the earlier `allowed(m0)` cyclotomic screen, rather than the director's new integer-polynomial division, then implements the CRT and square filters separately. Every listed a0 has m0=a0+1 dividing T=7657816320. For a≡a0 mod T, all factors Φ_w with w|m0 remain mandatory, and the geometric sums and powers used in these filters agree modulo 256,9,7,5,89,97. Indeed each p^e(p−1) is a period for powers and geometric sums of p-adic units: if r≢1 mod p, the denominator r−1 is a unit and Euler's theorem applies; if r≡1 mod an odd p, LTE gives the required divisibility of the sum; for p=2 and r odd, the 2-adic LTE formula gives it. All relevant r are units by coprimality with the seed. Thus the twelve base exclusions transfer to these entire exponent classes modulo T.

For transparency, prior to the mod5 square check, the surviving k<A are [2464,6064,8584] for a0=5, [2464] for each of 29,65,89, and [328,8488] for 69; the other seven listed a0 have none. The unit-square mod5 test eliminates these remaining values. The result is conditional on the exact precursor equation and unique odd-exponent base; it excludes r^a≥U, not the square-dominant lane or the precursor equation itself.
