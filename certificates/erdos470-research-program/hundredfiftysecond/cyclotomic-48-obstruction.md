# A cyclotomic obstruction at successor 48

Suppose V is odd, coprime to 906465, and 8633V−8064σ(V)=1. If exactly one prime r occurs to an odd exponent a in V, then

    48 ∤ (a+1).

The exponent and the number of all other prime factors are unrestricted. This is a necessary condition on this exact precursor equation; it is not a claim that the equation has a solution or that every precursor has only one odd-exponent base.

Proof. The earlier kernel audit gives r≡1 mod8 and gcd(σ(V),89·97)=1. For any w>1 dividing a+1, Φ_w(r)|σ(r^a)|σ(V). Let W be its odd part. The exact equation makes 8633r a quadratic residue at every prime divisor of W, so (8633r/W)=1. Since Φ_w(r)≡1 mod r and (2/r)=1, reciprocity gives (r/W)=1 and therefore (8633/W)=1. As both 89 and 97 are 1 mod8, this is equivalent to equality of the two nonzero Legendre signs

    (Φ_w(r)/89)=(Φ_w(r)/97).                                (1)

If 48|(a+1), apply (1) to w=3,6,12,16,24,48. Their polynomials are respectively

    x²+x+1, x²−x+1, x⁴−x²+1,
    x⁸+1, x⁸−x⁴+1, x¹⁶−x⁸+1.

The independent integer-only checker `check-48-successor.py` exhausts all 88·96 nonzero residue pairs of r modulo 89 and 97, excludes a zero cyclotomic value, and compares signs. After the six tests, the exact survivor counts are 4138,2024,896,256,128,0. Therefore no residue pair is possible. This is a finite residue certificate for an infinite family of successor exponents; it is not a bounded-rank computation.

Control and scope: the first five displayed tests still have 128 residue pairs, so the Φ48 test does real work in this certificate. The complete set of cyclotomic tests for successor 24 has 48 pairs, including (r mod89,r mod97)=(2,28); these are residue controls, not exact precursors. Other observed empty signatures at successor divisors 60,84,132,140 require separate retained certificates before being used as claims.
