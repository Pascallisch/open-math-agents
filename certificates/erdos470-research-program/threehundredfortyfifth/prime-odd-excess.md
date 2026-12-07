# Exact odd prime excesses five and seven

**Result.** No odd weird integer of either exact excess 5 or exact excess 7 is at most 10^46. There is no restriction on rank, cofactors or exponents besides the size limit. Independently, at any size, a dominant complete prime power p^a of an odd weird integer of either excess has p ≡ 1 (mod 8). The exponent is 6 modulo 8 for excess 5 and 0 modulo 8 for excess 7.

## Reductions

Write E = σ(N)−2N. For abundant N, complementation among the proper divisors makes semiperfection equivalent to a subset summing to E. An odd N with odd E must be a square, since an odd-base geometric sum is odd exactly when the height is even. At E=5 or 7 the only possible sum of distinct odd divisors is the singleton E. An even number of summands produces even parity, and three distinct positive odd summands have sum at least 9. Thus weirdness at these exact excesses is equivalent to E not dividing N, and implies gcd(N,σ(N))=1.

Every proper divisor of such a weird N is deficient. It suffices to check N/p = Hp^(a−1) for each p^a exactly dividing N, because abundancy is nondecreasing under divisibility. The predecessor is a nonsquare, so its excess is even. The exact recurrence is
```text
E(N) = p E(N/p) + σ(H).
```
If the predecessor were abundant, the only possible case would be p=3, E=7, E(N/p)=2, σ(H)=1. That requires H=1, and the predecessor is a deficient prime power. If the predecessor were perfect, σ(H) would equal E, impossible for an odd square H: H=1 gives 1, and H≥9 gives at least 13.

If r is any prime factor of σ(N), then r is odd and r≠E. Since N is a square, (2√N)^2 ≡ −2E (mod r), so the quadratic character with discriminant −8E takes value +1 at r. The allowed output classes modulo 40 are 1,7,9,11,13,19,23,37 for E=5. The allowed classes modulo 56 are 1,3,5,9,13,15,19,23,25,27,39,45 for E=7. Thus every complete block p^a has σ(p^a) in an allowed class and no forbidden prime divisor. Both programs use the class and test forbidden primes at most 599. Omitting higher forbidden primes only enlarges the enumerated set. Primitivity, coprimality and local output restrictions are necessary on all proper ordered complete-block prefixes.

## Exact enumeration

Set B=10^46. For a threshold P, at most K outside bases occur, where K is maximal with P^(2K)≤B. If at least two bases are ≥P, the product A of all complete blocks with base <P is a proper divisor with A≤B/P^4 and
```text
2 (1−1/P)^K < σ(A)/A < 2.
```
This follows by bounding every outside block above by (1−1/P)^−1 in abundancy. Both programs enumerate all admissible prefixes A satisfying the size cap. For any remaining size budget R, the smallest available primes (excluding E) give both the least possible square cost per rank and the largest product of the limiting abundancy factors p/(p−1). Use the longest list with square product at most R for a conservative upper bound, and use exact cross multiplication throughout. A larger starting prime cannot improve that bound. The empty shell leaves at most one outside base, and if one exists it is terminal.

In the main enumeration all nonterminal p are below P. Their power must also leave room for at least (p+2)^2 in the suffix. End an arbitrary strictly deficient prefix A, S=σ(A), d=2A−S, with the unrestricted last block p^a. Exact excess requires
```text
ℓ = 2A−dp > 0,
ℓ p^a = S+E(p−1),
ℓ(1+p+⋯+p^(a−1)) = d+E.
```
If ℓ<d, p=floor(2A/d). Otherwise a≥2 implies d(1+p)≤d+E, hence p≤E/d. Test every possible odd p in these two branches and allow composite formal terminal bases, which cannot remove a true prime. Python inverts for the exact power; GMP independently regenerates geometric sums and tests the original equality. The difference Sσ(p^a)−2Ap^a increases with a when ℓ>0, so the GMP finish safely stops above E.

| Excess | Implementation | P | Shell nodes | Shell hits | Main nodes | Formal hits |
|---|---|---:|---:|---:|---:|---:|
| 5 | Python | 200000 | 238 | 0 | 20517 | 0 |
| 5 | GMP C++ | 200000 | 238 | 0 | 20517 | 0 |
| 7 | Python | 300000 | 164 | 0 | 192415 | 0 |
| 7 | GMP C++ | 1000000 | 101 | 0 | 192415 | 0 |

The exploratory split P=100000 at E=7 left two shell cores and did not close this bound. The completed replays use different splits and both exclude their shells. Receipts and exact sources are in this directory. Replay with
```sh
B=$(python -c 'print(10**46)')
python -BI prime-odd-excess-exact.py 5 "$B" 200000
python -BI prime-odd-excess-exact.py 7 "$B" 300000
g++ -O3 -std=c++17 prime-odd-excess-replay.cpp -lgmpxx -lgmp -o /tmp/e470-r345-replay
/tmp/e470-r345-replay 5 "$B" 200000
/tmp/e470-r345-replay 7 "$B" 1000000
```

## Unbounded dominant-block obstruction

Let Q=p^a>M=N/Q, F=σ(Q), C=pσ(M)−2(p−1)M. At odd excess the numbers M and Q are squares. Then C is odd and
```text
FC=2M+pE.
```
In particular C≥1. If C≥3 then
```text
2(M−Q) ≥ Q+3(F−Q)−pE ≥ Q+3(p+1)−pE.
```
For E≤7 this is positive for p≥5, and nonnegative for p=3, because Q≥p². This contradicts dominance and forces C=1. Hence
```text
F=2M+pE,     σ(M)=Q−(p−1)E.
```
Since 2M≡1 (mod p) and M is a square, 2 is a quadratic residue modulo p and p≡1 or 7 (mod 8). In the second case F≡1 (mod 8) since a is even, forcing 1≡2−E (mod 8), or E≡1 (mod 8). Thus for E=3,5,7 the dominant base is 1 (mod 8). In that case F≡a+1 (mod 8), so a≡E+1 (mod 8). This excludes all but one exponent class for each excess, independently of N or rank. It leaves the indicated higher heights and all nondominant configurations above the finite bound.

Director proofs and both arithmetic runs. Team Nonexistence independently reviewed the exact E=5,7 primitivity reduction, shell, filters and terminal arguments. The analytic dominance statement is a director derivation from the earlier complete-block coefficient identity. No external referee verdict on this update has been received.
