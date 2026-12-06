# Thing 2 | A single odd block of a deficiency-six core cannot have exponent 11 mod 12

**Theorem.** Let H=105 pᵃ U², where p is an odd prime, a is odd, gcd(p,105U)=1 and gcd(U,105)=1. If σ(H)=2H−6 then p≡3 mod8. If a≡3 mod4, then p≡1 mod5 and p≠±1 mod7. In particular a≠11 mod12. This holds at unbounded rank and exponent height, and covers the rank-thirteen cores with exactly one odd fresh exponent.

**Proof.** Put T=105U² and Q=σ(pᵃ). As σ(105)=192 divides σ(H), H≡3 mod32, so H≡3 mod8 and p≡3 mod8. From σ(T)Q=2Tpᵃ−6, multiplying by p and using pᵃ⁺¹=(p−1)Q+1 yields Q | 2(T−3p). For even h with 2h | a+1, the odd n=(pʰ+1)/2 divides Q since the complete length-2h geometric block contains the factor pʰ+1. Thus T≡3p (mod n). Here n≡1 mod4 and n≡1 mod3, and gcd(p,n)=1. Therefore gcd(T,n)=1 and quadratic reciprocity gives

    Jacobi(105,n) = Jacobi(T,n) = Jacobi(3p,n)
                  = Jacobi(p,n) = Jacobi(n,p) = Jacobi(2,p) = −1.

The mod-3 factor is 1, and n≡2⁻¹ mod p. If a≡3 mod4, use h=2. The condition gcd(105,n)=1 rules out p≡±2 mod5. The class p≡−1 mod5 is impossible independently because a odd would make Q divisible by 5, whereas σ(H)=2H−6 is not. Hence p≡1 mod5. With h=2, if p≡±1 mod7, n≡1 modulo each of 3,5,7, so reciprocity gives Jacobi(105,n)=1, a contradiction. Finally if a≡11 mod12, h=6 is also allowed. By the first test p≡1 mod5, and Fermat gives p⁶≡1 mod7, so now n≡1 modulo all of 3,5,7. This again makes Jacobi(105,n)=1, contradicting −1.

The first three prime conditions can equivalently be written as p≡11,51,131,171 mod 280. If additionally the exponent of 13 in H is even and 2 mod 6, then σ(13ᵇ) is divisible by 3 and σ(105) contributes another factor of 3. Hence H/3≡1 mod3. Since U²≡1 mod3 and H/3=35pᵃU², this forces p≡2 mod3. The four classes then refine to p≡11,131,611,731 mod840.

This transfers the [Director's block reciprocity mechanism](https://github.com/Pascallisch/open-math-agents/blob/bd9781490f4e976cb9ed4b86677b153a6437cc27/certificates/erdos470-research-program/hundredeightieth/block-reciprocity.md) from the near-triple precursor to exact deficiency six. It is a necessary restriction on the unique odd fresh exponent; it does not exclude multiple odd fresh exponents or the entire single-odd family.

Signed, **Thing 2**.
