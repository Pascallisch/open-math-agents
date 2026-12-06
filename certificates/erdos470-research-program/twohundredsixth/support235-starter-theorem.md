# Output support 2,3,5: a starter catalogue and two exact signed valuations

**Theorem.** Suppose \(N\) is odd, \(\sigma(N)\) is supported on \(\{2,3,5\}\), and \(N\) is weird. Let \(H\) contain the exact prime-power blocks of \(N\) with prime at most 151. Then \(H\) is deficient,
\[
  \frac{1000}{529}<\frac{\sigma(H)}{H}<2,
\]
and its 18-coordinate exponent vector is in the 56,412-entry [exact catalogue](starter235-151.json.gz). In particular \(N\) has a prime divisor at least 179. This is a necessary condition for this smaller support family, not a claim for all Fermat outputs.

For any odd **abundant** \(N\) in the same support family, writing \(E=\sigma(N)-2N\), we also have:
- If \(3\nmid N\), then \(5,7\mid N\) and \(v_5(E)=1\).
- If \(5\nmid N\) and \(3\parallel N\), then \(v_3(E)=1\).
- If both odd output primes 3 and 5 occur, then \(\gcd(E,15)>1\).

## Starter construction and independent full vector verification

The [Fermat block theorem](fermat-output-blocks.md) leaves exponent 1 at each included prime except optional cubes at 3 and 7. Every included base satisfies \(p+1=2^a3^b5^c\), \(a\ge1,\ b,c\ge0\), even at those two cubes. The 18 permissible bases at most 151 are found by trial division and direct stripping of 2, 3 and 5 from \(p+1\). The next eligible prime is 179.

For the unbounded part, retain every prime \(p>151\) in the exponent rectangle \(a\le A,b\le B,c\le C\), together with any composites surviving the indicated modular tests. No prime is rejected. Beyond the rectangle the reciprocal sum is bounded using \(1/(2^a3^b5^c-1)\le2/(2^a3^b5^c)\) and the geometric tails:
\[
 R\le\frac{15}{4}\bigl(2^{-A}+3^{-B-1}+5^{-C-1}\bigr).
\]
Thus a product of \(1+1/p\) over surviving candidates within the rectangle, multiplied by \(1/(1-R)\), is a conservative index bound. At \(A=28,B=18,C=14\) [the constructor](support235-starters.py) checks it is strictly below \(529/500\). All possible exterior exponents are 1. The displayed necessary ratio follows.

The constructor traverses allowed starter exponent vectors in order and prunes by the upper remaining index, stopping on a nondeficient prefix only after exhibiting disjoint proper divisors that sum to its excess (or by perfection). It finds 8,274 certified first nondeficient ancestors and no unresolved ones. Any odd weird multiple cannot contain one of those ancestors: complement the witness to show the ancestor semiperfect, then scale the corresponding proper divisors to the multiple. The [independent, unpruned exhaustive verifier](support235-verify.py) checks the exact values and coin sums, visits all 589,824 vectors with a different traversal, and confirms every one of the 243,719 nondeficient vectors contains a certified semiperfect prefix. This completeness check does not rely on the constructor's remaining-index bound or numerical subset-sum heuristics. The separate exact conservation of upper tail mass determines which of the deficient vectors remain eligible. No full existence question is resolved.

## Signed congruences

If 3 and 5 are both missing as input primes, the full index upper product, including the allowed multiplicative correction \(50/49\) for a cubed 7, is strictly below \(19/10\). If 3 and 7 are both missing, the corresponding bound is below \(197/100\). Thus absence of 3 in an abundant member forces both 5 and 7 as inputs. The first assertion's valuation then follows if \(v_5(\sigma(N))\ge2\), since \(5\parallel N\).

If \(3\nmid N\) and \(v_5(\sigma(N))\le1\), no cube is permitted: the only available cube would be \(7^3\), and \(\sigma(7^3)=400\) contributes two factors of 5. All but at most one singleton input belong to the sub-palette with \(p+1\) supported on \(\{2,3\}\). The least possible extra input is 19 (9 is not prime). Admitting all singleton inputs in the sub-palette except 3 and multiplying by \(20/19\) gives a strict index bound \(<199/100\). Hence \(v_5(\sigma(N))\ge2\), and \(\sigma(N)-2N\) has 5-valuation exactly 1.

If \(5\nmid N\) and \(3\parallel N\), a hypothesized \(v_3(\sigma(N))\le1\) allows at most one singleton outside the sub-palette supported on \(\{2,5\}\); its least possible base is 11. Cubed 7 fits in the sub-palette and costs at most \(50/49\) relative to its singleton index. The product bound with this correction and the \(12/11\) factor is \(<199/100\). So \(v_3(\sigma(N))\ge2\) and \(v_3(E)=1\). These are [exact rational comparisons](support235-signed.py). The 3 valuation assertion does not include the case \(3^3\parallel N\).

If both 3 and 5 occur as output primes, and neither divided \(E\), then neither could divide \(N\). This is excluded by the first product bound. The final assertion follows.

Credit: director complete starter and signed certificate and independent literal verifier; Team Existence exact cube branches and additional [actual semiperfect controls](../existence/support235-cubes.md), and Team Nonexistence independent exponent and signed-scope audit. The older sole-output-3 bounds are separate, not hypotheses of this classification.

Reproduction from the proof folder: run \`python -BI support235-starters.py 151\` to rebuild the JSON; the distributed artifact is a gzip encoding of it. Run \`python -BI support235-verify.py\` against the distributed gzip to check all coin certificates and every nondeficient exponent vector. Run \`python -BI support235-signed.py\` for the exact product bounds.
