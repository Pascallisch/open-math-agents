# Power neighbors at fixed excess

Let n=xʲ−1 with x even, j≥2, and E=σ(n)−2n>0. Pick ε=−1, or ε=1 with j even, and suppose x+ε=Aqᵉ with q odd prime and q∤A. For fixed A, j, ε and E one can effectively enumerate every such prime power, except for the e=1 polynomial identity described below. No bound on the number of other primes dividing n is assumed.

Since n≡3 mod4, a prime 3 mod4 occurs in n to an odd exponent, and its geometric sum is divisible by 4. Therefore E≡2 mod4. Put s=v_q(j). By lifting the exponent at x−1 or x+1, the exact q exponent in n is e+s. For F=S_{e+s}(q), where S_k(T)=1+T+⋯+Tᵏ, we have F|σ(n), and q^(s+1)x≡A−εq^(s+1) mod F. Hence

    F divides 2(A−εq^(s+1))ʲ+(E−2)q^(j(s+1)).

The right side is nonzero modulo q as 2Aʲ is a unit. When q|j these finitely many known primes can be checked by increasing e until the geometric sum exceeds the absolute value of the right side. For q∤j and e>j the same bound gives q^(e−j)<2(A/3+1)ʲ+E−2. This bounds both q and e effectively.

For q∤j and 1≤e≤j divide H(T)=(A−εT)ʲ+(E/2−1)Tʲ by S_e(T) in the integer polynomial ring. Because F divides 2H(q), it divides twice the value of the remainder polynomial. If the remainder is nonzero, its degree is below e. For q>2 times the sum of the absolute coefficients, twice its absolute value is smaller than F. Only its integer roots can then remain, and these also admit an explicit coefficient bound by the usual integer root bound.

For even e≥2 the remainder cannot vanish identically. Modulo 2, H(T)=(1+T)ʲ and S_e(1)=1, so the nonconstant monic S_e cannot divide H. For odd e≥3 both −1 and a nonreal (e+1)-th root of unity ζ are roots of S_e. If S_e divided H, the values of |Aζ⁻¹−ε| and |−A−ε| would agree, forcing Re(ζ)=−1 because A>0. This is impossible for a nonreal root of unity. Finally e=1 gives a zero remainder exactly at E=2−2(−1)ʲ(A+ε)ʲ. For even j positive excess leaves only ε=−1, A=1, E=2. For odd j the allowed side is ε=−1, and the exceptional excess is 2+2(A−1)ʲ. A zero remainder leaves an open divisor-sum equation; it supplies no solution on its own.

Team Nonexistence extended the director’s square-neighbor argument to general j and supplied the parity and unit-root proofs. The director independently audited the lifting step, the two growth bounds and both exceptional signs. The separate square-neighbor computation covers j=2 with its stated cofactor and excess restrictions. Dot's external review is pending.
