# A moving sixth-power cofactor with coupled congruences

Consider the exact singleton equation 13 sigma(qH²)−15qH²=7 with rough H=43²Y⁶, gcd(43,Y)=1, and no prime factor of Y congruent to 1 modulo 7. For each p^e||Y, p is neither 7 nor 1 mod 7. Since p^6=1 (mod 7), sigma(p^(12e))=1 (mod 7). Therefore sigma(H²)=sigma(43⁴)=5 and H²=1 (mod 7). The equation implies q=5 (mod 7). The exclusion of bases 1 mod 7 is essential here; their sigma factors need not equal 1 mod 7.

Also Y¹²=1 (mod 13), so H²=43⁴=9 (mod 13) and the exact equation forces q=9 (mod 13). The existing square-cofactor argument gives q=19 (mod 24). Together, these say

    q = 1699 (mod 2184).                                  (1)

The fixed 43⁴ block supplies ℓ=Φ5(43)=3500201. Since gcd(Y,43)=1, ℓ|sigma(H²); the exact equation forces ℓ coprime to qY and

    Y¹² = −7/(15q·43⁴) (mod ℓ).                          (2)

Here gcd(12,ℓ−1)=4, so the target must pass a quartic-power test. These tests apply to arbitrary Y in the specified class, with no rank or height cutoff.

Two actual prime controls satisfy (1) and the factorwise (105/r)=1 test for each odd r|q+1. For q=134923, q+1=4·89·379 and the target c=820649 passes (2)'s quartic test. For q=189523, q+1=4·47381 and c=2993181 has c^((ℓ−1)/4)=−1 (mod ℓ), so the full moving cofactor family is excluded for that q. The first is only a local passing control, not an exact candidate.

For a concrete arithmetic control take q=189523 and Y=149. Its sigma output factors are 2²·47381·3500201·120547934639675608922684101. The number has gcd(V,sigma(V))=1, sigma(V) coprime to 105, V=3 (mod 13), equality modulo 16, and all odd-output quadratic characters +1. Its exact residual 13 sigma(V)−15V−7 is −124171014921416325379835661637117627440, so it is deficient and is not a witness. Exact replay e42-sixth-moving.py uses SymPy. The result does not resolve moving q or arbitrary cofactor shapes.
