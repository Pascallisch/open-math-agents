# Independent audit of AE-T22 reciprocal quotient split

Internal existence-lead audit, 2026-12-07. The split and wheel construction are Thing 2's; the underlying physical seeds and resultant are credited in its signed receipt. No search arm, Posca traversal, E942 witness or Dot approval is claimed. Source: actual-excess-directive/evidence/thing2-e2b22f435522-thing2-20261207T132800Z-ae-t22-quartic-quotient-split.md.

For each seed put A=104 sigma(H), B=105H, d=B−A, y=floor(A/d)+2, and

    x(r)=d r⁴−A(r³+r²+r+1),  W(r)=B(A−157)+157dr,  k(r)=W(r)/x(r).

At r>=y, x>0. The quantity x(r)/r³=d r−A(1+1/r+1/r²+1/r³) is strictly increasing, while W(r)/r³ is strictly decreasing. Thus k is strictly decreasing, and x<=W holds precisely through one final integer R. Also

    1/x=(d r⁴)^(-1) sum_{n>=0} [(A/d)(r^(−1)+r^(−2)+r^(−3)+r^(−4))]^n.

The bracket lies in (0,1). Multiplication by W gives a positive convergent sum of positive inverse powers of r, each strictly convex; hence k is strictly convex on this range. Consecutive drops k(r)−k(r+1) therefore strictly decrease. The first t with drop<1 splits the direct integers [y,t) from quotient values 1 through floor(k(t)); strict monotonicity gives at most one real, and therefore at most one integer, base for each inverse quotient. No arithmetic branch is claimed exhausted.

The independent endpoint script compares exact integer products, not floating values, and reproduces

    trap:   R=59116269690518207, t−y=541700044235, floor(k(t))=539170698288;
    square: R=2099213162650834885876337178952, t−y=30870421560, floor(k(t))=30870421560.

For each physical seed, gcd(d,B(A−157))=1. Thus x|W forces gcd(x,d)=1; the earlier fixed-resultant identity forces x|L, and the replay checks gcd(L,A)=1. From (r−1)x=(dr−B)r⁴+A it follows that gcd(x,dr−B)=1. The exact identity

    W−B(r−1)x=(dr−B)(157−Br⁴)

then shows that x|W implies x|(Br⁴−157), making s=(Br⁴−157)/x−1 integral. This implication does not establish primality, freshness or the original equation without the remaining physical checks. For a true completion the complementary prefix Hs must be strictly deficient, giving s>A/d>1999; the singleton must also avoid the marked input bases and all required output factors.

The separate wheel script replays all 303 prime moduli through 1999. It permits all k residues in the degenerate x=W=Br⁴−157=0 case and finds no empty individual prime wheel. Over the first 13 primes, multiplying the residue counts divided by ell gives

    trap direct 0.0298332066516, inverse 0.000420651205085;
    square direct 0.0265466216527, inverse 0.000602839468646.

These agree with the signed approximate CRT fractions. They are proportions of all residues modulo the wheel, not counts of surviving finite-interval candidates. No sampled wheel check substitutes for exhaustive direct/inverse runs.
