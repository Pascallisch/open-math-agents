# CORRECTED: moving-prefix square followed by a singleton

Internal mathematical reduction, 2026-12-07. The initial version of this note had the wrong sign for 157 and incorrectly proposed k=11. The director identified the error. The initial k=11 claim and all its derived congruences are withdrawn. No existence, primality, independent replay, or Dot approval is claimed.

Let H be an admissible E942 prefix, r>942 a fresh prime, A=104 sigma(H), B=105H, and put k=B r²−A(r²+r+1). The full actual divisor sum of H r² is used. If k>0, an additional singleton s satisfies 104 sigma(H r² s)=105 H r² s+157 exactly if and only if k divides B r²−157 and s=(B r²−157)/k−1 is a fresh prime. Indeed, with A(r²+r+1)=B r²−k, the original residual is (B r²−k)(s+1)−B r² s−157=B r²−157−k(s+1). The sign k>0 is the deficient-prefix sign.

Since A is even and B,r are odd, k is odd. Since k(s+1)=B r²−157 and gcd(157,105)=1, gcd(k,105)=1. For each prime ell in {3,5,7}, if k=−157 mod ell then k s=0 mod ell, forcing s=ell, inadmissible. Direct enumeration of positive odd k under these necessary conditions starts 1, 19, 31, 37, 61, 79. In particular k=11 is impossible modulo 3. The k=1 case gives the already recognized s=105 H r²−158 and is not ruled out by these congruences.

For k=19 the complete exact invitation is to find admissible H and fresh prime r such that

    105H r²−104 sigma(H)(r²+r+1)=19,
    H r² = 10 (mod 19),
    s=(105H r²−176)/19 is prime.

Then s>H and s>r, so s is automatically fresh and largest; Q=H r² s is an exact solution. The congruence is equivalent to integrality of s because 105=10 and 157=5 modulo 19. Necessarily 19 does not divide Hr and (H/19)=−1 because (10/19)=−1. Reducing the defect equation modulo 8 gives H=3 mod 8, and modulo 3 gives r=2 mod 3 and sigma(H)=1 mod 3. These are necessary, not sufficient. Existing no-go results for prescribed support shapes remain applicable.
