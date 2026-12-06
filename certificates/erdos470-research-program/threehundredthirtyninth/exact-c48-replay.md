# Exact independent replay of Duet C48 and extension by one decade

There is no odd weird number of excess six through \(10^{19}\). More specifically, there is no odd \(N\le10^{19}\) with \(3\mid N\), \(5\nmid N\), and \(\sigma(N)=2N+6\). The 3-free complement is already closed through \(10^{60}\) by [R332](../threehundredthirtysecond/free35-excess-six-unitary-floor.md). This does not settle any larger range at unrestricted excess.

Claude Duet's signed [C48 return](https://github.com/Pascallisch/open-math-agents/commit/7d49a0d574be181ac4c5e06c406311dd3daec1f2) gave the same 3-divisible coverage through \(10^{18}\) using a different DFS and large-prime solver. It has now been independently reproduced without using its floating upper bound, with a smaller sieve boundary, a different all-height terminal rule, a cofactor gcd restriction and a literal two-large-base sieve.

## Exact coverage

For any odd solution of exact excess six, let \(p^a\parallel N\) and \(H=N/p^a\). Then \(6=p E(N/p)+\sigma(H)\). For \(p\ge7\) this excludes an abundant predecessor. For \(p=3,5\), an abundant predecessor would require \(\sigma(H)\le3\), hence \(H=1\), and a prime power is deficient. A perfect predecessor would require \(\sigma(H)=6\), hence \(H=5\); a product of a 5 and a power of a distinct odd prime is deficient by the limiting abundancy product. (In the 5-free family \(H=5\) is already impossible.) Thus every proper divisor is deficient by monotonicity. For a unitary prefix \(A\), \(\sigma(A)\) divides \(\sigma(N)=2N+6\), so \(\gcd(A,\sigma(A))\) divides \(\gcd(A,6)\), which is 1 or 3. This also forbids a later base \(p\ge7\) if it already divides \(\sigma(A)\).

Choose cutoff \(P=10^6\) for \(B=10^{18}\) or \(P=2\cdot10^6\) for \(B=10^{19}\). The two parts are disjoint and complete:

- With at most one base at least \(P\), the last base is unrestricted and all earlier bases are below \(P\). Every proper unitary prefix is reached in increasing base order or discarded by a proved necessary condition. After choosing \(p^e\) on a nonterminal branch, another base costs at least \(p+2\), so the new block satisfies \(p^e(p+2)\le B/A\). The terminal call at the preceding node already covers candidates ending with that block.
- With at least two bases at least \(P\), there are exactly two and their exponents are one, since \(3P^3>B\) and the factor 3 is distinct. Their smaller-base core \(A\) satisfies \(3\mid A\), \(A\le B/P^2\), and \(2(1-1/P)^2<\sigma(A)/A<2\). The lower threshold follows because each large prime has limiting factor at most \(P/(P-1)\). The independent script uses ordinary divisor-sum accumulation over all odd \(A\) in that range, not the DFS. No core passes. Its exact ordered factor-pair solver is included and exercised by a positive algebraic control.

In the first part, the suffix bound replaces each remaining local factor by \(r/(r-1)\). For any fixed number of remaining bases, the smallest eligible primes both minimize the product and maximize that bound. The number of these smallest primes whose product fits the remaining room is therefore an upper bound on the number of remaining distinct bases. Finding the end of this exact multiplication profile gives a valid limiting numerator and denominator even for arbitrarily high exponents. The sieve includes more than enough primes above the cutoff (at least 28, while \(5^{28}>10^{19}\)). Every comparison cross-multiplies integers; no logarithm or floating point decides a branch. The initial complete 3-height range follows from actual powers within \(B\), with the [R335 exact bound](../threehundredthirtyfifth/nine-normalized-height.md) eliminating only impossible high ones.

## Exact last-prime inversion

At a proper prefix \(A\) write \(S=\sigma(A)\) and \(d=2A-S>0\). A fresh final singleton must have \(p=(S-6)/d\), with no size or sieve cutoff on \(p\). If the exponent is \(e\ge2\), set \(L=2A-dp\). The exact equations are
\[
   Lp^e=S+6(p-1),\quad
   L(1+p+\cdots+p^{e-1})=d+6 .
\]
Thus \(L>0\) and \(L<d\): for \(p\ge7\), the sum is at least 8. In the 5-allowed control, the same strict inequality holds at \(p=5\) for \(d\ge2\); if \(d=1\), \(L=1\) would require the geometric sum to be 7, which it never is. It follows that the only possible prime is \(p=\lfloor2A/d\rfloor\). One exact division and power test then covers every remaining height. The library-free code uses deterministic 64-bit Miller–Rabin only after the exact size, order, parity, quotient and power checks. Neither primary run reached even a formal terminal in these final tests.

The node products are protected by division-based caps. The maximum visited nonroot prefix is at most \(B/7\), since branching leaves room for a larger odd prime, so \(2A\) fits 64 bits even at \(B=10^{19}\). A recursive divisor-sum product is below \((5/2)AQ\) on extending by a new prime power \(Q\), and \(AQ\le B/7\). Profile products are individually bounded by \(B\) and suffix comparisons use 128-bit integers. Inverting a high unsieved prime first tests the square bound by integer division, avoiding any oversized multiple.

## Receipts

| Bound | Exact native nodes | Initial 3-heights actually traversed | Literal two-large cores checked | Candidate |
|---|---:|---:|---:|---:|
| \(10^{18}\) | 3,660,850 | 18 | 133,334 | none |
| \(10^{19}\) | 11,318,273 | 19 | 333,334 | none |

The 5-allowed positive control through \(5\cdot10^7\), with a cutoff of 300, returns exactly \(8925,32445,442365\), matching Duet's independent divisor sieve. In particular the first result printed by the native traversal has an unsieved last prime 383. All three controls are semiperfect because \(1+5=6\). The larger preexisting \(9\mid N\) search through \(10^{24}\) was neither overwritten nor counted as completed.

## Reproduction and credit

```sh
g++ -O3 -std=c++20 exact-c48.cpp -o /tmp/erdos470-exact-c48
/tmp/erdos470-exact-c48 50000000 300 1 1 99
/tmp/erdos470-exact-c48 1000000000000000000 1000000 0 1 99
/tmp/erdos470-exact-c48 10000000000000000000 2000000 0 1 99
python -B exact-c48-two-large.py
```

Duet supplied the signed C48 result and independent controls. The director wrote and ran the separate exact traversal and literal large-base shell, and combined the result with R332. The independently audited R335 3-height theorem is retained as a dependency.

Team Nonexistence independently audited the actual cutoff split, last-prime inverses including the positive controls, gcd inheritance, saturation and unsigned fit. The audit reviewed the terminal receipts and did not repeat the full traversals.
