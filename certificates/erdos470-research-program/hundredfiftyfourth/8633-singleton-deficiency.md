# Singleton exceptional block in the 8633 precursor equation

Let V=rZ² with r prime, gcd(r,Z)=1, gcd(V,906465)=1, and 8633V−8064σ(V)=1. Write A=8633, B=8064 and

    D=A Z²−B σ(Z²).

Multiplicativity gives (r+1)D=AZ²+1; D is positive and odd. The identity gives gcd(D,A)=1. It also gives (r+1)(D−1)≡−r mod A, so gcd(D−1,A)=1 because gcd(r,A)=1. Every prime ℓ|D is coprime to AZ and satisfies AZ²≡−1 mod ℓ; hence (−A/ℓ)=1. More precisely −A is a square modulo every prime power dividing D. Finally D≡AZ² mod8064, with Z coprime to 8064.

An exact enumeration of unit squares mod8064 leaves only D=65,113 below 137. The prime 5|65 and the prime 113 are both inert for −A, so D≥137. Thus

    r ≤ (A Z²+1)/137 − 1.

This lower bound is sharp for the displayed *local necessary filters*: Z≡73 mod8064 and Z≡43 mod137 satisfy D≡AZ² mod8064 at D=137 and AZ²≡−1 mod137. CRT permits avoiding 5,89,97 as well. It does not follow that any such Z satisfies the defining divisor-sum equality.

If r>Z², then (r+1)D=AZ²+1 forces D<A. The congruence, gcd(D(D−1),A)=1 and split-prime filters leave exactly 46 possibilities:

137, 281, 449, 569, 809, 953, 1073, 1289, 1409, 1913, 1961, 2081, 2129, 2297, 2633, 2657, 2753, 2801, 2993, 3089, 3137, 3161, 3329, 3497, 4001, 4337, 4481, 4601, 4817, 5009, 5153, 5273, 5513, 5657, 5777, 5993, 6329, 6353, 6617, 6833, 7001, 7169, 7673, 7697, 7793, 7841.

The integer-only replay `check-8633-singleton-deficiency.py` verifies the list and the 137 local control. Each listed D remains only a necessary option: its defining equation D=AZ²−Bσ(Z²), the primality/freshness of r and all other conditions remain. Finiteness of the D list does not by itself prove finiteness in Z or exclude arbitrary square-part rank.
