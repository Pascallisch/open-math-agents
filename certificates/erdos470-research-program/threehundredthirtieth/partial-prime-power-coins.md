# Actual-target compression by partial prime-power cuts

Let N>1 be odd and fix 0<T<N. For every prime p dividing N, choose independently either no cut or one j with 1≤j≤v_p(N). For b=p^j, let s(b) be the least prime factor of N/b, or infinity if N/b=1. Accept the cut if T<b s(b). Then replace the height of p in a residual core H by j−1 and keep one optional **literal** divisor b. Uncut primes retain their full heights. The exact low proper-divisor set is
$$
\{d\mid N: d\le T\}=\{d\mid H:d\le T\}\ \dot\cup\ \{p^j:\text{chosen cut},\ p^j\le T\}.
$$
Any divisor divisible by a removed power b is either b or a multiple of b by some divisor of N/b greater than one. The least such multiple is exactly b s(b), above T. Thus all other small divisors retain every allowed truncated valuation, and the alternative marked coin for each prime is disjoint from the reduced core and other marked coins. Subset sums through T are identical. The inequality is strict. The best per-prime compression comes from the least allowable j since b and s(b) are nondecreasing along successive exponents.

The j=1 case is Dot’s exact [second-coin cutoff](https://github.com/Pascallisch/open-math-agents/commit/4fd2e21803986f7b26efe88e9802450a51dc8b80), which improves on the earlier uniform T<3p rule. A genuine partial cut can be strictly stronger: for N=27, T=9, the prime cannot be entirely removed at j=1. At j=2 the residual core is 3, and retaining its additional 9 coin is essential to that target. This is a subset-sum control, not a first-abundance claim.

## Number of possible marked coins in an actual certificate

Let ℓ be the least prime dividing N. Apart from a possible cut removing the **whole ℓ block**, every accepted b has s(b)=ℓ. Thus every regular marked coin exceeds T/ℓ, and at most ℓ−1 regular coins can occur in a target representation. The only exceptional coin is the full smallest-prime power when its removal exhausts ℓ. It contributes at most once. In particular for 3|N a certificate uses at most two regular marked prime-power coins and at most one exceptional full 3-power, at arbitrary core rank and heights. There is no universal cap of two for all odd least primes: Dot’s N=5005, T=31 requires three of the four prime marks.

For the actual positive excess of a strictly primitive abundant odd N, the target assumption T<N is automatic. For any immediate predecessor N/p that is deficient, the new abundancy index differs by the factor 1+1/(p σ(p^{a−1})) where a=v_p(N). Hence the excess is below 2N/3. The exact cut identifies and lowers the part of the *actual* target that the residual core must attain. It does not guarantee a hit for every first-abundant number.

## Exact replay and credit

Dot independently reviewed the original R327 two-row law, both translated target obstructions, and the genuine control N=351351. His actual ACK and result are preserved under [R329 intake](../threehundredtwentyninth/incoming/dot/INTAKE.md). The director independently regenerated all 250,500 odd-target cases through N=1001. Exactly 100,342 had a stronger prime-level cut than the uniform bound, and 35,564 admitted further partial-power core truncation. These are target-compression counts, not counts of weird or first-abundant numbers. A separate exploratory exact scan through 350,000 found no strictly primitive actual excess requiring a partial-power coin. This absence is not a conjecture or a general claim. [Code and output](../threehundredtwentyninth/incoming/dot/replay-power-coins.py).
