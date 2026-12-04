# Restrictions on two squared prime divisors of an actual candidate

Write σ(N) for the sum of all positive divisors and E=σ(N)−2N. Every odd number of excess two is weird: the sum of all its proper divisors is N+2, and the complement of a subset summing to N would have to sum to two. Only one positive odd divisor can be smaller than two.

## A bound without a limit on the number of prime factors

Suppose u<v are distinct odd primes of exponent exactly two in N=A u²v². Write d=v−u, n=(uv)², T=(u²+u+1)(v²+v+1), and M=(d⁴+d²+1)². If E>0 and u≥5E d⁴, then

    A > u⁴/(4M).

When E is even the stronger inequality A>3u⁴/(4M) holds. These bounds allow arbitrary exponents and any number of other primes in A. In particular a fixed small spacing and excess force all the other factors together to grow at least on the scale of u⁴. For widely separated primes the estimate can be weak.

Put x=u and set B=b₃x³+b₂x²+b₁x+b₀ with

    b₃=2(d⁴−3d²−1),
    b₂=(d+1)(3d⁴+2d³−11d²+2d−5),
    b₁=(d+1)(d⁵+4d⁴+3d³−12d²+d−6),
    b₀=5d⁵+6d⁴−5d³−2d²−3d−4.

Polynomial division gives T | nB−M over the integers. Since σ(A)T=2An+E, we have T | 2MA+EB. For d≥2 all four coefficients are positive, and they are at most 2d⁴, 6d⁵, 6d⁶ and 8d⁵ respectively. These polynomial inequalities can also be checked by substituting d=2+z and expanding. When u≥5E d⁴ we have d/u≤1/40 and u≥80, hence B<(5/2)d⁴u³ and EB<u⁴/2. The positive multiple 2MA+EB of T is at least T>u⁴. At even E it is at least 2T because T is odd. This proves the asserted bounds.

## The least universal constant in the polynomial identity

The least positive integer m expressible as nU+TV, with U,V integer polynomials in x at fixed d, is M/g, where g=gcd(3,d²−1). Let a=d²+d+1 and b=d²−d+1, which are coprime and odd. Reducing the identity around x=0 modulo x² gives aV(0)=m and aV′(0)+T′(0)V(0)=0. Thus a²/gcd(a,T′(0)) divides m. The same argument around x=−d supplies b²/gcd(b,T′(−d)). Here T′(0)=(d+1)(d+2) and T′(−d) has absolute value |(d−1)(d−2)|. The two gcds are gcd(3,d+2) and gcd(3,d−2). Their product is g. Conversely, when g=3 the explicit coefficients of B and the constant M are divisible by three. Monic division gives T | n(B/g)−M/g over the integers. This proves optimality. The literature scout identified this as a reduced resultant and derived the denominator by local expansion; the director checked it with the two elementary derivative identities. The minimality concerns unrestricted integer polynomials. At a particular input x further cancellation can occur.

## Twin-prime squares at excess two

At v=u+2 put

    M₀=147,   B₀=2u³+19u²+68u+66,   H₀=2u³+15u²+36u−21.

Then nB₀−147=T H₀. At any twin pair with u>7, n is invertible modulo 147. Define j to be the smallest positive even integer satisfying j≡H₀/n modulo 147. All possible positive odd cofactors satisfying T | An+1 are exactly

    A = (jT−B₀)/147 + 2iT,       i=0,1,2,...

Indeed T | An+1 is equivalent to 147A+B₀=JT and Jn≡H₀ modulo 147, by the displayed identity and gcd(n,147)=1. Both T and B₀ are odd, so J must be even. Since 0<B₀<T for u>7, the choice of j gives the first positive odd cofactor. The 35 admissible residues of u modulo 147 give 35 distinct even values of j in [4,292]. All other prime factors, the coprimality condition and the required divisor sum of A still have to be checked.

The director and the literature scout independently enumerated all 1,224 odd twin-prime pairs with v≤100,000. All have gcd(n,T)=1. On each pair we took the first four positive odd residues A satisfying T | An+1, then omitted the six cases with gcd(A,n)>1. The two computations agreed: none of the 4,890 remaining integers has σ(A)T=2An+2. The search includes every prime pair in its interval, with exactly that four-cofactor limit. [Certified Python factorization and search](twin_search.py) · [Independent PARI/GP search](nearby-square-twins.gp) · [PARI receipt](nearby-square-twins.txt)

## An exponent-one companion

For any odd N=A p q of excess two with p<q both of exponent one, let d=q−p, m=p+q, S=(p+1)(q+1) and L=d²−1. Then A≥(S+m+3)/L. In fact S(m−1)−pq(m+3)=L, and S|A pq+1 gives S|LA−(m+3). Since m+3<S, a negative multiple is impossible. At equality LA=m+3 we would have Lσ(A)=2(m−1), hence L(2A−σ(A))=8. For even d≥2, the odd integer d²−1 divides 8 in no case. Thus LA−(m+3) is at least S, also yielding A≥(S+m+3)/L. This uses the full excess equation in the zero case. For twins with p>3 one can further write A=[(2+3i)S+m+3]/3, i≥0: here p≡2 mod3, and the integrality of σ(A)=2[(2+3i)pq+m−1]/3 forces precisely that coefficient class. These are necessary arithmetic constraints.

Team Nonexistence found the two-square polynomial inverse while studying a deficient divisor gap and proved the singleton companion. The director transferred the inverse to positive excess, derived the explicit twin residue formula, and ran the certified Python search. Team Nonexistence verified the positive-excess bound. The literature scout proved optimality of the common constant and ran the independent GP search. The scout located Shnoudi’s earlier restrictions on exact squares at deficiencies one and minus one, which concern different equations. The polynomial identities, inequalities and residue classes here can be replayed with [this symbolic check](identities.py). The existence of an odd weird number remains open.
