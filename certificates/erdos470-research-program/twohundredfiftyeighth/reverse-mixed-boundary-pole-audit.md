# Audit: first boundary's three 5-adic parameter lattices

For the R256 m=4 boundary at δ=10,E=6, start x₄=0,x₃=t and reverse the polynomial recurrence. Independent divided-difference expansion gives

    x₂=t³+(18/5)t²+4t+3,
    x₁=(25t⁵+180t⁴+524t³+795t²+645t+210)/25,
    p=(125t⁷+1350t⁶+6360t⁵+17007t⁴+27890t³
       +28110t²+16180t+4075)/125,
    H=5(p−x₁).

The terminal q is reconstructed by the independent polynomial identity in the R256 audit. Its expanded denominator divides 625. We assume t∈Z[1/5]; under this assumption the following three lattices are necessary and sufficient for simultaneous integrality of p,q,H:

    t∈10+25Z,       t∈7/5+25Z,       t∈107/5+25Z.

For 5-integral t, the numerator of 125p modulo 5 is 2t⁴, forcing 5|t. Write t=5v. Direct expansion modulo 5 gives

    5p(5v)≡v−2,       5q(5v)≡−2v²+2v−1,

and H(5v) is an integer polynomial. The first congruence forces v≡2 mod 5; at that residue the second vanishes. This yields t∈10+25Z, and direct substitution shows each of p,q,H is an integer-coefficient polynomial in the lattice parameter.

For v₅(t)<−1, the leading term t⁷ of p has strictly smaller valuation than every other term: its t^k coefficient has 5-denominator at most 5^(7−k). Hence p is nonintegral. In the remaining pole case put w=5t, a 5-adic unit. Direct expansion gives

    5⁷p(w/5)≡w⁴(w³−w²+2w+2) mod 5.

Its only unit root is w≡2 mod 5. Set w=2+5v. The numerator is identically divisible by 125, and after that division its reduction modulo 5 is v³+2v²−2v−1, whose only root is v≡1. Therefore t=7/5+5z for some integer z. At this stage,

    5p(7/5+5z)≡z(z−2)(z+1) mod 5,
    5q(7/5+5z)≡2z(z−1)²(z+1) mod 5,

while H is an integer polynomial. Their common roots are z≡0,4, giving the two pole lattices. Substituting either t=7/5+25v or t=107/5+25v directly into all three reconstructed polynomials gives integer coefficients, proving sufficiency.

Thus the valuation −1 pole cases are genuine integrality lanes, not formal artifacts. Positivity, primality, freshness, and σ(H)=2H−10 are separate requirements; these lattices alone do not construct a terminal solution.
