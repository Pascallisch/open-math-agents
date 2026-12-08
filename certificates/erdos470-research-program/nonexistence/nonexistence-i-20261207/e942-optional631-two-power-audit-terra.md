# Independent two-prime-power check at the optional-631 prefix

Terra Nonexistence I, 8 December 2026. This independently reconstructs the director's `synthesis/check-two-fresh-powers-optional631.py` for the single specified prefix. It does not factor the large hyperbola constant and does not cover other prefixes or more than two fresh bases.

The prefix is

    H=317⁴·631·967·997·1051·1237·100003,
    A=104σ(H),  B=105H,  c=157.

All displayed bases are prime (trial checked). Any solution Q=Hp^a r^b with a,b≥1 and distinct fresh primes p<r must satisfy

    Aσ(p^a)σ(r^b)=B p^a r^b+c.                          (1)

No exponents are capped in the input.

Write d=B−A>0. If p≤A/d, then A(p+1)≥Bp. Since σ(p^a)≥p^(a−1)(p+1) and σ(r^b)≥r^b+1, the left side of (1) minus Bp^a r^b is at least Aσ(p^a)>c, a contradiction. For this prefix floor(A/d)=978, and 979=11·89 is composite. Thus p≥980, and any actual prime begins at least at 983. This lower-bound argument uses the actual positive shift c and both positive-height blocks; it is not an assumption that each saturated factor is already below B.

Saturation of both factors in (1) yields

    α=A p r−B(p−1)(r−1)>0.

For p≥980, dp−B>0, so

    r < B(p−1)/(dp−B).

This function decreases with p, and its strict integer upper bound at p=980 is 4368898. As r>p, a pair can exist only if A p²>B(p−1)²; the ratio p/(p−1) decreases, so the first failure permits terminating the ordered p loop. These signs and strict/inclusive endpoints match the director's enumeration.

For U=p^a,V=r^b,D=(p−1)(r−1), direct expansion of (1) gives the exact linear relation

    (αU−Ar)V=A(pU−1)+cD.                                (2)

The right side is positive, so the denominator is positive for any solution. Rearranging also gives

    (αU−Ar)(αV−Ap)=D(AB+cα)=W.                           (3)

The second factor is likewise positive by symmetry, hence the first is a positive integer at most W. Consequently αU−Ar≤W is a finite and complete stopping condition for all p-exponents. The independent replay solves (2) directly for V and checks whether it is an exact positive r-power; it does not factor W. It also verifies the independent necessary scalar congruences

    p^a | Aσ(r^b)+c(p−1),
    r^b | Aσ(p^a)+c(r−1),

obtained by multiplying (1) by p−1 or r−1 and reducing modulo the relevant full power. These are checks on a true solution candidate, not a substitute for (1).

The separate odd-only prime sieve and direct-linear solver `check-optional631-two-power-independent-terra.py` returns **85776** ordered-by-size fresh prime pairs, **991155** examined positive p-powers, and zero solutions, matching the director. It also recovers the unrelated planted positive control A=715, B=942, c=150 with (p^a,r^b)=(5²,17³). No large integer factorization was used. The zero is conditional on exactly the fixed H and exactly two distinct fresh prime bases at arbitrary positive heights; it is not a result for other prefixes, a general E942 exclusion, or a weird-number proof.
