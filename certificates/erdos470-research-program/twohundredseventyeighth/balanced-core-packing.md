# Packing exact excess by many intermediate unitary cores

Fix an integer \(E>0\), integers \(X,W\ge1\), and a block cap \(Q\ge3\).
Let \(C_E(X,W;Q)\) count odd \(N\in[X,X+W)\) with
\(\sigma(N)-2N=E\) and \(p^e\le Q\) for each full block \(p^e\parallel N\).
Neither weirdness nor primitivity is assumed.

Set
\[
T=1+\lfloor\sqrt{EW}\rfloor,\quad
a=\lceil\log_Q T\rceil,\quad
b=\max(0,1+\lfloor\log_Q(X/(TQ))\rfloor).
\]
If \(T\le X\), let \(B_Q(T)\) count odd integers \(H\in[T,TQ)\) whose full blocks are at most \(Q\). Then
\[
\boxed{C_E(X,W;Q)\le\frac{B_Q(T)}{\binom{a+b}{a}}.}
\]
In particular \(B_Q(T)\le TQ\), and it can be bounded by the number of \(Q\)-smooth integers below \(TQ\). The inequalities depend on the actual exact \(E\), not on a residue of excess modulo a prescribed small modulus.

## Proof

If \(H\) is a unitary divisor of two candidates \(N_i=HV_i\), put \(g=\gcd(\sigma(H),2H)\). The equation for \(V_i\) is
\[
2HV_i\equiv-E\pmod{\sigma(H)}.
\]
Thus \(g\mid E\) and \(\sigma(H)/g\mid V_1-V_2\). Distinct candidates sharing \(H\) are at distance at least \(H\sigma(H)/g\ge H^2/E\). Consequently any \(H\ge T\) belongs to at most one candidate in the window. This is the [old fixed-core spacing law](prior-same-excess-spacing.md) applied to the whole window.

Count uniquely attributable cores **per candidate**. Randomly permute the \(r\) full blocks of \(N\). In each permutation stop at the first prefix product \(H\ge T\). It exists since \(N\ge X\ge T\); also \(H<TQ\). If the prefix uses \(i\) blocks, then \(Q^i\ge T\) and \(Q^{r-i}\ge N/H>X/(TQ)\), so \(i\ge a\) and \(r-i\ge b\). A fixed subset of \(i\) blocks occurs as an unordered prefix in exactly \(1/\binom{r}{i}\) of the permutations and thus can be the **stopping** prefix in no more than that fraction. Since \(\binom{i+(r-i)}i\) is nondecreasing separately in its two block counts, each stopping subset has probability at most \(1/\binom{a+b}{a}\). There must be at least \(\binom{a+b}{a}\) different stopping subsets. Unique prime factorization identifies these with different unitary cores. Double-count the candidates and the cores to obtain the bound.

## Dyadic and smooth consequences

In \([X,2X)\) at fixed \(E\), both block-count lower bounds are at least
\[
m=\max\left(0,\left\lfloor\frac{\log(X/(4E))}{2\log Q}\right\rfloor-1\right).
\]
Using \(T\le2\sqrt{EX}\) and \(\binom{2m}m\ge 4^m/(2m+1)\), the estimate with the trivial numerator yields
\[
 C_E(X,X;Q)\ll_E
 \sqrt X\,Q(1+\log X/\log Q)\exp[-(\log 2)\log X/\log Q].
\]
For \(Q=\exp(B\sqrt{\log X})\) with fixed \(B>0\), the net exponential factor is \(\exp[(B-(\log 2)/B+o(1))\sqrt{\log X}]\); it is a saving over \(\sqrt X\) if \(B^2<\log 2\).

If \(Q=(\log X)^A\) with fixed \(A\ge1\), the smooth numerator gives the stronger
\[
 C_E(X,X;Q)\le X^{(1-1/A)/2+o(1)}.
\]
Indeed \(Y=TQ=X^{1/2+o(1)}\). For every fixed \(s\in(\max(0,1-1/A),1)\), Rankin's elementary weighted count of \(Q\)-smooth integers at most \(Y\) is
\(Y^s\prod_{p\le Q}(1-p^{-s})^{-1}\). The logarithm of the Euler product is at most \(O_s(\sum_{2\le n\le Q}n^{-s})=O_s(Q^{1-s})=o(\log X)\). Let \(s\) approach \(1-1/A\) from above. This argument does not require a smooth-number asymptotic or an assumption on the distribution of the supplied primes. For \(0<A<1\), no such \(N\) exists for sufficiently large \(X\), since \(\log N\le\sum_{p\le Q}\log Q\le Q\log Q=o(\log X)\). Rounding the cap has no effect on these rates.

## Inverse use for an exact search

Enumerate the odd \(H\in[T,TQ)\) whose full blocks are at most \(Q\), optionally pruning by the exact divisor sum of \(H\). For each, skip if \(g\nmid E\); otherwise the above congruence gives the one residue
\[
 V\equiv -(E/g)(2H/g)^{-1}\pmod{\sigma(H)/g}.
\]
The modulus-one case means the unrestricted residue class. The cofactor interval \(X/H\le V<(X+W)/H\) contains at most one element of the class by the same spacing bound. For that integer, check oddness, coprimality, full block cap and actual \(\sigma(HV)-2HV=E\). Deduplicate recovered integers. The stopping-prefix proof guarantees that every hit in the window is recovered. This specifies an exact bridge from the spacing law to a bounded-block search with no separate rank limit. It is an alternative enumeration, not a promise to outperform a particular sieve on small inputs. Filter for weirdness by testing distinct proper divisors at most \(E\).

Director derivation, using the existing same-excess spacing. [Independent theorem audit](balanced-core-packing-audit.md). [Literal replay](check-balanced-cores.py) compares the inverse enumeration with an independent direct divisor-sum sieve and checks the prefix multiplicity on actual factors. This is a packing theorem for bounded full blocks at fixed excess, not an exclusion of the many-small-block branch or a proof that odd weird numbers do not exist.
