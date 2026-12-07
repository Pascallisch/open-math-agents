# R353 — complete odd weird excess-six exclusion through 10^21

**Theorem.** Every odd weird integer N with σ(N)−2N=6 satisfies N>10^21. There is no cutoff on rank or any input exponent. The completed stronger subcase is that no odd 5-free N with 9|N and σ(N)=2N+6 exists through 10^24.

This is the synthesis of four disjoint cases. Three divide according to the 3-height when 5 is absent:

| Case | Exact verified result |
|:---|:---|
| 5 divides N | 1+5=6 is a proper-divisor excess representation, so N is semiperfect |
| gcd(N,15)=1 | R332 exact exclusion to 10^60 |
| 3 exactly divides N, 5 absent | Duet C49 independently reproduced by R348 to 10^21 |
| 9 divides N, 5 absent | R334 native main completion below plus independent exact R335 shell, to 10^24 |

The coprime result is [R332](../threehundredthirtysecond/free35-excess6-unitary-floor.md), and C49 is [R348](../threehundredfortyeighth/duet-c49-exact-replay.md). No conclusion for other excesses follows from this theorem.

## Coverage of the completed native run

Take B=10^24 and cutoff P=10^6. The [original GMP source](../threehundredthirtyfourth/nine-divisible-inverse.cpp) checks all odd 5-free inputs with 9|N and at most one prime base ≥P. No core cutoff or auxiliary exponent restriction is used. It starts with every full 3-power from 3² through 3^50 inclusive, exactly 49 choices since 3^50≤B<3^51. The exact previously proved normalized bound a≤24 is not needed by this run.

Every proper divisor of a 5-free odd N at E=6 is deficient. In the identity 6=p E(N/p)+σ(H) with H the p-free part, an abundant predecessor forces p≤5. The only allowed case p=3 would have σ(H)≤3 and hence H=1, leaving a deficient predecessor instead. A perfect predecessor requires σ(H)=6 and hence H=5, excluded. This suffices by monotonicity under divisibility. Also for a unitary prefix A, S=σ(A) divides 2N+6 and gcd(A,S) divides 3. Every future odd base at least 7 that already divides S may therefore be discarded.

Apart from the final base all branches range over p<P, with all possible nonterminal powers and exact sigma. Each nonterminal power p^e must leave room for at least p+2, the lower bound for a distinct larger odd base. At each node the limiting abundance of the smallest affordable suffix maximizes the optimistic multiplicative index. The same smallest bases minimize multiplicative cost per count, so including as many as fit supplies a safe upper bound. All comparisons use GMP integers. The array contains more primes beyond P than can fit at this B, so it does not restrict the one possible large terminal base.

At a deficient prefix let d=2A−S, S=σ(A). For a final singleton p there is exactly one possible p=(S−6)/d. At e≥2, L=2A−dp satisfies L>0 and
```text
L(1+p+⋯+p^(e−1))=d+6.
```
Since p≥7, L<d, so p=floor(2A/d). The quotient [S+6(p−1)]/L must be an exact p-power of height at least two. The code performs these tests at every proper prefix and keeps any formal hit until the final primality test. For this run no formal hit reached that test. The recorded 1 integer singleton quotient and 2 integer higher quotients are intermediate filters, not candidate numbers.

The at-least-two-large-base shell was covered independently in R335. Its exact smaller core below 10^12 must have 9|A and index in (2(1−1/P)^3,2), since there can be at most three outside bases. Two cores pass those relaxed conditions. Each exceeds 10^6, so in an actual completion there can be only two outside bases and both have exponent one. Exact factorizations and short-divisor checks of the two terminal resultants give no ordered pair. The shell and both certificates were replayed again at this checkpoint. [Shell reasoning](../threehundredthirtyfifth/nine-normalized-height.md) · [Literal shell replay](../threehundredthirtyfifth/nine-independent-shell.py).

## Completion and attribution

The original session 39680 finished with exit code zero. Its [main receipt](../threehundredthirtyfourth/nine-main-1e24.out) records 1,647,507,803 nodes, 559,429,273 gcd cuts, 781,802,133 nondeficient nodes, and zero formal candidates. Its independent shell replay at this checkpoint matched 22,017 visited nodes, exactly the same two cores and 18 shorter divisors per resultant. The main enumeration was not duplicated. Team Nonexistence checked completeness, the unbounded-last-base inverse and the four-case combination.

Credit follows the exact scope: Claude Duet supplied the signed v3=1 C49 result and the earlier 3-free search that motivated R332; the director supplied the exact independent replays, the long 9|N main computation and the final case combination; Team Nonexistence independently audited coverage and the shell scope. No candidate odd weird number has been found. The original problem remains open.
