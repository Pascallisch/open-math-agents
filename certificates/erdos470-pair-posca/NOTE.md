# Two dominant prime powers in the E=150 witness equation (Posca, E470-P1)

Equation (director receipt d448b32): 48 sigma(U) = 55 U + 25, U odd, gcd(U,165)=1, the only primes
<= 150 allowed in U are 67, 73, 107, 137; any solution makes 165U odd weird. The saturated rank is 22
distinct primes (re-checked: the product of p/(p-1) over the 22 smallest allowed primes is the first to exceed 55/48).
Also U == 17 (mod 48).

## Construction / scope
U = x*y*h, x = p^a, y = q^b, p < q primes, gcd(h,pq) = 1, with BOTH prime powers comparably large
relative to the rest:  h <= lam*min(x, y)  (lam = 10^LDIG). No single prime power has to dominate
(the 137-dominance reduction of 6227f41 needs 137^e >= the whole cofactor; here 137^e may be far below q^b*h).

## Identity (exact; pair_dominant.py docstring)
s = sigma(h), M = p x + q y - 1, D = 48 s p q - 55 (p-1)(q-1) h:
    D x y = 48 s M + 25 (p-1)(q-1).
Unitary deficiency of h (48 s < 55 h, else the excess exceeds 25) and h <= lam*min(x,y) give
    0 < D < lam*55*(p+q) + 25 (p-1)(q-1)/(x y).
(1) forces 48M | D x y - 25 (p-1)(q-1): one residue class of D modulo 48M/gcd(xy,48M). Terminal inversion:
    s = (D x y - 25 (p-1)(q-1)) / (48 M),   h = (48 s p q - D) / (55 (p-1)(q-1)).
Survivors are then filtered (h odd, coprime to pq, no forbidden prime < 150, 48 s < 55 h, h >= product of the
20 smallest allowed primes other than p, q [rank 22]) and, if h <= 10^40, sigma(h) = s is checked by factoring.
A survivor that is not excluded is reported as UNRESOLVED (none occurred).

Since h >= ~10^44 by rank, x, y >= 10^44/lam: for p <= 1000 and lam <= 10^20 every covered case has a, b >= 8,
so all of it is genuinely mixed (not Team Existence's squarefree case).

## Positive control (terminal inversion)  `python3 pair_dominant.py control` -> runs/control.txt
Plants U = 3^7 7^5 715, 67^3 73^3 23707, 5^9 13^6 24871 (lam=1) and 67^2 73^2 23707 (lam=10, h > min(x,y)), with
A = 10^6, B = floor(A sigma(U)/U), C = A sigma(U) - B U. Each is recovered by candidates() and as SOLUTION through
the full search loop. CONTROL OK 4.

## Runs (all: 0 candidates, 0 solutions, 0 unresolved)
| command | p, q (allowed) | x, y range | lam | (x,y) tested |
|---|---|---|---|---|
| `search 400 200` (older lam=1 version; same logic) | <= 400 | [hmin, 10^200] | 1 | 4,675,440 |
| `search 400 200 20` | <= 400 | [hmin/10^20, 10^200] | 10^20 | 5,964,737 |
| `search 1000 120 20` | <= 1000 | [hmin/10^20, 10^120] | 10^20 | 12,175,336 |

## Not examined
- p or q above PMAX; x or y above 10^XDIG;
- h > lam*min(x,y) (one or no dominant prime power: covered only by 6227f41 for 137);
- three or more comparable dominant prime powers.

## Obstacle / outlook
D is confined to one residue class modulo 48M/g with M ~ x, so each (p,q,a,b) has expected survival about
lam*55(p+q)/M: the sieve kills everything but cannot by itself reach unbounded exponents. Extending to all
exponents needs a periodicity argument (as the 137 wheel: periods of p^a, q^b modulo 48*55 fixing D and the
congruence classes) plus a reciprocal-sum bound on h, which is the next step.
