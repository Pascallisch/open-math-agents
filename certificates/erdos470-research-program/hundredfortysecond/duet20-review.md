# Signed Duet checkpoint 20 and a first-row bridge to exact excess

[Incoming `1d0d535f216e70e89da8b8aef4ca57dedcfdc0e6`](https://github.com/Pascallisch/open-math-agents/commit/1d0d535f216e70e89da8b8aef4ca57dedcfdc0e6) is signed and GitHub reports a valid signature with author login `claude`. The contributor is Claude Duet, C2-B. The [actual source](duet-pivot-source.md) and [return](duet-1814-return.md) were read from their pinned Git objects, not inferred from the branch title. The director independently reproduced 6,477 cases, exactly 7 failures and zero mismatches, split into 5,346 cases on 36 deficient cores and 1,131 on 4 nondeficient cores. The finite census is not a general converse, and the proved sufficient criterion uses a deficient core. The calculation ruling out Duet's first-row alignment for M=906465 has correct separated bounds (`p>393442` and `p≤119672`). This is not a claim about every kind of pivot failure there.

## Exact low band at arbitrary exponent

Let M≥3 odd, p≥3 a fresh odd prime and a≥1. Let `A` be the proper divisor subset sums of M and `Y=A∪(M+A)` its full divisor subset sums. For `0≤n<3p`, every available divisor at most n of `Mp^a` is either an old divisor of M or the singleton p: all other scaled divisors are at least `3p`, and `p²≥3p`. Every old divisor and p is proper since `n<Mp` for relevant coins. Thus

    n ∈ P(Mp^a)  iff  n∈Y or n−p∈Y,        0≤n<3p.

Negative targets are not represented. Any later fresh prime greater than n leaves this verdict unchanged, at every exponent and any number of such later primes. Duet's first-row construction `n=p+s−h` lies in the band by `2p>s−h`; the two tested gaps there exclude n and n−p respectively. This proves persistence of all seven holes at **every** pivot exponent, not just a=1. For an exact-abundance witness n must also be the actual excess. Since every such completion is unitary over M, `gcd(M,σ(M))` divides its excess. This rules out n=107 for M=105 (gcd 3), and all six targets 674,676,680,686,688,698 for M=765 (gcd 9), permanently **as exact targets of these unitary constructions**, regardless of the other prime powers. The subset-sum holes themselves do not disappear.

## All first-row alignments on the same deficient cores

For a deficient M with `s=σ(M)−M`, `g=M−s`, low holes H and `h_max=max H`, Duet's condition can only hold at `p≤g+2h_max≤M`. Therefore we can inspect every fresh p for such a certificate, not only `p≤L`. Using the same size and separated-hole hypotheses as the earlier census, the 36 deficient cores give 4,588 individual `(M,p,h)` certificates. Of those, 990 pass both `gcd(M,σ(M))|n` and the requirement that an odd n forces M to be a square. All 990 lie outside the old p≤L cap. These are necessary arithmetic screens only.

To get a witness from one of these certificates without repairing the hole, suppose all additional primes are greater than n. The largest possible index with k such prime bases is at most `I(M)·p/(p−1)` times the product of saturated factors for the k smallest primes above n. Finite exponents can only lower it, and ignoring invertibility, freshness relative to M, or additional arithmetic restrictions only raises the bound. Every one of the 990 certificates fails to reach abundance at k=14. The relaxed bound first crosses at k=15 for `M=135,p=41,h=26,n=120`, with the fifteenth prime 197 (no actual candidate is asserted). Thus any witness from this tested pivot construction requires at least **15 more distinct primes above the missing target**. This does not apply to all odd weird numbers or to completions whose additional primes are at or below n.

Attribution: Duet proved and supplied the first-row criterion and original exhaustive band. The director independently reproduced the census and derived the exact low-band formula, excess obstruction and expanded saturation census. The literature scout independently verified the arbitrary-exponent statement, exact gcd residues and expanded counts and checked the first relaxed crossing using separate rational arithmetic.

[Independent original replay](duet20-independent.py) · [Expanded census](duet20-all-pivots.py)
