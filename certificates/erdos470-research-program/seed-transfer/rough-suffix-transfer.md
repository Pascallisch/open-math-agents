# A rough suffix replaces the seed congruence

Retain the size, old-gap and center hypotheses of [the seed transfer theorem](../seed-transfer/seed-transfer-and-comparable-blocks.md), but now let $K=W/h$ be any odd integer. Put $B=(K-1)/2>1$. For an odd unitary completion $WV$, the only possible uncovered positive excess below $F$ is still $E=W-h$. If that value occurs, multiplicativity gives
$$
 (K-1)\sigma(V)-KV=(K-1)/2,qquad
 B(2\sigma(V)-1)=KV .
$$
Because $\gcd(B,K)=1$, it follows that $B\mid V$. Hence the low exception is impossible whenever even one prime factor of $B$ is absent from the suffix support. In particular it is impossible when all suffix prime bases exceed $B$. This covers seeds with $K\equiv3\pmod4$, for which the low exception can have 2-adic valuation one and cannot be disposed of by the old parity shortcut.

Under this suffix condition all the single-terminal and comparable grouping proofs apply. The normalized deficiency $D(M)/(2h)=KU-(K-1)\sigma(U)$ is odd without a mod-4 assumption, so the two-terminal reduction still gives $k=1$ or $3$, the latter already covered by comparable grouping. In the matched case $L=M/h$ is odd and the positive saturation numerator $L(P+Q-1)-PQ$ is even, though not necessarily a multiple of four. This suffices: the all-ratio $(3,2)$ truncation loss is less than $3/2$, and the fixed-axis even bounds are unchanged. No $(2,2)$ truncation is needed in the comparable branch, which folds at arbitrary powers. All five lopsided inverse tests continue to apply with their geometric and gap hypotheses. The optional inverse mod-4 sieve from the $K\equiv1\pmod4$ case is not transferred. The exact identity $\nu_2(E)=1$ itself still holds because $\sigma(W)$ is divisible by four.

For clarity, without either the seed parity exclusion or a suitable suffix certificate, the formula proves a necessary condition on the single possible low exception, not that this exception is absent. It may be investigated as an exact excess equation rather than removed by bounding other gaps.

## New actual control

Team Existence's disjoint search through two million found precisely one $K\equiv3\pmod4$ seed satisfying all the prefilters and old-gap conditions: $W=84825=3^2\cdot5^2\cdot13\cdot29$, $h=195$, $K=435$, $D(W)=390$, $s(W)=84435$, proper-sum radius $g=12$ and maximum spacing two. Proper-sum holes in the lower half are precisely $2,7,11$, with their reflections above. Here $B=217=7\cdot31$ and $W-h=84630$ indeed has 2-adic valuation one. Thus the new suffix test applies to a real seed that the earlier mod-4 seed test misses if the later support avoids 7 or 31. This is a seed, not an actual recovered extension or an odd weird witness.

The director derived the divisibility substitution and even-numerator check. Team Nonexistence independently audited them. Team Existence supplied the exact disjoint control search and its subset-sum checks.
