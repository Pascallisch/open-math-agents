# Structural obstructions to the terminal zero-sum trap

Let M be deficient, S=σ(M), D=2M−S>0, and P a prime not dividing M with T=2M−DP>0. The zero-sum-free sufficient construction in `../fixed-terminal-reachability/fixed-terminal-reachability.md` asks that no positive multiple of P be a subset sum of the divisors of M. The following two exact obstructions do not prove general nonexistence of such traps and do not treat nontrivial closed carry components.

## Odd M of at most two prime bases

No odd M with at most two distinct prime factors satisfies the zero-sum-free condition under T>0.

For M=1, T>0 is impossible. For an odd prime power M=p^a, saturation gives P<2(p−1)/(p−2)≤4; the only fresh possible prime is P=2, and 1+p is an even nonempty divisor sum.

If M=p^a q^b with odd p<q, saturation gives I(M)<(3/2)(5/4)=15/8. Since T>0 is I(M)>2−2/P, P<16. If τ(M)≥P then a nonempty divisor subset sums to 0 mod P: take partial sums of any P divisor residues, all nonzero since P∤M. This eliminates P=3. P=2 is eliminated by 1+p.

For P≥5, I(M)>8/5. If p≥5, the saturation product is at most (5/4)(7/6)<8/5, so p=3; if q≥17 the bound is at most (3/2)(17/16)<8/5, so q∈{5,7,11,13}. The remaining exponents obey (a+1)(b+1)<P≤13, and their exact rational index tests are finite. `terminal_zero_sum_obstructions.py` checks them: the only survivor is M=3²·5=45, P=7, and even there 1+3+45=49 is a positive multiple of P. This is an all-exponent proof; the tiny finite check covers exponent patterns, not a height band.

## An even two-base family

Let M=2^k p, where k≥1, p is an odd prime, B=2^{k+1}−1, p>B, and D=p−B divides B+1. Then D is a positive power of two and no fresh prime P satisfying T>0 can be zero-sum-free.

All divisor sums of 2^k form [0,B]. Therefore the divisor subset-sum set of M is

    Y(M)=⋃_{v=0}^B [vp,vp+B],   S=B(p+1).

The only excluded residues modulo p are B+1,...,p−1, exactly D−1 residues. As D|B+1 and DP<(B+1)p=2M, both DP and (B+1)p are multiples of D, so

    DP≤(B+1)p−D=B(p+1)=S.

The residues P,2P,...,DP modulo p are distinct because D<p and P≠p. At most D−1 can be excluded, so a positive multiple jP with j≤D lies in Y(M). This covers all k and every prime p satisfying the displayed arithmetic conditions, without asserting that infinitely many such p exist. The script checks 1118 illustrative (M,P) pairs through k=6; those controls are not the proof.

As a comparison, the zero-sum condition alone is attainable without abundance: M=10 has S=18, so P=19 has no positive subset multiple, but T=20−2·19<0. For the actual even weird control M=10,P=7, the full divisor sums include 2+5=7. The carry start is therefore not an isolated vertex; the ordinary weird number 70 does not certify an all-power trap.
