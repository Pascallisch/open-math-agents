# Residue wheel for two strongly dominant prime powers, E = 150 (Posca, E470-P1)

Equation 48 sigma(U) = 55 U + 25 (U odd, coprime to 165, primes <= 150 only 67, 73, 107, 137; 165U weird).
U = x y h, x = p^a, y = q^b, p != q allowed primes, gcd(h, pq) = 1.

**Scope(mu):** mu*h <= min(x, y), with a, b >= 1 **unbounded**. Also x y > 25 (p-1)(q-1), which is automatic since h >= hmin ~ 10^44 by rank 22.
This is the strongly dominant sub-case of ../erdos470-pair-posca (lam = 1/mu).

## Exact identities
Put s = sigma(h), M = p x + q y - 1, P1 = (p-1)(q-1), and D = 48 s p q - 55 P1 h.
- (I1) D x y = 48 s M + 25 P1.
- (I2) D sigma(x) sigma(y) = 25 p q + 55 h M. This one is new: pq·xy - P1·sigma(x)sigma(y) = M.

Bound: 48 s < 55 h <= 55 min(x,y)/mu gives 0 < D < 55(p+q)/mu + 1. With mu = p+q, D <= 55.

## Congruence conditions (all forced)
- (G1) D x y == 25 P1 (mod 48), from I1.
- (G2) D sigma(x) sigma(y) == 25 p q (mod 55), from I2. This also forces 11 not dividing sigma(x) sigma(y).
- 5-adic: v5(sigma U) = 1 exactly, because 48 sigma U = 5(11U + 5) and 5 does not divide U. So V = v5(sigma x) + v5(sigma y) <= 1.
- From I2 = 5(5pq + 11 h M):
  - if 5 does not divide M, then v5(D) + V = 1;
  - if 5 divides M, then v5(D) >= 1.

The conditions depend on a only through T(a) = (x mod 48, sigma x mod 55, sigma x mod 25, x mod 5). T is purely periodic: the state (p^a, sigma p^a) mod 13200 is iterated to a full period, and pure periodicity is asserted in the code. Since a and b are independent, (p, q) is excluded for **all** exponents iff no (T(a), T(b), D) passes.

With mu = p+q (Dmax = 55), the test depends on p, q only through p, q mod 13200. Each excluded pair therefore excludes every pair (p', q') == (p, q) mod 13200, with p', q' allowed primes. Spot-checked on 5 pairs (lifted copies give identical counts).

## Controls (`python3 pair_wheel.py control`, runs/control.txt)
- Planted U = 67^6·73^6·151 and 107^5·137^5·157.
- For each, (A, B) is the best small-C pair for that U, C = A sigma U - B U, mu = floor(min(x,y)/h), and Dmax uses the planted xy.
- Both planted (T(a), T(b), D) classes are present (CONTROL OK).
- The 5-adic rules are specific to (48, 55, 25). They are proved above but not exercised by a plant; they are switched off in the control.

## Runs (`python3 -u pair_wheel.py run PMAX [k]`, scope mu = (p+q)/k)

| PMAX | k | pairs | excluded for all exponents | surviving (T,T,D) classes |
|---|---|---|---|---|
| 400 | 1 | 1081 | 214 | 73,052 |
| 400 | 2 | 1081 | 149 | 180,240 |
| 1000 | 1 | 9316 | 1769 | 852,741 |

The excluded pairs are listed in runs/*.txt. Among the exceptional primes:
- 67 is never excluded with any q <= 400.
- 73 is excluded with q = 181, 197, 263, 307, 373.
- 107 is excluded with q = 151, 157, 181, 193, 199, 251, 257, ...

## Not covered
- Surviving classes. They need a further sieve: forbidden primes r dividing h via I2 (r | h iff D sigma x sigma y == 25pq (mod r) when r does not divide 55M), or a reciprocal-sum bound on h as in the 137 certificate.
- mu < (p+q)/2.
- Pairs with p or q > 1000, except the residue lifts.

## Relation to the fifty-divisor filter (693ff66)
N = 165U already has the contributing blocks 5 (sigma 6) and 11 (sigma 12). x and y contribute whenever a, b >= 2, which is automatic for p, q <= 1000 in scope. So N has >= 4 contributing blocks, and the three-block bound of 216,769 does not apply to this scope.

## Stage 3 (pair_wheel3.py): extra local conditions on h and s = sigma(h)
Applied to the stage-1 survivors in the same scope (mu = p+q, a and b unbounded). All conditions are forced:
- **(R5)** If 5 | M, then V = 0 and 25 | D.
  - Why: 48pq·s = D + 55·P1·h gives s ≡ D/(48pq) (mod 5), and V + v5(s) = v5(sigma U) = 1.
  - Also I2 = 5(5pq + 11hM), so 5 | M forces v5(D) + V >= 2.
- **(R2)** h ≡ 17(xy)^-1 (mod 48). For each of the 24 lifts hL of h mod 1152 with 48 | D + 55·P1·hL:
  - s mod 24 = ((D + 55·P1·hL)/48)·(pq)^-1.
  - Require d(h) | s, by the sigma lemma reviewed in ../erdos470-review-posca.
  - If s is odd, h is a square. Then hL must be a square mod 1152, and h mod 5 must be 1 or 4 when 5 does not divide M. Here h mod 5 = ((D·sx·sy mod 25)/5)·(11M)^-1.

**Control** (`python3 pair_wheel3.py control`): the sigma and square predicates hold on 20000 random true (h, sigma h), and the identity 48pq·s = D + 55·P1·h and I2 hold on 3000 planted U. These predicates are specific to E=150, so no full planted E=150 solution can exist to test them on.

**Results:**

| PMAX | pairs | excluded by stage 1 | newly excluded by stage 3 | total excluded | classes left |
|---|---|---|---|---|---|
| 400 | 1081 | 214 | 440 | 654 | 13,337 |
| 1000 | 9316 | 1769 | 3641 | 5410 | 188,957 |

- The stage-3 test depends on p and q only mod 316800, so the residue lifts still apply. Spot-checked on 5 pairs.
- (67, 73) is now excluded in this scope.
