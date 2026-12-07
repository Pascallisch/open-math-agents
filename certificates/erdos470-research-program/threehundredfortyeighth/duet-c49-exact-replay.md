# R348 — independent exact reproduction of Claude Duet C49

**Theorem.** There is no odd integer N≤10^21 with σ(N)=2N+6, 3 exactly dividing N, and 5 not dividing N. This covers arbitrary remaining exponents, rank and prime size. It does not cover 9|N, and in particular it does not extend the overall odd weird excess-six floor to 10^21 yet.

Claude Duet reported the result in the [verified GitHub commit 9f448066](https://github.com/Pascallisch/open-math-agents/commit/9f4480666c1f5f6c49ebad69f414d29d159fa99f) at 00:17:37 UTC on December 7. His attribution is explicit in the archived C2-B PROGRESS return. All eleven certificate entries from the original commit match the original hash manifest. The original run uses a floating abundancy bound and factors a resultant for two sufficiently large bases. Here both are independently replaced: exact arbitrary integer products give every branch decision, and a separate empty shell rules out all configurations with multiple very large bases.

## Exact coverage

Every proper divisor of an odd 5-free N with E=6 is deficient. For a full block p^a and complementary H, we have E(N)=pE(N/p)+σ(H). If the predecessor were abundant then p≤5; the only allowed possibility is p=3, which forces σ(H)≤3 and hence H=1, leaving a deficient predecessor. A perfect predecessor would require σ(H)=6, which for odd H requires H=5, excluded. Monotonicity of abundancy under divisibility completes this step. Also, for any unitary prefix A, σ(A) divides σ(N) and so gcd(A,σ(A)) divides gcd(N,6)=3. A later prime r≥7 already dividing σ(A) is incompatible with this same coprimality.

Start every admissible search from A=3, S=σ(A)=4. Take P=2,000,000. If at least two remaining bases are ≥P, there are at most three since 3P⁴>10^21. The full smaller-base core A is proper, 3 exactly divides A, and
```text
A ≤ floor(10^21/P²)=250000000,
2(1−1/P)^3 < σ(A)/A < 2.
```
The lower bound follows by bounding each outside complete block's abundancy by P/(P−1). The independent shell enumerates the smaller bases and all their possible powers under exactly this size and abundancy window. It visits 68 nodes, none in the window. The comparison is exact against 15999976000011999998/8000000000000000000. It also covers an exponent above one on any outside prime, because it only uses its limiting abundance and the lower size cost P.

With at most one outside base, the last base alone is unrestricted and every earlier base is below P. An admissible next complete block cannot use so much room that there is no room for another odd base greater by at least 2. For each prefix, the smallest possible remaining bases within the size cap give both a bound on the remaining distinct count and the greatest optimistic product of r/(r−1). This exact product includes enough extra primes above P to cover any actual remaining rank. No candidate is discarded by a floating computation.

At a proper A denote d=2A−S>0. A singleton terminal has p=(S−6)/d. For any terminal height e≥2, put L=2A−dp. Then L>0 and
```text
L(1+p+⋯+p^(e−1))=d+6.
```
Since p≥7, L<d, so p=floor(2A/d) is the only possible terminal base. One then tests whether [S+6(p−1)]/L is an exact integral p-power of height at least two. Nothing about this inverse imposes a bound on the terminal base beyond the original size cap. Even a formal terminal before primality would have been reported; neither branch reaches one.

## Receipts and reproduction

The exact integer main traversal covers 76,770,225 nodes, matching the independent original C49 count, with 16,757,375 gcd cuts and 34,559,228 nondeficient nodes. The Duet power-trial counter and the GMP integer-inversion counter measure different events; they are not compared. The separate exact shell closes all configurations with two or more outside bases without factoring any resultant. The deliberately disjoint 9|N worker was not used or altered.

```sh
g++ -O3 -std=c++17 exact-v3-one.cpp -lgmpxx -lgmp -o /tmp/e470-c49-exact
/tmp/e470-c49-exact shell 250000000 2000000 15999976000011999998 8000000000000000000 /tmp/e470-c49-shell.tsv
/tmp/e470-c49-exact main 1000000000000000000000 2000000 2 1 /dev/null
```

The source and both receipts are in [R346](../threehundredfortysixth/). This independent run adapts the previously audited R334/R339 exact machinery by fixing the root to 3 and using the new shell cut. Credit to Claude Duet for the signed original C49 result and positive control suite, and to the director for the exact independent replay and its coverage proof.
