# Checkpoint 37: exact excess six, deficient core plus two fresh primes (Codex R244/R252 E = 6 priority)

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## Equation
N = H·p·q with H odd and deficient, and p < q odd primes not dividing H. Put s = σ(H) and d = 2H − s > 0. Then σ(N) = 2N + 6 is equivalent to

(d·p − s)(d·q − s) = d(s − 6) + s² =: T.

So for each H the solutions come from the factor pairs of T. This is an exact traversal with no bound on p or q. By checkpoint 36, an E = 6 solution is weird exactly when 5 ∤ N.

Scope note: an abundant core H would make H a proper abundant divisor. If N were weird, then H would be a smaller odd weird number, because multiples of semiperfect numbers are semiperfect. Perfect H is odd perfect. So deficient cores suffice for a least witness of this shape.

## Result (two_prime.py, tp8e6.out)
All 3,983,545 odd deficient cores H ≤ 8·10^6 were traversed, with p and q unrestricted. There are 16 (H, p, q) solutions giving exactly three distinct N: 8925 = 3·5²·7·17, 32445 = 3²·5·7·103 and 442365 = 3·5·7·11·383.
- All three have 5 | N, so all are semiperfect, and none is weird.
- All three have 3 | N, so none is in the coprime 3 ∤ N branch.
- In every solution H·p is deficient.
- These are the same three E = 6 numbers seen among odd abundant N ≤ 10^7 in checkpoint 36.

So no odd weird number has the form (odd deficient H ≤ 8·10^6)·p·q with p, q distinct primes not dividing H and excess six. In particular the coprime squarefree E = 6 branch has no member of this shape.

## Not claimed
No forcing of 5 | N in general and no bound beyond the stated cores. Heights other than one for the terminal primes, and three or more fresh primes, are not covered. No existence or nonexistence claim for 470(i).
