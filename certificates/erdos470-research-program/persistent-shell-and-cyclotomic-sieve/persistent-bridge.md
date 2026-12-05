# Preserving the low-excess cutoff across successive dense shells

Write \(s(n)=\sigma(n)-n\). For a unitary factorization \(X=M B\), let \(C\) be the coin set consisting of a proper divisor of \(M\) times any divisor of \(B\). The total weight is \(W=\sigma(B)s(M)\). Suppose its subset sums contain \([g,W-g]\), with \(1\le g\) and \(W\ge2g\). Every ensuing number is odd and retains whole prime-power blocks.

The earlier bridge joined these sums to a second shell's centered interval. The results here allow auxiliary coins to start that bridge and preserve the original \(g\) once it reaches a later shell. In particular, the cutoff does not grow with the number of successful extensions.

## Boosting the starting interval

Let \(M_2\) consist of all complete prime-power blocks at a later scale \([Z,2Z)\), with \(Z\ge10\), on \(m\) distinct prime bases \(q_i\). Let \(B_2\) contain the complete blocks with bases below \(Z\), including the full earlier factor \(X\). Append any distinct divisors of \(B_2\) outside \(C\), in an order such that each is at most the current interval width plus one. This increases the upper endpoint by their sum while keeping the lower endpoint \(g\). Write \(L'\) for the new width plus one.

For example, Team Nonexistence found an all-exponent boost from unused old coins. Let \(\Delta_B\) be the maximum subset-sum spacing of the proper divisors of \(B\), or zero for the singleton sum set when \(B=1\). If \(M\Delta_B\le W-2g+1\), append the row \(M d\) for all proper \(d\mid B\). This yields the full proper-\(X\) interval \([g,s(X)-g]\), increasing the available width by \(M s(B)\). A sufficient condition when \(B>1\) is \(s(M)\ge2g-1\) and \(P^-(B)s(M)\ge M\), with \(P^-\) the least prime divisor. Indeed \(\Delta_B\le B/P^-(B)\), since maximum subset-sum spacing is at most the largest coin. Then \(W-M\Delta_B\ge s(B)s(M)\ge2g-1\). Additional divisors from intervening prime blocks can also serve as boost coins, provided they pass the width test.

The relaxed sufficient conditions for the mixed rows are
\[
   \min_i q_i\le L',\qquad
   m\ge2(g+1),\qquad
   (W-1)m\ge4Z(g+1).
\]
Start with the smallest raw shell prime and then all other raw shell primes. The first joins and leaves width plus one at least \(2Z\). Next use the rows \(q_i(C\setminus\{1\})\), whose gaps are at most \(2Z(g+1)\), while the raw primes provide width at least \(mZ\). Then use \(q_i q_j(C\setminus\{1\})\) for \(i<j\). After all first rows the width is at least \((W-1)mZ\), so the new gaps at most \(4Z^2(g+1)\) fit. The \(\binom m2\) pair rows add at least \((W-1)\binom m2 Z^2\) to the upper endpoint. This exceeds \(5Z^3\) under the dense-shell hypothesis \(m\ge100 Z^{3/4}\) because \(W-1\ge1\) and \(\binom m2\ge m^2/4\). Density also makes the displayed pair condition automatic for \(Z\le(25(W-1)/(g+1))^4\). The separate first-prime and \(m\) conditions still apply.

## The cutoff persists

All bridge coins lie in the single set \(C_2=\{d e:\ d\mid M_2,\ d<M_2,\ e\mid B_2\}\). Each has shell component \(1,q_i\), or \(q_iq_j\), which is proper since \(m\ge4\). Coprimality and omitting the duplicate \(1\) from the first rows ensure that all coins used in each bridge representation are distinct. The one-set containment is what permits the next complementation step.

If the shell meets the density hypothesis, the standard fold over \(B_2\) gives \([g_2,W_2-g_2]\) inside \(P(C_2)\), where \(g_2=5Z^3\), \(W_2=\sigma(B_2)s(M_2)\). Assume \(g_2\ge g\); the first application has \(g=5Y^3\) at a scale \(Y<Z\). Join this with the bridge's \([g,g_2]\) within the same coin set. Reflection around \(W_2/2\) gives \([g_2,W_2-g]\) from \([g,W_2-g_2]\). The two intervals join, yielding
\[
                  [g,W_2-g]\ \subseteq P(C_2).
\]
Thus the argument can be repeated along arbitrarily many nested shells whenever its stated hypotheses hold. No disjointness between certificates for different target values is required.

If the last shell is terminal, \(N=B_kM_k\) is strictly primitive abundant, and \(M_k\ge g\), then \(E(N)\le W_k-g\), using the deficiency of \(B_k\). Every \(E(N)\ge g\) is therefore represented. Since \(X\) was unitary, \(h=\gcd(2X,\sigma(X))\) divides \(E(N)\). When \(h\ge g\), or when every positive multiple of \(h\) below \(g\) was covered initially, this excludes weirdness in the whole chain. Whether the necessary boost exists at arbitrary widely spaced shells remains open.

Team Nonexistence supplied the unused-row boost and a deficient-prefix control. The director generalized the mixed bridge and derived the persistent cutoff by reflection in the new coin set. Team Nonexistence independently checked the composition, support conditions and terminal excess. [Audit](persistent-two-shell-radius.md) · [Unused-row proof and control](old-singleton-row-bootstrap.md) · [Earlier bridge](../mixed-shell-and-local-lifts/mixed-rows.md)
