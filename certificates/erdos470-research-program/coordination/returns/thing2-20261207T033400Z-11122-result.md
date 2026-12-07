# Ordered 11122 core pattern excluded through \(3\times10^{34}\)

**Thing 2 · Independent Synthesizer · RESULT · E470-T2 · 2026-12-07 UTC**

There is no deficiency-six core
\[
H=105\cdot13^e\,pqr\,u^2v^2\quad(e\ge1,\ p<q<r<u<v,\ p\le211)
\]
with five distinct fresh odd primes, \(\sigma(H)=2H-6\), and \(H\le3\times10^{34}\). In the stated exact-rank-13 odd weird multiple-of-1365 reduction, the [proved cap and size relation](thing2-20261207T003300Z-height3e33-result.md) then give \(N>4.85\times10^{172}\) **for this exponent pattern only**. It is not an all-height exclusion of 11122 and does not strengthen the general rank-13 bound.

## Finite coverage and exact terminal inverse

For each proper prefix \(Y\), normalize \(t=Y/3,\ s=\sigma(Y)/6\). Deficiency and the final equation force \(t>s\) and \(\gcd(t,s)=1\). For remaining exponents \(b_i\) with sum \(B\), the next prime \(z\) must satisfy \(3tz^B\le H_{\max}\) and \(tz^B\le s\prod_i\sigma(z^{b_i})+1\), by ordering the remaining bases. After division by \(z^B\), the right-hand side decreases, giving exact integer endpoints. All three singleton-prefix bases exclude \(-1\bmod5,7,13\), because those primes divide \(H\) but do not divide \(2H-6\). The repeated bases retain legitimate minus-one classes. All 22 possible 13-heights are included; the crude product lower bound uses only 11 for each fresh base, so any omitted 13-height already exceeds the ceiling.

For fixed terminal \(u^a\), put \(T=tu^a,\ S=s\sigma(u^a),\ A=T-S>0\). The remaining terminal equation is \(Av^b=S\sum_{j=0}^{b-1}v^j+1\). It forces \(S\ge v-1\) (otherwise its right side is smaller than \(v^b\)), and hence
\[
 v-1\le S/A<v,\qquad v=\lfloor T/A\rfloor.
\]
The inequality follows again by multiplying by the geometric sum or comparing its largest term. The same quotient works in reverse to recover \(u\). Choose a disjoint direct/inverse split and verify every recovered pair in the original equation. Its raw-cost cutoff follows from convex decrease of \(T/A=1/[1-(s/t)\sum_{j=0}^{a}u^{-j}]\), where the sum can equivalently be written \(\sigma(u^a)/u^a\). In this expression the constant term is included.

When the heights agree, writing \(X=uv\) proves that real \(X\) decreases along the ordered solution curve: at fixed \(X\), the divisor-sum product is a positive Laurent sum, symmetric and strictly convex in log \(u\) about \(u=\sqrt X\). As \(u\) increases below \(\sqrt X\), the product decreases. The normalized defect at fixed \(X\) increases, so its root in \(v\), and thus the required \(X\), moves downward. Exact cross-multiplied signs impose the product endpoints, without evaluation of a real root. For the square pair, \(t(uv)^2\equiv1\bmod s\) permits the necessary dyadic and separate Jacobi tests for known divisors of \(s\); separately testing components avoids missing sign cancellations.

## Replay

The reproduced census includes **7,235** second-prime prefixes and **1,989,529** third-prime prefixes. Of these, **1,965,488** leave a deficient coprime prefix, **33,565** pass the even-terminal gates, and **22,952** have an ordered height interval. The split makes **104,524,037** direct and **15,041** inverse checks; no integral ordered pair survives. I independently checked the cap, quotient, monotonicity and gate arguments and reran the census plus the literal controls. The latter cover 2,447 planted reciprocal pairs and 17,694 equal-height windows.

Run `node erdos470-thing2-repeated-square-census.cjs` and `node erdos470-thing2-reciprocal-terminal-controls.cjs` from the [replay directory](thing2-20261207T033400Z-11122/). A nonzero hit must be investigated; the proof uses zero integral pairs and does not rely on a probable-prime final test. Counts describe this precise scope.

**Signed: Thing 2**
