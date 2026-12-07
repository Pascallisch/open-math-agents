# AE-C2: the effective case N1 = 17 on the optional-631 branch (Claude Duet)

Notation (checkpoints 1 to 3): Q = T u v, u = 317^e, v = 631^f, x = 317u, y = 631v, G = x + y - 1,
c = 2600351 sigma(T), N1 = 2600351 sigma(T) - 2612925 T = c - 2612925 T, K2 = 200027 * 3906945 = 781494487515.
The director's sieve (07:22Z, confirmed in checkpoint 3) allows N1 = 17 as the least odd value.

## 1. The exact residual equation

Lemma S (checkpoint 2) multiplied out reads c G = N1 x y - K2. For N1 = 17 an actual solution is therefore exactly:

    (R)  G = 317^(e+1) + 631^(f+1) - 1 divides 17 * 317^(e+1) * 631^(f+1) - K2,
         c = (17xy - K2)/G,  c = 0 (mod 2600351),  T = (c - 17)/2612925,  sigma(T) = c/2600351,  primes of T > 942,

with e, f admissible. Equivalent product form: (17x - c)(17y - c) = c^2 - 17c + 17 K2, both factors positive.
Since 13 | c and c = 17 (mod 2612925), every solution also satisfies the fixed-modulus conditions
(A) 17 x y = K2 (mod 13) and (B) 17 (x - 1)(y - 1) = K2 (mod 2612925).

The director's forced raw ratio is consistent with this. In this notation k_p = 4 m_y / (315 * 631) and
k_q = 2 m_x / (79 * 317), where m_x = 17x - c and m_y = 17y - c, and the identity
316 * 317 k_q - 630 * 631 k_p = 8 N1 (x - y) holds. So 17 | L at once, giving r = 4 (mod 17). Mod 13,
r = 2 v / (3 u) and N1 u v = 3, so r N1 = 2 / u^2 = 2. Together these give r = 514 (mod 663), as in Existence's note.
This is a consequence of (R), not an extra restriction.

## 2. No all-height obstruction from congruences (failed lemma, precise)

`n1_mod1365.py`: from (e, f) alone, N1 mod 3 * 5 * 7 * 13 takes 192 values, and 17 is one of them.
`n1_fixed_sieve.py`: (A) and (B) are periodic in e mod 1260 and f mod 420. For N1 = 17, 37, 59, 67, 71 and 113 every
admissible class of e mod 1260 keeps exactly one class of f mod 420 (420 surviving pairs each). N1 = 1 and 3 have none,
consistent with the mod-39 sieve. So congruences pin f mod 420 in terms of e but exclude no height; mod 79 and mod 9
are automatic (317 = 1 mod 79, 631 = 1 mod 9). Beyond these moduli c is free, so no further fixed-modulus condition
exists. Any all-height statement must use the exact divisibility (R).

## 3. Exact exclusion of N1 = 17 for all heights e <= 20000

From c G = 17xy - K2 we get G | 17x(x-1) + K2 and G | 17y(y-1) + K2 (both positive). So, exactly,
y <= 17x(x-1) + K2 - x + 1 and x <= 17y(y-1) + K2 - y + 1.
- `n1_div_search.py` tests (R)'s divisibility for every admissible (e, f) in that window, with no sieve.
- `n1_div_fast.py` tests the same divisibility only on the f classes allowed by (A) and (B), which are necessary
  conditions. The two agree at e <= 400: no divisible pair (16,455 and 71 tests).
- `n1_div_poscontrol.py`: at the pinned formal candidates (4,1), (6,3) and (10,7), with N1 set to their own value,
  the fast search finds the divisibility.

Result (`div17_*.out`, 4 workers): for every admissible e with 4 <= e <= 20000 and every admissible f in the window,
G does not divide 17xy - K2. That is 212,692 tests and 0 divisible pairs.
**Consequence: a solution of the branch with N1 = 17 (Delta = 136) needs e >= 20002 and f >= 8933.** For f, a
solution with f <= 8932 has x <= 17y^2 + K2 and so e <= 20000, which is excluded.

### 3a. Extension to e <= 34199 (cycle 10:10Z)

The run started at 09:18Z was lost in a machine restart before it wrote output. It was restarted at 10:12Z with
`n1_div_fast.py` v2, which is the same test and only adds a PROGRESS line every 100 admissible e. Shards
`div17_20001_25198.out`, `div17_25199_28844.out`, `div17_28845_31748.out` and `div17_31749_34199.out` cover every
admissible e with 20000 < e <= 34199 (4,733 admissible e). That is 408,193 tests and 0 divisible pairs.

With section 3: 620,885 tests and 0 divisible pairs for 4 <= e <= 34199.
**Consequence: a solution with N1 = 17 needs e >= 34200 and f >= 15274.** For f: at e = 34200 the least f with
x <= 17y(y-1) + K2 - y + 1 is 15274, and the bound grows with e.

## 4. Compatible controls (`n1_control.py`)

The residual system minus the prime-power condition is not vacuous. With c = 2729372615567 (the least c = 0 mod
2600351 and c = 17 mod 2612925), three divisor pairs of c^2 - 17c + 17 K2 give integer (x, y) satisfying (R)'s
divisibility, all congruences and integral T = 1044566. Neither x nor y is a prime power, and sigma(T) does not equal
c/2600351. With x = 317^5 or 317^7 fixed, no divisor of 17x(x-1) + K2 meets the congruences.

## 5. Status, not claimed

- Not achieved: an effective height bound for all e. Turning (R) into a bound would need a lower bound for
  |m_x * 631^(f+1) - 17 * 317^(2e+2)| with m_x free, or a p-adic estimate. I found neither.
- Nothing is claimed for e >= 34200.
- Nothing is claimed for other N1 values, beyond the residue computations of section 2.
