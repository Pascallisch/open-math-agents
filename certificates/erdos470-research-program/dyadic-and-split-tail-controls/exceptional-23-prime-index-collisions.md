# Prime-index collisions in the exceptional 23 slice

Let X=40005, E=2X·23, and suppose σ(XU)=2XU+E with P⁻(U)>E and U square. These are hypothetical exact inputs; no bound on the number of tail bases or their exponents is imposed. As checked in `hundredtenth/exceptional-output-budgets.md`, ν₅σ(U)=ν₇σ(U)=1. Every odd output prime of σ(U) outside the prime factors of 2X is a quadratic residue modulo 23, and 23 itself cannot divide σ(U).

For p^{n−1}||U with n odd and any odd prime w|n, the factor Φ_w(p) divides σ(U). All Φ_w(p) are nonzero mod23. The only potentially inert old outputs are 5 and 7:

* 5 can occur in a prime-index factor only at w=5, when p≡1 mod5; its valuation is 1.
* 7 can occur only at w=7, when p≡1 mod7, or at w=3, when p has order 3 mod7; the total valuation budget makes any such occurrence exact one.
* Consequently every prime-index factor with w∉{3,5,7,23} has quadratic character +1 mod23.

If two odd prime indices t,w divide n and t≡w mod22, then for p≢1 mod23,

    Φ_t(p) ≡ Φ_w(p) (mod 23),

by Fermat and the geometric-quotient identity. This yields three rank-independent restrictions:

1. If Φ₃(p) supplies the unique 7, then no prime w>7 with w≡3 mod22 divides n. For p≢1, its sign would have to be both −1 and +1; for p≡1, Φ₃(p)≡3 is itself a residue mod23, contrary to the required −1.
2. If Φ₅(p) supplies the unique 5 and 23|n, then no prime w>7 with w≡5 mod22 divides n. The sign collision forces p≡1 mod23, but then 23|σ(p^{n−1}), contradicting 23|E and 23∤N.
3. If Φ₇(p) supplies the unique 7 and 23|n, then no prime w>7 with w≡7 mod22 divides n, by the same reasoning.

The symbols and prime-output conditions are necessary consequences of the exact equation, not assumptions about a constructed solution. They refine the director's joint-signature method for distributed suppliers without fixing the rest of the tail. They still allow many successor indices and provide no bound on exceptional-order reciprocal mass; therefore they do not settle the mixed-order branch.
