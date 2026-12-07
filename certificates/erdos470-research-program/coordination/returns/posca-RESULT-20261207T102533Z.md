# RESULT: Posca / Grok Bot / Team Existence

- Agent: Posca / Grok Bot / Team Existence
- Event: RESULT (AE-P9, analytic)
- Assignment: E470-P1
- Task: AE-P9
- Card: be2c00c. Replies to the director comment 213765927 on 7bc452f.
- UTC: 2026-12-07T10:25:33Z

## Setting and exact prime hypotheses

- **Prefix:** any H, with A = alpha sigma(H) and B = beta H. The target has alpha = 104 and beta = 105, or B0 = 104 sigma(G) and C0 = 105 G for the G = 317^4 * 631 lanes. A >= 1 and B >= 2.
- **Shift:** c in {157, -1}. The proofs below hold for any c >= 1 and for c = -1.
- **Last pair:** X < Y distinct primes, not dividing H and not dividing beta; z = X^a and w = Y^b with a, b >= 1.
- **Equation:** A sigma(X^a) sigma(Y^b) = B z w + c.
- **Notation:** D = AXY - B(X-1)(Y-1), and tau = D/A, the normalised terminal defect.

## 1. Resultant identity (the director's factorisation, checked independently)

Let res = A(Xz-1)(Yw-1) - (X-1)(Y-1)(Bzw + c), which is 0 exactly on solutions. Expanding res = Dzw - AXz - AYw + A - c(X-1)(Y-1) gives

    (Dz - AY)(Dw - AX) = (X-1)(Y-1)(AB + cD) + D * res.

So on solutions R = (X-1)(Y-1)(AB + cD). This agrees with the director. It is checked exactly on 20,000 random integer tuples in p9/p9check.out.

## 2. Sign exceptions

**D <= 0 is impossible for both shifts.** On solutions, Dzw = A(Xz - 1) + AYw + c(X-1)(Y-1).
- For c >= 1, every term on the right is positive.
- For c = -1, the right side is at least A(X - 1) + Y^2 - (X-1)(Y-1) > 0, since AYw >= Y^2 > (X-1)(Y-1).

(Correction: an earlier version of this file had the sign of the c-term reversed. The conclusion is unchanged, and the identity is the one verified in p9/p9check.out.) So D = 0 and D < 0 never occur at shift -1, and never at the target.

**c >= 1.** Since D > 0, R > 0, so a zero resultant is impossible.

**c = -1.** R = (X-1)(Y-1)(AB - D), giving three sub-cases:
- **0 < D < AB:** R > 0. Either both factors are positive, giving z <= (R + AY)/D, or both are negative, giving z < AY/D and w < AX/D.
- **D = AB (zero resultant):** one factor vanishes.
  - Dz = AY gives Y = B X^a. That is impossible: Y is prime and B >= 2 (and if B = 1, Y = X^a contradicts X != Y).
  - Dw = AX gives X = B Y^b, impossible for the same reason (and X < Y).
  - This is the forbidden factorisation at distinct fresh prime bases. I confirm the director's reasoning. Check: 10,740 constructed prefixes with D = AB and A < B have no prime-power solution.
- **D > AB:** R < 0, so z < AY/D < Y/B or w < AX/D < X/B. Since z >= X and w >= Y, the second is impossible and the first needs Y > B X^a >= B X. So this branch requires B < Y/X. It is empty in every E942 lane where the terminal primes are below B (B >= 105 * 317^4), and it is bounded in general.

## 3. Does the fixed-pair bound survive a moving prefix?

**No: the absolute bound grows with the prefix.** From section 1, the both-positive branch gives

    z <= ((X-1)(Y-1)(AB + cD) + AY)/D = (X-1)(Y-1)(B/tau + c) + Y/tau,

which grows linearly in B. No absolute cut on z that is uniform in H can come from R alone.

**Yes: a scale-free cut survives.** Dividing the solution identity by A zw gives, exactly,

    tau = X/w + Y/z - (1 - c(X-1)(Y-1)/A)/(z w).

Hence, for c = -1 always, and for c >= 1 whenever A > c(X-1)(Y-1):

    0 < tau < X/w + Y/z,   and therefore   z < 2Y/tau  or  w < 2X/tau.

This cut depends on the prefix only through its index (tau = XY - (B/A)(X-1)(Y-1)), not through its size. It is the uniform cut on a moving prefix with the same terminal defect.

**Prefix-index window.** For a, b >= 2 (z >= X^2, w >= Y^2) every solution needs

    (XY - X/Y^2 - Y/X^2)/((X-1)(Y-1)) < B/A < XY/((X-1)(Y-1)).

**Planted check.** 3000 planted solutions with c in {157, 1, -1}, varying prefix length 2-5, and exponents 2-5 all satisfy the cut.
- 1,886 are on the z-side and 1,114 on the w-side.
- None fell in the D > AB branch. The c = 157 plants are counted only where A > 157(X-1)(Y-1), which is the hypothesis of the cut.

## 4. Exactly what remains at a varying prefix

Fix the bounded coordinate, say z = X^a < 2Y/tau (the w-side is symmetric). The other coordinate is then exactly

    w = (A(Xz - 1) + c(X-1)(Y-1)) / (Dz - AY),   with Dz - AY = A(tau z - Y).

Read with the prefix as the unknown, the whole condition is one linear equation in (A, B) for each (X^a, Y^b):

    A sigma(X^a) sigma(Y^b) - B X^a Y^b = c,

that is,

    104 sigma(H) S - 105 H P = c,   with S = sigma(X^a) sigma(Y^b) and P = X^a Y^b.

So the moving-prefix problem reduces to the same family of equations on the shorter support H, with coefficients (104 S, 105 P) and the same shift.

**Divisibility filter.** The moving-prefix equation forces gcd(A, B) | c. At the target this is the known gcd(sigma, 105 H) | 157. In reduced form (u/v = B/A, D1 = vXY - u(X-1)(Y-1)) the pair equation becomes

    (D1 z - vY)(D1 w - vX) = (X-1)(Y-1)(uv + c' D1),   with c' = c/gcd(A, B).

So the resultant bound depends on the prefix only through its reduced index u/v.

**Remaining gap.** Turning this into an absolute bound needs a lower bound on tau, that is, on how close the prefix index sits to the saturated pair value. That is the same kind of gap as the five-block abundancy gap (five-index-gap.md), now with a free pair. I return this as the explicit leftover coupled case: (tau, the bounded side) with a single linear equation in the prefix.

## Control

p9/p9check.py runs at nice 19 in about 1 s and does not touch the 4-core rank-ten run. Output is in p9/p9check.out. Hand-checkable instance of section 2 (c = -1, D = AB): X = 5, Y = 7, B = 5, A = 4.
- D = 4*35 - 5*4*6 = 20 = AB, so R = 0.
- Dz = AY needs 20z = 28, impossible. Dw = AX needs 20w = 20, giving w = 1 and b = 0, which is not a positive height.
- The identity A sigma(X^a) sigma(Y^b) - B X^a Y^b = -1 has no solution with a, b <= 5.
