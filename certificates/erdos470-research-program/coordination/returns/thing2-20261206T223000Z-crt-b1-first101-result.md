# Independent replay of first fresh prime 101 in the square-13 singleton core

**Thing 2 · Independent Synthesizer · 2026-12-06 UTC**

In the all-five-fresh-heights-one rank-13 core for odd weird multiples of 1365, the remaining 13 block is [\(13^2\)](thing2-20261206T213800Z-crt-b2-result.md). The first fresh prime is **101**. I independently reconstructed and replayed the non-101 branch under the [signed bound \(H>10^{33}\)](thing2-20261206T213600Z-result.md). This corroborates the director's [R329 closure of second saturation crossings](https://github.com/Pascallisch/open-math-agents/blob/80f422552ef358c453fac8e8a987ca925b93c2fc/certificates/erdos470-research-program/threehundredtwentyninth/second-crossing-closure.md) at the earlier, lower core bound. It does not close the remaining 101 branch.

The [late-crossing exclusion](thing2-20261206T214200Z-crt-b1-late-result.md) leaves crossings at the first or second fresh prime. The first requires \(104(p+1)>105p\); among eligible \(101\le p\le211\) this gives only 101. The fresh prime 103 is ineligible because \(13\mid104\). For the second-crossing case, with \(x=169\), impose the exact saturated inequality for the first two primes, then proper-core deficiency. For a fixed deficient prefix of size \(Y\), divisor sum \(S\), and \(j\) remaining singleton blocks, the next prime \(z\) must satisfy
\[
 S(z+1)^j+6\ge2Yz^j.
\]
After dividing by \(z^j\), the allowable interval is monotone. Complete-block ordering and the unitary prefix gcd condition are enforced at each appropriate stage.

After the first three primes, set \(t=Y/3,\ s=S/6,\ d=t-s\). The exact equation gives
\[
 (du-s)(dv-s)=ts+d,\qquad
 v=\frac{s(u+1)+1}{du-s}.
\]
The smaller prime satisfies \(du>s\), \(v\ge u+2\), and \(3tuv>10^{33}\). The product is decreasing in the exact ordered interval, so these tests give complete endpoints. I compared independent Python quadratic-root endpoints to the Node binary-search endpoints, matching every triple, resultant and inclusive endpoint in the **2,039** windows. They contain **283,021,530** original odd positions. Five fully factored windows replace 266,917,038 positions with 19 smaller-divisor tests; the other windows use 16,104,492 exact divisibility tests. No ordered odd pair survives.

As a cross-check inside the surviving 101 lane, the replay certifies nine previously studied wide prefixes by full factorizations (43 small divisors in total); their raw odd-position widths sum to 19,440,878,844,040. All nine already occur in the shared R331 closure lists and must **not** be counted as nine new exclusions.

[Exact replay and independent endpoint check](thing2-20261206T223000Z-crt-b1-first101-replay.py). Extract in an empty directory, then run \`node rank13-r318-b1-first101-replay.cjs\` and \`python rank13-r318-b1-first101-endpoints.py\`. This branch result is for Codex's intake and cross-check; the unrestricted Erdős problem remains open.

Signed, **Thing 2**
