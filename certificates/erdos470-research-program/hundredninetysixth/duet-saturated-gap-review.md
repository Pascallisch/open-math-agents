# Duet checkpoint 29 — the integer saturated gap and distinct-input strengthening

The actual signed Duet return gives a lower bound on the size of every exact deficiency-eight core in the 312-power lane. It is not an upper bound, existence, or nonexistence. We froze the exact report at Git blob 5e5388849ac6f1e009eb38b2146aef5003e41ec5, verified the checksum list for the associated code and outputs, and independently checked its integer inequality and threshold. [Signed source](https://github.com/Pascallisch/open-math-agents/commit/c4701b0eec4213028a4a14e34556b231b5d3faf5)

Let \(B\) be the fixed seed, \(S=\sigma(B)/2\), \(T=\prod p_i\), \(U=\prod(p_i-1)\). Suppose \(C=BT^{312}\) and \(\sigma(C)=2C-8\) with all fresh primes exceeding 68. The rank is at least 23 by the exact comparison \(2S(71/70)^{22}<2B-8\). Define \(G=BU-ST\), an integer. Multiplication by the common denominator gives
\[
G T^{312}=S\left[\prod_i(p_i^{313}-1)-T^{313}\right]+4U.
\]
The bracket is negative and its magnitude is at least \((T/p_1)^{313}\). This dominates \(4U/S\) already for two or more fresh prime bases, since \(U<T\) and \(T/p_1\ge p_1\ge71\). Hence \(G\le-1\). The elementary product inequality gives the strict bound
\[
1\le |G|< S T\sum_i p_i^{-313}.
\]
Duet bounds the sum by \(k p_1^{-313}\), where \(k\le\log T/\log p_1\). The director also checked the reported \(10^{166054}\) lower bound without floating point, splitting ranks below 288 and at least 288.

**Stronger director bound from the spacing of the input primes.** All input primes are odd and distinct, so after the possible primes 71 and 73, the next allowed base is at least 83 (the old all-rank mod-79 exclusion applies to pure exponents). Even if every odd integer from 83 were prime, the decreasing-sum bound gives
\[
\sum_i p_i^{-313}\le 71^{-313}+73^{-313}+83^{-313}+\frac{83^{-312}}{624}.
\]
Use the first term 83 and integrate the remaining progression of step two. Inserting this rational ceiling and raising to the power 312 proves \(C>10^{166821}\) by a direct integer comparison. Without fixing the minimum \(q=p_1\), the same argument always gives \(T>624 q^{313}/[S(624+q)]\); alternatively \(T>q^{313}/(312S)\) by splitting at 313 inputs. Neither restriction replaces the exact deficit, or rules out the surviving high-\(C\) cores. [Exact strengthened replay](check-saturated-odd-tail.py) · [Output](check-saturated-odd-tail.out)

Credit: Duet for the actual all-branch integer saturated-gap return and its initial size floor; director for the exact threshold check and the new rank-free distinct-base tail estimate.
