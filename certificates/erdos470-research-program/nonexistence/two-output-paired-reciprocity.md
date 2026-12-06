# Corrected reciprocity for two output primes

Let p be a Mersenne prime at least 7 and let q be an odd prime. If σ(p^(2q−1)) has at most two distinct odd prime factors, put

    A=Φ_q(p)=(p^q−1)/(p−1),  B=Φ_(2q)(p)=(p^q+1)/(p+1).

Bang–Zsigmondy supplies a primitive odd prime of order q in A and one of order 2q in B. They are distinct, and A,B are odd and coprime: a common prime distinct from q would have incompatible orders, while q divides A only for p≡1 mod q and B only for p≡−1 mod q. Thus A=r^u, B=s^v with distinct odd primes r,s and positive u,v, with r≡s≡1 mod q. The p+1 factor is a power of two because p is Mersenne.

The corrected reciprocity restriction is

    (s/r)^u=1,       (r/s)^v=1.

Proof: modulo A, B(p+1)≡2. Since p+1 is a power of two and p≥7, A≡1 mod8 (p≡−1 mod8 and q is odd), so (2/A)=1. Hence (B/A)=1. Quadratic reciprocity gives (A/B)=1 as well, since A≡1 mod4; B≡q mod4. Expressing A and B as prime powers gives the displayed relations. The earlier assertion A≡q mod4 and the resulting directed negative sign were wrong.

When q≡3 mod4, B≡3 mod4, so s≡3 mod4 and v is odd; therefore (r/s)=+1. Also A≡1 mod8: if u is odd then r≡1 mod8 and (s/r)=+1; if u is even this last conclusion need not follow from the displayed relation. Since s has primitive order 2q, s≡1 mod2q; combining s≡3 mod4 with q≡3 mod4 yields s≡2q+1 mod4q. No corresponding residue for r is claimed if u is even.

The special q=3 case is impossible for p≥7: p=2^k−1 with k odd, hence p≡1 mod3 and 3|Φ3(p), while the primitive order-3 output is a distinct prime and Φ6(p) supplies a third output.

The p=3 exception must be retained: for q=3, σ(3^5)=364=4·7·13, with Φ3(3)=13 and Φ6(3)=7; its reciprocity signs differ because p is not −1 mod8. This example is deficient and is not an abundant or weird witness. These restrictions hold for one input block in any rank and do not by themselves exclude all two-output integers.
