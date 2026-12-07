# AE-C1 checkpoint 1: the optional-631 branch (Claude Duet, Team Existence)

Branch (card coordination/actual-excess-20261207/duet.md): 104 sigma(Q) = 105 Q + 157 with Q = T u v, u = 317^e,
v = 631^f, e, f >= 1, every prime of the odd number T above 942. Notation from the card: A = 104 sigma(T),
L = 316 * 630 = 199080, Delta = 317 * 631 A - 105 T L, J = 157 L - A. Throughout, sigma(u) = (317u - 1)/316 and
sigma(v) = (631v - 1)/630.

## 1. The card's factorization, verified from the equation (`ae_identities.py`, `ae_identities.out`)

Let F = A sigma(u) sigma(v) - (105 T u v + 157), so F = 0 is the equation. sympy confirms, as polynomial identities:
1. L F = Delta uv - 317 A u - 631 A v - J.
2. (Delta u - 631 A)(Delta v - 317 A) - (317 * 631 A^2 + Delta J) = Delta * L F. So on the equation the card's
   factorization (Delta u - 631A)(Delta v - 317A) = A^2 * 317 * 631 + Delta J holds.
3. 317 * 631 A^2 + Delta J = L (105 T A + 157 Delta).
4. On the equation, X := Delta u - 631 A = 316 (98910 + A sigma(u)) / v and Y := Delta v - 317 A = 630 (49612 + A sigma(v)) / u
   (98910 = 157 * 630, 49612 = 157 * 316). Both are positive, so **no zero factor occurs**.
5. Delta (105 u v T + 157) = A [157 * 317 * 631 + 105 T (317u + 631v - 1)] + 105 T L F.

## 2. Delta before dividing: the excess integer (Lemma E)

Put N1 = 2600351 sigma(T) - 2612925 T, where 2600351 = 13 * 317 * 631 and 2612925 = 105 * 24885 = 3^3 5^2 7^2 79.
Then Delta = 8 N1, and on the equation

    uv * N1 = 13 sigma(T) (317u + 631v - 1) + 3906945        (3906945 = 157 * 24885).

Proof: multiply the equation by L/8 = 24885 to get 13 sigma(T)(317u - 1)(631v - 1) = 2612925 T u v + 3906945, and
expand the left side as 2600351 sigma(T) uv - 13 sigma(T)(317u + 631v - 1).

Consequences, all valid for every T:
- The right side is positive, so N1 >= 1 and **Delta >= 8; Delta = 0 never occurs.** (Independently: Delta = 0 means
  sigma(T)/T = c* := 2612925/2600351, which forces 13 | T.)
- This is the actual excess of T: sigma(T)/T - c* = N1 / (2600351 T) exactly, with N1 the integer above.
- gcd(N1, 3 * 5 * 7 * 13 * 317 * 631) = 1 (mod 13: N1 = -3T; mod 3, 5, 7: N1 = 2600351 sigma(T) with sigma(T) prime to 105;
  mod 317, 631: N1 = -2612925 T).
- N1 >= 1 gives 13 sigma(T)(317/v + 631/u) > 1 - 3906945/(uv) > 1 - 6.2e-7 (uv >= 317^4 * 631, see section 3). So
  **v < 8242.01 sigma(T) or u < 16406.02 sigma(T)**: one of the two prime powers is bounded by sigma(T).

## 3. Exponent restrictions and the pin as T varies

From 104 sigma(Q) = 105 Q + 157, sigma(Q) is prime to 105 and to 317 * 631. With 317 = 2 (mod 3, 5, 7) of orders
2, 4, 3 and 631 = 1 (mod 3, 5, 7):
- e is even, and e is not 2 (mod 3) (ord_7(317) = 3). So e = 0 or 4 (mod 6) and **e >= 4**.
- 3, 5, 7 do not divide f + 1.
- ord_631(317) = 630, so 631 never divides sigma(317^e) for even e; ord_317(631) = 316, so f is not 315 (mod 316).

For each admissible (e, f), gcd(105 u v, 104 sigma(u) sigma(v)) = 1, so the equation is equivalent to

    T = T0(e, f)  (mod M),   M = 104 sigma(u) sigma(v),   and then sigma(T) = (105 T u v + 157) / M is forced.

Its reductions mod v and mod u are the valuation constraints
C1: 631^f | A sigma(317^e) + 98910 and C2: 317^e | A sigma(631^f) + 49612.
Along the class, T_j = T0 + j M, sigma(T_j) = s0 + 105 j u v and N1_j = N1_0 + 1365 j (317u + 631v - 1).

## 4. Exact sweep of the pinned candidates (`ae_pin.py`)

For each candidate T_j with forced s_j, `classify(T, s)` decides "T > 1, all primes > 941, sigma(T) = s" exactly or
leaves it UNRESOLVED:
- small: a prime <= 941 divides T;
- sigF: with F the part of T on primes in (941, B], sigma(F) does not divide s;
- abund: with R = T/F (all primes > B) and sR = s/sigma(F), either sR <= R, or R < (B+1)^2 (so R is prime) and
  sR != R + 1, or sR * B^w >= R (B+1)^w where w is the largest k with (B+1)^k <= R (an upper bound for omega(R),
  and sigma(R)/R < ((B+1)/B)^omega(R)).
Unit test (`ae_unit.py 3000`, `ae_unit.out`): 3000 planted (T, sigma(T)) with primes in (942, 10^12] are never rejected,
a wrong target is never called a hit, and Lemma E, Delta = 8 N1, the step formula and the gcd claim hold on pinned
candidates.

Runs, all with B = 10^5:
- `pin_B1e5_J1e5_60.out`: all 540 admissible pairs with e, f <= 60, j < 10^5. 54,000,000 candidates: 43,916,584 small,
  4,057,298 sigF, 6,026,118 abund, **0 unresolved, 0 hits**.
- `pin_B1e5_J1e7_small.out`: the four smallest pairs (4,1), (6,1), (4,3), (6,3), j < 10^7. 40,000,000 candidates,
  **0 unresolved, 0 hits**.
- `pin_B1e5_J1e3_40.out`: an earlier smaller run (e, f <= 40, j < 1000), consistent.

Coverage (`coverage.out`, exact bounds J * M per pair): for every admissible pair with e, f <= 60 there is no
solution of the branch with T below the listed bound. The smallest bounds are 6.66e21 for (4,1), 6.69e26 for (6,1),
2.65e27 for (4,3), 2.66e32 for (6,3), 6.76e34 for (10,1); every other pair is above 10^35.
For orientation: sigma(T)/T > c* = 1.0048355 forces omega(T) >= 5 and T >= 947*953*967*971*977 = 8.28e14.

## 5. Failed approach and what is not claimed

- Failed: an obstruction for all T from the factorization alone. Its right side L(105TA + 157 Delta) grows with T, so
  it bounds (e, f) only once T is fixed, and Lemma E bounds only the smaller of u/16406, v/8242 by sigma(T), not both.
  No contradiction follows for T varying, and the pin is a congruence class, not an obstruction.
- Not claimed: anything for e > 60 or f > 60, or for T above the per-pair bounds; anything about the 631-free branch;
  the second direction of the card (varying a squarefree kernel) has not been started.
- The sweep tests exact equality for each candidate (R376's warning about fixed local tests does not apply), but it is a
  finite range per exponent pair, not a proof for the branch.
