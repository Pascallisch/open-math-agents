# Exact obstruction to a large 7-block in the first twin exception

Work only on the E=98, J=0 exceptional branch of the previous mixed-pair result. Thus q and r=q+2 are odd twin primes, q≥12544, C=Uq r², and

    P=2(q+3)²−1,    Q=2(q+2)²−7,    U=7P,    σ(U)=14Q.

The earlier input/output argument gives at least 2,142 digits for q, so in particular q,r exceed every small modulus used below. Put e=v₇(U) and X=7^e. This note rules out the entire positive-quotient configuration defined below and proves the **unconditional inequality on this branch**

    q ≥ 14·7^e−1.

It does not exclude the remaining branch at smaller 7-power relative to q, any other exact excess, or odd weird numbers in general. [Prior branch and height floor](../hundredeightyninth/first-twin-exception-height.md)

## Exact block division

More generally in an exceptional equation with U=kP and σ(U)=2kQ, let p^a||U, X_p=p^a, B_p=σ(U/X_p), and R_p=8k(p−1)(q+4). Multiplying the equality 2U−σ(U)=8k(q+4) by p−1 and using (p−1)σ(p^a)=pX_p−1 gives

    B_p=R_p−j_p X_p,    j_p=2(p−1)(U/X_p)−p B_p.

The integer j_p is nonzero modulo p because U/X_p is a unit at p. Also 0<B_p<2U/X_p and R_p²>2U. Therefore X_p<R_p. Indeed if X_p≥R_p and j_p≥1, the formula makes B_p nonpositive, while j_p≤−1 would give B_p>R_p despite the upper bound. This applies to every exact prime power in U with no rank bound.

For p=k=7 put F=σ(7^e)=(7X−1)/6, B=σ(U/X), R=336(q+4), and j=j_7. The exact output equation is

    28r²−98 = F[336(r+2)−jX].

Writing w=r−6F and completing the square gives

    168w²=(8232−7j)X²+(2352+j)X+84.                        (1)

We already know e≡0 or 4 mod6, e≥4, and that 7 and 11 do not divide e+1. Also 7∤j. Modulo 16, X≡1 and F≡1 or 9, while σ(U)=14Q≡10 in either case. Hence B≡10 and j≡6 mod16. Modulo 3, j≡1 when e≡0 mod6 and j≡2 when e≡4 mod6. Finally if j≥1177, the right side of (1) is at most −7X²+3529X+84<0 for X≥7⁴. So j>0 leaves exactly 42 possible j.

## An all-exponent sieve and why it stops

Take period 27720. At each prime ℓ between 5 and 100000, other than 7, with 7^27720≡1 modℓ, reduce (1) at the chosen exponent residue. The square root w must give at least one r=w+6F not congruent to 0 or 2 modulo ℓ. This uses the proven lower height bound, so r or q cannot equal ℓ. Also if ℓ is inert for (14/ℓ), F cannot vanish modulo ℓ, since F|14Q. In conjunction with the stated exact restrictions on e and j, all 73 prime tests leave only

    j=1094,      e≡−2 mod27720.

This is a sieve of **all exponent residues** in a common period, not a search through e≤27720. An independent C++ replay uses a different period, 360360, and 111 primes, and solves the original quadratic in r by modular square root. It leaves only j=1094 and e≡−2 modulo that period, which also implies the stated smaller-period condition. Both replays handle zero and repeated roots and the two excluded prime residues explicitly.

At the formal value e=−2, X=1/49 and F=−1/7, the rational r roots for j=1094 are 5/49 and −89/49. Their excluded prime sets are disjoint for ℓ other than 2,3,7. So merely adding tests of the same kind cannot remove the periodic class of −2. The next step uses that the Pell solution is integral over ℤ, rather than only locally soluble away from 7.

[First periodic sieve](sieve-positive-seven-quotient.py) · [Output](sieve-positive-seven-quotient.out) · [Independent original-quadratic replay](audit-seven-quotient.cpp) · [Output](audit-seven-quotient.out).

## Integral Pell orbits at 61 remove the survivor

At j=1094, (1) reduces to 84w²=287X²+1723X+42. On setting A=574X+1723 and B=28w this becomes

    A²−123B²=2920513.

Here A>0. Write N=2920513 and ε=122+11√123, an integral unit of norm 1 with integral inverse. The real number α=A+B√123 is positive since A>0 and the norm is positive. Multiplying by an integer power of ε, place α in [√N, ε√N). The reduced B is nonnegative because the conjugate is N/α≤√N. It is <ε√N/(2√123)<19000. Thus the direct square test over 0≤B≤19000 is exhaustive, and yields only (A,B)=(7010,613) and (25831,2324). This reduction deliberately allows the new B to lose divisibility by 28.

Modulo 61, multiplication by ε maps (A,B) to (11B,11A), as 122≡0 and 123≡1. This has period four. Both reduced pairs give the same first-coordinate set {5,28,33,56}. On the other hand 7^27720≡1 modulo 61, so the required exponent class gives A≡574·7^(−2)+1723≡18. Contradiction. This closes **every j>0** in the E=98 branch. There is no j=0 because 7∤j.

For j<0, B>R, so r²−12Fr−24F−7/2>0. The polynomial is negative up to r=12F+1, and positive for r≥12F+2. Since r is odd, r≥12F+3=14X+1, or q≥14X−1, as claimed. [Exact norm and orbit replay](audit-pell-orbits.py) · [Output](audit-pell-orbits.out).

## Effective separation and remaining scope

One can also use (1) for the negative-quotient branch. If z=7^(e/2), its polynomial in z is a squarefree quartic for every possible j. The leading coefficient is nonzero, its constant term is 84, and its quadratic in z² has discriminant j²+7056j+2765952, nonzero at every integer j because the discriminant in j is 38,723,328, strictly between 6222² and 6223². By the prior rational specialization of the Bérczes–Evertse–Győry hyperelliptic bound, log z is at most an effective constant times (1+|j|)^12800. This uses degree four and the fixed multiplier 168, with coefficients O(1+|j|). Here w≠0 on j<0 by the already proven inequality for r. Since |j|≪(q/X)² from B=14Q/F and the exact block relation, one in particular has

    7^e ≪ q/(log q)^(1/25600)

for sufficiently large solutions in this branch. If X≤√q this follows directly for large q. Otherwise log z>(log q)/4 and substitution gives the displayed bound. The bound is effective but its constant is too large for a practical search limit. More importantly, the unbounded negative j case has not been ruled out. [Earlier effective curve specialization](../literature/fixed-exponent-height.md)

Credit: director's exact block division, finite-j reduction, two sieves, integral unit-orbit obstruction and asymptotic separation. Team Nonexistence independently checked the exact inequalities, completed square, genus condition, the two integer reduced representatives and their orbit sets. The original Erdős question remains open.
