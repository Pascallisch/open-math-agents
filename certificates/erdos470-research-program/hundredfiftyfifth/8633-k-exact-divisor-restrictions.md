# Exact square-part restrictions for the auxiliary k

In the unique-odd-base lane, write V=r^a Z² with a odd and gcd(r,Z)=1, A=8633, B=8064, and use the exact auxiliary identities of 8633-k6-audit.md:

    AZ²=r+kR_a,      Bσ(Z²)=r−1+k r^a,
    1+kR_{a−1}=AZ²−Bσ(Z²),       R_j=1+r+⋯+r^j.

Here k>0, k≡16 mod24, gcd(k,Ar)=1, and r≡17 mod24. Because Z² is a square, σ(Z²) is odd. Thus

    ν₂(r−1+k r^a)=7.                                          (1)

Set u=ν₂(k) and v=ν₂(r−1); u,v≥3. If u<7, (1) forces v=u and

    ν₂((r−1)/2^u + (k/2^u)r^a)=7−u.

If u=7 it forces v>7, while if u>7 it forces v=7. In particular, if the conditional m=6 lower-bound candidate k=14632 were attained, u=3 and r≡9 mod16; combined with r≡17 mod24 this gives r≡41 mod48. This is not a claim that the candidate is attainable.

The same exact identity gives gcd(k,Bσ(Z²))=gcd(k,r−1). In particular, with g=gcd(k,r−1), the integer g/gcd(g,B) divides σ(Z²). For any odd prime ℓ|g, the first identity gives AZ²≡r≡1 mod ℓ; hence (A/ℓ)=1. Such forced output factors can be used with the structure of σ(Z²), but the divisibility does not by itself bound the number of prime factors of Z.

Finally Z>1: if Z=1, reduction of the precursor equation modulo r forces r|B+1=8065=5·1613, neither prime compatible with r≡17 mod24 (and 5 is in the excluded seed). The distinct divisors 1,Z,Z² give σ(Z²)≥Z²+Z+1. Consequently

    569Z² ≥ kR_{a−1}+8064Z+8065.                             (2)

The right side is strictly larger than 8064Z+8065. For positive Z≤15 this is incompatible with (2), so the odd coprime square root satisfies Z≥17. The inequality and 2-adic cases use the exact divisor sum rather than a finite residue search; they are necessary conditions, not an unrestricted nonexistence proof.
