# Conditional Euler-output filters for the E8 precursor

Internal existence-lead deduction, 7 December 2026. It uses the director's exact-character and Euler-height theorem in `terra-e8-euler-character.md`, and the director/nonexistence-lead restrictions p=23 or 47 mod60 and splitting of every prime divisor of M modulo 5. Independent review and Dot approval remain outstanding. These are necessary conditions, not a witness or a search.

Assume p>7 prime, t=p-2, M=t²+t-1, sigma(M)=2t², and write the unique odd-exponent block of M as q^b, with q=b=1 mod4. The earlier conditions give q=2 mod3, 3|t and 3 not dividing b+1.

If p=23 mod60, then M=1 mod5, so q=1 mod5; hence q=41 mod60. If p=47 mod60, then M=-1 mod5, so q=-1 mod5 and q=29 mod60. These follow because the remaining part of M is a square, and b is odd. In the first case 5 does not divide t and no output can contain 5. Even blocks at bases r=-1 mod5 have geometric output 1 mod5, so

    product over r|M, r=1 mod5 of (a_r+1) = 2 mod5.

If v3(q+1) is odd, an even-exponent block contributes a positive odd amount to the remaining 3-adic output: v3 sigma(q^b)=v3(q+1), while v3 sigma(M)=2v3(t). Such a block has base r=1 mod3 and 3|(a_r+1). Its Phi_3(r)=r²+r+1 has a prime output ell!=3 of exact order 3, so ell=1 mod3 and ell|t. Thus odd v3(q+1) forces a non-3 prime factor of t that is 1 mod3.

If p=7 mod8, then M=5 mod8, and since b is odd and the remaining part of M is an odd square, q=5 mod8. Consequently (q+1)/2=3 mod4 and it divides t². If v3(q+1) is even, the contribution of the prime 3 to (q+1)/2 has even parity, so some prime ell!=3 with ell=3 mod4 divides (q+1)/2 and hence t. Combining the two cases, p=7 mod8 forces either a non-3 prime factor of t that is 1 mod3, or one that is 3 mod4, according to the parity of v3(q+1).
