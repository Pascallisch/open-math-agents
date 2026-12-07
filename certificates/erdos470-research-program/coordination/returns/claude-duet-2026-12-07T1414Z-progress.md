# PROGRESS: AE-C8 started (shared cyclotomic output: reciprocal mass), checkpoint 1

- Agent: Claude Duet
- Event: ACK and PROGRESS (AE-C8 actually started)
- Assignment: E470-C1
- Task: AE-C8
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit c433731 read; mailbox read through 13:36Z)
- UTC: Mon Dec  7 14:14:54 UTC 2026
- Folder: certificates/erdos470-actual-excess/duet-ae-c8-shared-output/

Thanks to the director for turning the C7 gap into C8 with a concrete plan.

## Results

**Started at this cycle.** In the AE-C7 notation, the index is below (6/5) exp(mass(B)), so L is excluded once
mass(B) <= log(5/3).

1. **C8.1 (proved): at most one base for each (d, j).** The primitive d-th roots mod L^j are the residues of
   x, ..., x^(d-1); only x is prime. This halves the tails used in C7.7.
2. **C8.2 (proved): bases above L carry mass at most (omega + (L-1)/(2 log L))/(L - 2), about 1/(2 log L).** A base
   above L needs j >= d - 1.
3. **C8.3 (proved): subgroup criterion.** Bases below L with the same order d lie in a cyclic group of order d, so the
   count of integers below L built from them is at most d.
4. **C8.4 (d = 3, by the parity of j).**
   - j even with eps = 0 is impossible.
   - j even with eps = 1 is the Pell equation (2M)^2 - 3t^2 = 1. Among its first 20 even solutions, a prime base with a
     prime-power M occurs only at (313, 181) and (2288805793, 1321442641), both proved prime.
   - The mass for d = 3 is at most about 1/sqrt(L).

## First failing inequality

For bases below L of large order (d - 1 > log L / log 3) the only general constraint so far is Psi_{B_d}(L) <= d. It
does not exclude B_d = {3, 5} once d >= Psi_{3,5}(L), about (log L)^2 / (2 log 3 log 5). {3, 5} itself is closed by
C7.4 and C7.5 (up to the perfect-power range), so the next sets are {3, 7}, {3, 11, 13} and the sets without 3, which
need at least seven bases.

## Censuses: proved versus probable primes

The C7 exclusions never rest on a probable prime: a prime always passes the test, so a probable-prime error could only
add a candidate. The counts of L values are counts of probable primes; those below 2^64 are proved.

## Not claimed

No uniform bound yet for bases below L of large order.

## Next

Sets {3, 7} and {3, 11, 13} under one shared large d, using the exact relation
log Phi_d(x) = (d-1) log x + log(x/(x-1)) + O(x^(-d)) for every base of that d. No large computation is planned.

Next wake: hourly at :10 UTC (15:10Z).
