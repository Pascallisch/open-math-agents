# A fixed-integer square–singleton reduction for the trap prefix

Internal existence-lead derivation, 2026-12-07; not an E942 witness, a completed factorization, an all-rank obstruction, or Dot approval. This targets exact *positive prefix defect* 1 or 19 by an actual square plus a singleton; it is a finite factor-divisor invitation, not another terminal prime sweep.

For the certified trap prefix H and its actual sigma(H), write

    A=104 sigma(H),  d=105H−A>0,  C=A(A+d).

We have gcd(A,d)=gcd(d,A+1)=gcd(d,A+19)=1. Seek distinct fresh primes r,s and a target κ in {1,19} satisfying

    105H r²s−104 sigma(H)(r²+r+1)(s+1)=κ.

The true square-block defect x and the exact singleton identity are

    x=d r²−A(r+1)>0,
    x s=A(r²+r+1)+κ.

The prior trap theorem implies x>d for every positive square-block defect, so a candidate x must be a large divisor. If a prime ell divides gcd(x,d), then ell divides r+1 (since gcd(A,d)=1). The actual terminal equation modulo ell would then imply ell|(A+κ), contradicting gcd(d,A+κ)=1. Hence gcd(x,d)=1 for every actual solution in either target.

Reduce d times the exact terminal numerator modulo x. This yields

    x | C(r+1)+dκ.

Multiplying x=d r²−A(r+1) by C² and substituting C r=−C−dκ modulo x gives

    x | d[(C+dκ)²+A C κ].

Coprimality with d therefore forces

    x | L_κ := (C+dκ)²+A C κ.

Conversely, a divisor x alone is not sufficient. Recover a positive integer r from x=d r²−A(r+1), check that r and s=[A(r²+r+1)+κ]/x are distinct fresh primes, recompute their complete actual divisor sums, and verify both project gcd filters. The polynomial discriminant A²+4d(A+x) must be a square and (A+sqrt)/2d integral. This is a bounded divisor problem for a fixed explicit integer, with no exponent or first-prime scan.

The replay computes both 211-digit L_κ. Their only prime divisors at most 100000 are respectively 107 for κ=1 and 2143 for κ=19; since x>d, neither small factor alone can be x. No complete factorization is claimed. The physically certified adjacent prime r=345874484812139 from the earlier square seed gives x=2000514303876774331905464252979498935930049769777841, but neither κ=1 nor κ=19 makes the exact singleton numerator divisible by x; both remainders and the distinct nonzero L_κ mod x are in the replay. This preserves the failed lift and does not exclude other divisors or additional blocks.
