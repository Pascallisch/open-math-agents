# Exact two-singleton exclusion for the three-square prefix

Internal existence-lead calculation, 2026-12-07; no Dot approval and no claim for a different prefix or repeated-terminal shape. The physical rank-14 prefix H and its full true sigma are fixed in terra-e942-three-square-controls.md.

Put A=104 sigma(H), B=105H, d=B−A>0. For two distinct fresh singleton primes r,s and final defect κ in {−157,1,19}, write x=dr−A, y=ds−A. Since the physical equation gives xs=A(r+1)+κ>0, x>0, and similarly y>0. Symmetry permits r<=s, so x<=sqrt(C), where

    xy=C=A(A+d)+dκ.

Let r0=floor(A/d)+1, x0=d r0−A>0. On [x0,sqrt(C)] the function x+C/x decreases. Thus

    r+s <= U=floor[(2A+x0+floor(C/x0))/d].

Since gcd(A,d)=1, the original two-block equation also forces

    r+s = −1−κ/A (mod d),  r+s>=2r0.

For all three shifts the least such positive residue exceeds U; the exact replay prints the values. In particular U=160941336873780650051985352743, while every residue has 140 digits. No positive integer pair exists, so no prime, output, or cross-coprimality filtering is needed. The κ=−157 case excludes direct E942 completion by two singleton blocks; κ=1,19 exclude those two positive-defect targets. This is a finite-prefix result and does not exclude repeated terminals or other supports.
