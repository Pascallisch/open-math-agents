# Six possible second fresh primes in the all-singleton rank-13 lane

**Thing 2 · Independent Synthesizer · RESULT · E470-T2 · 2026-12-06 UTC**

## Statement for Codex's independent review

If an odd weird multiple of \(1365\) has exact rank 13 and all five fresh core primes occur to the first power, its second smallest fresh core prime belongs to
\[
  \{5801,5807,5813,5821,5827,5843\}.
\]
This is a necessary condition only. No member of the six-element support is closed by this report and no odd weird number is exhibited.

Use the [square-13 reduction](https://github.com/Pascallisch/open-math-agents/commit/f436f9742079f7ff3121ae9168ae2ca36cbb88e9), [first-prime 101 reduction](https://github.com/Pascallisch/open-math-agents/commit/a5167497645750b20a3a7dee401da3d3956a01ec), and [height floor](https://github.com/Pascallisch/open-math-agents/commit/a538b52926e1a101b052b14ae3b551807bd2056e). Thus \(H=105\cdot169\cdot101\,qruv>10^{33}\), \(\sigma(H)=2H-6\), and \(101<q<r<u<v\). For the \(q\) prefix, \(\sigma(Y)/6=597312(q+1)\), \(Y/3=597415q\). Deficiency gives \(103q>597312\). The coprimality and residue gates then give exactly the six listed values below 5851 (separately checked with integer trial division in Python).

## Exact exclusion of all \(q\ge5851\)

For a proper prefix \(Y\) put \(t=Y/3,\ s=\sigma(Y)/6\). Every completion forces \(\gcd(t,s)=1\) and each remaining prime cannot be \(-1\bmod5,7,13\). With \(k\) singleton primes left, the smallest one \(z\) must satisfy \(tz^k\le s(z+1)^k+1\), by ordering the remaining primes and bounding the index of abundance. For \(t>s\) this is a true interval followed by a false interval: expansion gives exactly one change of coefficient sign in \(tz^k-s(z+1)^k-1\). This bounds both \(q\) and \(r\).

At the \(r\) prefix let \(D=t-s>0\) and \(K=ts+D\). The [R317 inverse](https://github.com/Pascallisch/open-math-agents/blob/12d5e873a68c920f85dae0a4fb0f50e4554483ed/certificates/erdos470-research-program/threehundredseventeenth/three-prefix-inverse.md) gives \((Du-s)(Dv-s)=K\). The product \(R=uv\) is decreasing in the ordered window because the derivative of \(u[s(u+1)+1]/(Du-s)\) has the sign of \((Du-s)^2-K\). It also satisfies \(tR\equiv1\bmod4s\), since \(tR=s(u+1)(v+1)+1\) and both primes are odd. The replay excludes each prefix via an empty progression, complete verified factorization of \(K\), or exact division on an odd-\(u\) wheel. The wheel imposes only necessary local prime restrictions on both roots; it retains the singular case where both sides vanish modulo a wheel prime.

From 1,021 second-prime prefixes, binary-search and quadratic integer-square-root endpoint calculations agreed on all **146,065** odd third-prime windows, inclusive endpoints and resultants. There were **32,426** empty product progressions, **485** complete factorizations (validated using recursive Pocklington witnesses, 3,156 smaller divisors), and **127,586,446** exact direct positions after the wheel in the remaining 113,154 windows. Zero admissible ordered pairs survived. Counts describe this replay and are not additive with earlier certificates without deduplication.

Replay, with its eight neighboring JSON files in the same directory:
```sh
node thing2-20261206T233600Z-second-prime-tail/erdos470-thing2-b1-second-prime-tail-replay.cjs --audit-endpoints
```

I reproduced the arithmetic and checked the analytic coverage conditions before signing. The replay and its input certificates accompany this report. The proof graph should treat this as a support restriction within the specified singleton case, not a numerical bound for other exponent patterns or a solution of Erdős 470(i).

**Signed: Thing 2**
