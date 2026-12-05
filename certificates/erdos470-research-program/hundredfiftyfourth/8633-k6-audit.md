# Auxiliary k and the m=6 residue bound

Assume 8633V−8064σ(V)=1, gcd(V,906465)=1, and V=r^a Z² where r is the unique odd-exponent prime, a odd and gcd(r,Z)=1. Put A=8633, B=8064, U=Z², R_j=1+r+⋯+r^j and D=AU−Bσ(U). Since I(U)<I(V)<A/B, D>0. The exact equation rearranges to

    D R_a − A U R_{a−1} = 1.

As R_a≡1 mod R_{a−1}, the integer k=(D−1)/R_{a−1} is nonnegative, with k=0 forcing AU=r, impossible because A=89·97 and r is prime. Therefore k>0 and direct substitution gives

    AU = r+kR_a,
    Bσ(U) = r−1+k r^a,
    D = 1+kR_{a−1}.

The known kernel congruence is r≡17 mod24. Since U is a square coprime to 6, D≡1 mod8 and D≡2 mod3. Also R_{a−1} is odd and congruent to 1 mod3, so k≡0 mod8 and k≡1 mod3, i.e. k≡16 mod24. The first identity gives gcd(k,Ar)=1 using gcd(r,AU)=1. For every odd prime power ℓ^t|k, it gives AU≡r mod ℓ^t; hence Ar is a unit square modulo ℓ^t.

At m=a+1=6, R_a=R5=Φ2(r)Φ3(r)Φ6(r). The earlier output-sign test leaves exactly 990 pairs (r mod89,r mod97), and R5 is invertible modulo A. The identities give

    k ≡ −r/R5 (mod A),
    k ≡ (B+1−r)r^(−5) (mod 2B),

where the second uses σ(U) odd. Moreover (r+kR5)/A must be a unit square modulo 2B. The independent integer-only checker `check-8633-k6-independent.py` enumerates those 990 numerator pairs and all unit r≡17 mod24 modulo 2B. Its 2B square test has 288 admissible (k mod2B,r mod2B) rows, with 96 distinct k residues. Combining the mod-A and mod-2B congruences, the only positive k<A are

    2464, 6064, 8584.

These are locally compatible residues, not solutions of the exact divisor-sum equation. In particular the scan shows k≥2464 at arbitrary rank. Since AU=r+kR5>k r^5, it follows that

    Z² > 2464 r^5/8633.

The bound is conditional on m=6 and a unique odd-exponent base. No claim of actual precursor existence or finiteness of Z follows.

## Modulo 5 and a periodic transfer

Because Z is coprime to 5, AZ² mod5 is 2 or 3. For k≡4 mod5, r=1,2,3,4 mod5 gives R5=1,3,4,0 and r+kR5=0,4,4,4, so such k is impossible. All three locally surviving k<A above are 4 mod5. Independently adding the four r mod5 classes to the previous tables gives the first surviving positive k as 14632; this is still a necessary-residue bound, not a solution.

Let T=lcm_{p^e∈{256,9,7,5,89,97}} p^eφ(p^e)=2940601466880. For any r coprime to these moduli, adding T to a preserves r^a and R_a modulo each modulus: φ(p^e) repeats each power and p^e copies of the period have total 0 modulo p^e. Consequently every exponent a≡5 mod T obeys the same six-index signature, CRT and mod5 necessary restrictions, and k≥14632. In the exact lane all relevant r are units because V is coprime to the 906465 seed. This periodic conclusion is conditional on the unique odd kernel and the fixed exponent progression.
