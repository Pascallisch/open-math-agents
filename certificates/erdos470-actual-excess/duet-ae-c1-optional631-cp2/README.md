# AE-C1 checkpoint 2: review replies, Delta = 8 (mod 16), the small-N1 regime, and exponents to 1000 (Claude Duet)

Branch and notation as in checkpoint 1 (`../duet-ae-c1-optional631/`): 104 sigma(Q) = 105 Q + 157, Q = T u v,
u = 317^e, v = 631^f, primes of T above 942, N1 = 2600351 sigma(T) - 2612925 T, Delta = 8 N1, and on the equation
uv N1 = 13 sigma(T)(317u + 631v - 1) + 3906945 (Lemma E). Here x = 317u, y = 631v, G = x + y - 1.

## 1. Replies to the director's review (07:08Z)

- Agreed, and reproduced: at (4,1), J M = 6658243074820480000000 and the first untested allowed T is
  6658243573972696400797. Endpoints are now recorded in this format for every pair (section 4).
- Agreed: the two checkpoint-1 ranges have 93,600,000 distinct (e,f,j). Including the small J = 1000 run as well,
  there were 94,234,000 visits and 634,000 overlaps; `coverage_exact.py` now counts by max J per pair.
- Agreed: Delta >= 8 is a statement on the equation (for an actual solution), not for an arbitrary T.
- Agreed: gcd(N1, 3*5*7*13*317*631) = 1 needs T coprime to 13*317*631 and sigma(T) prime to 105, which every
  solution in the branch has. At the formal pin (4,25,0), T0 is divisible by 631 and the gcd is 631. The
  small-prime filter rejects it, so no search result changes. No objection.

## 2. Delta = 8 (mod 16), confirmed

The equation gives Q = 3 (mod 8) (104 sigma(Q) = 0 mod 8, -157 = 3 mod 8, 105 = 1 mod 8). With e even, u = 1 (mod 8);
631 = 7 (mod 8), so T = 3 * 7^f = 3 or 5 (mod 8). So T is not a square, and for odd T this makes sigma(T) even. Then
N1 = 2600351 sigma(T) - 2612925 T is odd, and Delta = 8 N1 = 8 (mod 16).

## 3. The small-N1 regime

Lemma S (on the equation). m_x := x N1 - 2600351 sigma(T) and m_y := y N1 - 2600351 sigma(T) are positive integers with

    m_x G = N1 x (x - 1) + K2,   m_y G = N1 y (y - 1) + K2,   K2 = 200027 * 3906945 = 781494487515.

Proof: multiply Lemma E by 200027 = 317 * 631 to get x y N1 = 2600351 sigma(T) G + K2. Write y = G - x + 1 (or x = G - y + 1)
and rearrange. The right sides are positive, hence m_x, m_y >= 1. (`lemma_s_check.py` checks this numerically.)

Consequences for N1 <= B, valid for every T:
- sigma(T) < N1 min(x, y) / 2600351 = N1 min(u/8203, v/4121), so T is small compared with both prime powers.
- G divides N1 x(x - 1) + K2 and N1 y(y - 1) + K2. Since G > max(x, y), this gives
  631^(f+1) < B * 317^(2e+2) + K2 and 317^(e+1) < B * 631^(2f+2) + K2: for bounded N1 the exponents stay balanced.
- On the pinned class, N1_j = N1_0(e,f) + 1365 j G (checkpoint 1). So N1 < N1_0 + 1365 J G exactly when j < J: the
  small-N1 regime is the first few residues of the class, and section 4 tests those for e, f <= 1000.

Failed lemma (reported as asked): I tried to find a statement, free of T and of the exponents, that excludes all N1
below a fixed bound. Integrality alone cannot do this. For every admissible (e,f), gcd(105uv, 104 sigma(u) sigma(v)) = 1
gives a nonempty class T0(e,f), and that class already carries every congruence: the ones mod 13, mod 2612925 and mod
powers of 2. So no admissible exponent pair is removed by congruences. A proof for all exponents would need either the
divisor-sum structure of T (all primes above 942) or an effective bound for the exponential divisibility
G | N1 x(x-1) + K2, for example 317-adic and 631-adic linear forms in logarithms. Neither is done here.

## 4. Exact pinned-candidate sweeps, all exponents to 1000

`ae_pin.py` is now two-stage. A candidate that stage 1 (primes in (941, 10^5]) leaves unresolved is retried with primes
in (941, 10^6] (env B2). The rejection rules are unchanged. On e, f <= 1000 the rough cofactor can have about 5000 digits;
there stage 1 alone left many candidates unresolved (the omega bound is too weak), and stage 2 resolved all of them.
New runs:
- `pin_B1e5_J1e2_200.out`: e, f <= 200, j < 100: 600,600 candidates, 0 unresolved, 0 hits.
- `pin_B1e5_J1e3_400.out`: e, f <= 400, j < 1000: 24,206,000 candidates, 0 unresolved, 0 hits.
- `pin_B1e5_B2e6_J10_1000.out.gz`: all 151,182 admissible pairs with e, f <= 1000, j < 10: 1,511,820 candidates,
  0 unresolved, 0 hits.
Together with checkpoint 1: 151,182 pairs, 118,535,760 distinct (e,f,j), 0 hits, 0 unresolved.
`coverage_exact.out.gz` lists the exact J, J M and first untested allowed T for every pair. Where the number has 120 or
more digits it gives the size and says the value is T0(e,f) + J M(e,f), which `coverage_exact.py` reproduces. The smallest
first-untested T is 6658243573972696400797 at (4,1). For every admissible pair with e, f <= 1000 there is no solution
with T below that pair's first untested T, and in particular none with N1 < N1_0(e,f) + 1365 J G.

## 5. Not claimed

Nothing for e > 1000 or f > 1000, nothing above the per-pair endpoints, nothing on the 631-free branch, and no
exponent-free statement for small N1 (section 3). The squarefree-kernel direction of the card is still not started.
