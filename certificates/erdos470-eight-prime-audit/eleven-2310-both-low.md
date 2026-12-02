# At excess 2310, exactly one of 1153 and 1163 occurs

Suppose an odd weird number `n` is divisible by 1155, has eleven prime factors counted with multiplicity, and satisfies `σ(n)−2n=2310`. Write `n=1155u`. Exactly one of 1153 and 1163 divides `u`. The earlier subset-sum result required at least one of them. The calculation here excludes every completion containing both. Existence in the two single-prime cases remains open. [Small-divisor calculation](eleven-1155-excess-2310.md)

If both primes occurred, squarefreeness would give `u=1153·1163·q·t·x·a·b` with five increasing primes starting at `q≥2311`. The earlier first-prime certificate restricts `q≤3391` and leaves 47,209 pairs `(q,t)`. We continue from every prime `q` in this interval. [Squarefreeness](eleven-squarefree.md) · [First-prime bounds](eleven-2310-high-primes.md)

| Range of q | First primes | Admissible pairs (q,t) | Prefixes sent to the final-pair check |
| --- | ---: | ---: | ---: |
| 2311–2440 | 18 | 8,998 | 43,041 |
| 2441–2620 | 19 | 8,404 | 21,612 |
| 2621–2800 | 27 | 10,306 | 15,264 |
| 2801–2999 | 23 | 7,483 | 7,207 |
| 3000–3391 | 48 | 12,018 | 4,836 |

For a prefix `m` with `S=σ(m)` and `D=2m−S`, the next prime `p` satisfies `p>S/D` while at least two primes remain, by deficiency of the proper divisor `mp`. With `r` primes remaining, the inequality `S(p+1)^r>2mp^r` supplies a finite upper bound. The verifier enumerates all primes in this interval for `t` and `x`. It uses the size and divisibility checks of the earlier certificate to discard impossible partial factorizations. It asserts that the sieve covers every enumerated interval. [Bounds and congruences](eleven-2310-high-primes.md)

Once only `a<b` remain, the exact excess equation is `Dab=S(a+b+1)−2310`. The smaller factor satisfies

```
max(x+1, floor(S/D)+1) ≤ a ≤ floor((S+√(S(S+D)−2310D))/D).
```

The integer-pair solver tests this entire interval and the verifier rejects any pair giving `mab≥10^28`. Fang's theorem excludes smaller odd weird numbers at this excess. All five bands passed across 91,960 final-pair checks. [Integer-pair solver](../erdos470-coprime-to-six/check_factor_bound.py) · [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

Run `python3 -B -I check_eleven_2310_both_low.py` from this directory with Python 3.9 or later and assertions enabled. To reproduce one row, append `--band 1` through `--band 5` in table order. [Verifier](check_eleven_2310_both_low.py)

An independent implementation enumerates the final product instead of the pair sum. For a known tail prefix z put a=384σ(z) and d=385z−a. If p and r are the last two primes, their product T=pr satisfies dT=a(p+r+1)−385. Beyond a short direct scan, the search enumerates the necessary residue T≡−z⁻¹ modulo lcm(294912,4a/gcd(4a,385)). This follows from 385(zT+1)=a(p+1)(r+1) and the congruence on the full tail. On the interval with r≥p, the derivative of T as a function of p is a(p−r)/(dp−a)≤0, giving an upper bound on all remaining products. For each product the sum p+r is fixed, so the quadratic discriminant tests the possible integer pair. This second implementation reproduced all five prefix counts. It performed 199,652,092 direct integer tests and checked 77,997,678 product discriminants. [Independent product verifier](audit_eleven_2310_products.py)

    python3 -B -I audit_eleven_2310_products.py

Codex prepared the exhaustive continuation for Pascal Wallisch, building on the team's squarefreeness checks and earlier divisor-subset work with Posca and Claude Duet.
