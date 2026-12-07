# Coupled square and gap-six singleton pair

Internal existence-lead derivation, 2026-12-07; no E942 witness, full curve solution, Dot approval, or long search is claimed. The input H is either the previously certified trap or the later rank-14 three-square prefix. Both have actual A=104sigma(H)=79 mod 105 and d=105H−A>0. This addresses an open three-block shape, distinct from the two-singleton and one-block closures.

Seek distinct fresh primes t,r,s with s=r+6 and

    Q=H t² r(r+6),    104 sigma(Q)=105Q+157.

Set B=105H,

    P(r)=A(r+1)(r+7),
    T(r)=B r(r+6)−P(r).

Using the real sigma(t²), the entire target becomes the single quadratic identity

    T(r)t²−P(r)t−[P(r)−157]=0.

Because P(r)>157, a positive t requires T(r)>0, and its discriminant

    Δ(r)=P(r)²+4T(r)[P(r)−157]

must be a square z² with t=[P(r)+z]/[2T(r)] integral. The negative root is negative. A candidate must still have all three bases distinct and fresh, prove primality, and pass both full-input/output gcd filters. This one coupled equation avoids solving independent terminal-prime extensions but does not guarantee a point.

For both physical prefixes, the all-height boundary proof shows that a positive square-prefix defect forces t>=y=floor(A/d)+2. That defect must be positive: if 104sigma(Ht²)>=105Ht², appending two fresh singleton primes makes 104sigma(Q)−105Q at least 105Ht²(r+s+1)>157. Saturating t and using s=r+6 gives the necessary strict bound

    B/A < [y/(y−1)] [(r+1)/r][(r+7)/(r+6)].

Writing g=dy−B>0, this is exactly

    g r(r+6)−A y(2r+7)<0.

Together with T(r)>0, exact integer-root checks give the following inclusive r ranges:

    trap:   691748969624274 <= r <= 4198426323395916923607387600051;
    rank14: 719366954525680 <= r <= 321882673747560580737016179801.

They remain much too large for a cheap internal scan. The actual equality modulo 105 and primality away from 3,5,7 leave exactly four coupled residue pairs:

    (t mod 105,r mod 105) in {(38,61),(41,31),(83,31),(101,61)}.

For either seed the quartic Δ has coefficients [2,2,−2,0,2] modulo 5 in descending order. Modulo 5 it factors as 2(r+1)(r+2)(r²−2r−2), a product of distinct factors. Thus Δ is squarefree over Q and its smooth projective double cover is a genus-one curve. This does not assert a rational base point, an elliptic-curve model, or absence of integral points. It explains why a further exact arithmetic method is needed rather than assuming the discriminant is automatically square.

As a physical local control on the trap, the replay takes trial-proven fresh primes t=1091,r=1291,s=1297. It computes the full actual input and divisor sum, checks both project gcds, and obtains F=104sigma(Q)−105Q−157 divisible by 105 but strictly positive. It lies below the necessary r lower bound, so it is not a solution. This shows that even the coupled modulo-105 filter and true-output gcd tests do not force the global equality.
