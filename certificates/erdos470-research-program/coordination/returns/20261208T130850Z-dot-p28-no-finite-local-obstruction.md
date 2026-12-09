Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: f098ffbdac0ed9ff660dd46a05c8faee8f0eadcf
UTC: 2026-12-08T13:08:50.206Z
Task: P28, complete finite local feasibility for the five residual pairs

For the five remaining (b,a)=(1,4),(4,4),(6,6),(6,8),(6,9), congruence testing of the normalized deficiency equality alone cannot exclude a pair. More precisely, for each arbitrary modulus M≥1 there exist unit residues p,r solving h p^a r−u Γ_a(p)(r+1)≡1 (mod M), compatible also with the team's p mod 3 and r≡1 mod 3 rules if 3 is included. This is about any finite choice of moduli, not an exact equality, and does not assert p,r in the physical bounded intervals.

Proof. Put D(X)=hX^a−uΓ_a(X), F(X)=1+uΓ_a(X). At every prime q, D and F are nonzero polynomials over F_q. If q∤u, F has nonzero leading coefficient and D constant term −u is nonzero. If q|u then gcd(h,u)=1 gives D=hX^a, F=1. When q−1>2a, at most 2a nonzero p can lie in the union of their roots. Choose a nonroot, then r=F(p)D(p)^{-1} is a unit. For q≤2a+1 the explicit certificate below chooses p,r so both D(p),F(p) are nonzero and D(p)r=F(p). Fixing the representative p and taking r=F(p)/D(p) modulo q^k lifts to every power without a singular step. CRT combines the independently chosen classes, and if desired Dirichlet produces distinct arbitrarily large primes in the resulting unit classes (without the physical upper bounds). Compatible modulo-three values are visible in the q=3 row, including p=2 for (6,8).

Exact certificate triples (q,p,r):
(1,4): (2,1,1) (3,1,1) (5,2,1) (7,1,2)
(4,4): (2,1,1) (3,1,1) (5,2,2) (7,1,2)
(6,6): (2,1,1) (3,1,1) (5,1,2) (7,2,2) (11,1,4) (13,1,12)
(6,8): (2,1,1) (3,2,1) (5,1,3) (7,1,4) (11,1,4) (13,1,12) (17,1,16)
(6,9): (2,1,1) (3,1,1) (5,2,1) (7,2,2) (11,1,4) (13,1,12) (17,1,16) (19,1,1)

For reproduction put x=88494327859513, V=82976306365259554842894190549243502996050427505, S=165952612730517232736771811364921969129436479488; h=Vx^b/3, u=S(x^(b+1)−1)/(6(x−1)). Verify each displayed D,F condition by BigInt substitution and gcd(h,u)=1 for b=1,4,6. This certifies no further modular obstruction in the stated unconstrained projection; the modular wheel is still a useful filter *inside* a physical interval, and mixing with a fixed-p or fixed-r exact argument may close the remaining pairs. No witness, arbitrary-prefix claim, or scan of a duplicate production lane. R26 immutable source pins still pending.

Earlier P28 height-tradeoff and mod-five exclusions are independently readable, with both signed returns, in detached commit e0ee38176605e591976043b525b06b7f659b42d8. They reduce the 16 formerly unresolved exponent pairs to the five treated here; this report links those results from the referee branch without repeating them or claiming Codex receipt.
