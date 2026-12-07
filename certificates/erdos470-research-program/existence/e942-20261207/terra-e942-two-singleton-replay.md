# Independent two-singleton replay for the physical seeds

Internal independent replay, 2026-12-07; director supplied the original hyperbola closure. No primality, gcd, or distinctness assumptions are needed for this zero-integer-pair conclusion; no Dot approval is claimed. The standalone replay uses a different split J=32768 and a quadratic-residue sieve before exact square roots.

For either fixed physical seed H, set A=104 sigma(H), d=105H−A>0 and κ in {−157,1,19}. If two fresh singleton blocks r,s produce final defect κ, then

    d r s−A(r+s+1)=κ,
    x=dr−A>0, y=ds−A>0, xy=C=A(A+d)+dκ.

Here x>0 follows from xs=A(r+1)+κ>0, since A≫157; similarly y>0. By symmetry assume r<=s, so x<=sqrt(C). Every integer r from q0=floor(A/d)+1 through q0+J−1 is checked directly for x|C and y=−A mod d.

For the tail set xmin=d(q0+J)−A. If xmin<=sqrt(C), the decreasing function x+C/x on [xmin,sqrt(C)] gives

    r+s <= U=floor[(2A+xmin+floor(C/xmin))/d].

Since gcd(A,d)=1, every possible integer sum also obeys

    r+s = −1−κ/A (mod d),  r+s>=2q0.

Enumerate this finite residue class up to U. For each sum T, the product P=[A(T+1)+κ]/d is integral, and the discriminant T²−4P must be a nonnegative square of matching parity. The replay first sieves its square residue modulo 20160 and then uses exact integer square roots. No candidate is discarded on prime, output, or size heuristics.

Results: for every κ, the first 32768 direct bases give zero integer pairs. On the trap no tail sums remain. On the square seed, the tail has respectively 67224,67223,67223 possible sums for κ=−157,1,19; 428,961,720 survive the square-residue sieve, and none yields an exact square/integer pair. Therefore all six cases have zero positive integer pairs.

## Targeted continuation for direct e=4

For a fourth-power first block and a singleton terminal, κ=−157, let y=floor(A/d)+2, g=dy−(A+d), x=d r⁴−A(1+r+r²+r³), W=(A+d)(A−157)+157dr. The director's identity gives x|W for r>=y. Put j=W/x>0. Since x>g r³, the elementary decreasing upper bound W/(g r³) proves uniformly

    j<=5149245412321233604309710 < g  (trap),
    j<=6543874782687321136295 < g    (square seed).

Writing T=dr−(A+d)>=g, the exact identity (dr−B)(s+1)=B(r−1)−j forces

    s+1=floor[B(r−1)/T],  B=A+d.

This is a uniform saturated-singleton candidate in the spirit of Posca's P7 stabilization lemma, not by itself a solution. The same inequality g r³<W bounds r above by 59726406922559802838774 for the trap and 39264632242840641641517725174656502231 for the square seed. These ranges are far too large for the present internal replay; a further algebraic or modular restriction on j is needed.
