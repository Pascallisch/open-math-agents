# Checkpoint 38: exact excess six, deficient core times a fresh singleton and a fresh square

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## Equation
N = H·p·q², with H odd and deficient, and p ≠ q odd primes not dividing H. Both orientations are covered: p may be smaller or larger than q. With s = σ(H) and d = 2H − s:

σ(N) = 2N + 6 ⟺ (pd − s)q² − (p+1)s·q − ((p+1)s − 6) = 0,

which forces pd − s ≥ 1.

**Exact split.** If p < 2s/d + 2, solve the quadratic in q; it needs a square discriminant. Otherwise pd − s > pd/2 and p ≥ 3, which gives q < 8s/(3d) + 1. In that case enumerate q and set p = (s(q²+q+1) − 6)/(dq² − sq − s). Every solution is therefore found, with no bound on p or q beyond what the equation forces.

## Result
- mixed5e7.out: all 24,896,941 odd deficient cores H ≤ 5·10^7, with 96,321,630 candidate tests.
- mixed8e6.out: the same run to 8·10^6.
- Both runs find exactly six (H, p, q) triples, giving two numbers: 8925 = 3·5²·7·17 (square base 5) and 32445 = 3²·5·7·103 (square base 3).
- Both have 5 | N, so both are semiperfect by checkpoint 36. Both have 3 | N, so neither is in the coprime branch.

So no odd weird number has the form (odd deficient H ≤ 5·10^7)·p·q² with excess six and fresh p ≠ q. This includes the reverse mixed orientation of R254/R255 (smaller square, larger singleton) for these cores.

## Not claimed
Cores above 5·10^7, terminal heights other than (1, 2), and three or more fresh primes are not covered. There is no general forcing of 5 | N and no existence or nonexistence claim for 470(i).
