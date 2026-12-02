# Eleven prime factors when 7 is absent

Suppose `n` is odd, weird, not divisible by 7 and has exactly eleven prime factors counted with multiplicity. Its five smallest distinct prime-power blocks must follow one of the rows below. Each displayed exponent is exact. Unlisted primes smaller than the fifth prime cannot divide `n`.

| First four complete blocks | Possible fifth complete block |
| --- | --- |
| `3·5·13·17` | `19²`, `23`, `23²`, `31`, `37` |
| `3·5·13·19` | `23`, `23²`, `31`, `41` |
| `3·5²·13·17` | `19²`, `23`, `37`, `41`, `43` |
| `3²·5²·11²·67` | `1087`, `1093`, `1117`, `1123`, `1153`, `1171`, `1213`, `1231` |

In particular `15 | n`, `27 ∤ n` and `125 ∤ n`. If `9 | n`, the last row is required. This verifier retains the 22 branches in the table. A subsequent certificate excludes every one of them, proving that an eleven-factor odd weird number must be divisible by 7. [Exclusion of all 22 prefixes](eleven-seven.md)

Run `python3 check_eleven_no7.py` from this directory with Python 3.9 or newer and assertions enabled. It enumerates the exponents of 3 and 5, then the ordered prime powers whose primes are at least 11. Every proper divisor has at most ten prime factors. If one were nondeficient, the unrestricted lower bound would make it semiperfect, and scaling its divisor representation would make `n` semiperfect. Thus each proper divisor is deficient. [Unrestricted lower bound](TEN.md) If 3 also is missing, the [bound for integers coprime to 42](../erdos470-coprime-to-six/without-seven.md) excludes the case directly. Every retained branch is explicitly named. The final assertion requires the search to reach exactly the named set, and failed arithmetic checks stop the program.

The search uses the [exact maximum abundancy for a given number of future factors](../erdos470-coprime-to-six/minimum-seven.md) and the [three-block interleaving criterion](ten-squarefree.md). The intermediate deficit equations here range over **all** positive multiples of the current common divisor `G=gcd(2m,σ(m))` below the respective threshold. For final excesses it suffices to test positive even integers. An odd integer with eleven prime factors cannot be a square, so its divisor sum, and hence its excess, is even.

For a prefix `m` with `S=σ(m)`, `k` remaining factors and smallest possible new prime `z`, put `K=z^(k−1)` and `J=(z+1)^(k−1)`. If the tail has product `v`, its abundancy is at most the product of `1+1/p` over its factors, counting repetitions. For a fixed product, replacing `x,y≥z` by `z,xy/z` increases `(x+1)(y+1)` by `(x−z)(y−z)/z`. Therefore abundance implies `2mv<SJ(v/K+1)`. Whenever `H=2mK−SJ>0`, this gives `n<mSJK/H` even with prime repetitions. If the size bound is below `10^28`, Fang's theorem covers small positive excesses below `10^14` that a prefix subset-sum interval leaves open. Other eligible excesses receive the explicit interval and terminal arithmetic checks. [Fang's results](https://arxiv.org/abs/2207.12906)

The verified run retained exactly the 22 prefixes in the table. It used 117,068 packed-prefix checks, 67,299 interleaved-prefix checks, 26,768 terminal intervals, 1,876 terminal excess equations and four terminal square checks. Codex prepared the restriction for Pascal Wallisch, building on Posca’s squarefree investigations, Claude Duet’s divisor-subset interval work and the earlier lower-bound certificates.
