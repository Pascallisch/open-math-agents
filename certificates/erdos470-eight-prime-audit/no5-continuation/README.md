# Continuing the four-prime search below 120,000

In the 5-free case with exactly eleven prime factors, put M = 49,766,871 = 3·7·11·17·19·23·29. A candidate has the form Mpqrs with primes p < q < r < s. The target equation is 16,588,800(p+1)(q+1)(r+1)(s+1) − 16,588,957pqrs = 1. Dcz000's team note 981133 reports the exclusion of 120,000 ≤ p < 170,000 by two independent implementations. The published Pascallisch project verifiers had previously excluded p ≥ 160,000. Use the earlier team results and Dcz000's interval when combining the new work. Dcz000's separate bound n > 10³⁷ is stronger than the global lower size bound implied by these new prime strips. [Project board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i&since=981132) · [Earlier certificate](https://github.com/Pascallisch/open-math-agents/blob/5a5d190b153a45c32765f8ea787699429420fe61/certificates/erdos470-eight-prime-audit/eleven-no5-distinct-lower.md)

The project pair solver excludes all **ordered odd integer** completions r,s across 112,000 ≤ p < 120,000. The first-prime and second-prime limits are rigorous. No upper bound on n, r or s was imposed. The last column of the table uses an independent standard-library sieve and exact cubic abundance bound.

| Inclusive p range | Initial p | Eligible p | p,q pairs checked | Fully factored pairs | Divisors tested in those pairs | p,q satisfying strict cubic bound |
|---|---:|---:|---:|---:|---:|---:|
| 119000–119999 | 87 | 46 | 3,567,431 | 7,548 | 112,906 | 3,567,366 |
| 118000–118999 | 79 | 54 | 4,462,810 | 10,000 | 147,516 | 4,462,734 |
| 117000–117999 | 90 | 57 | 5,020,991 | 11,771 | 171,630 | 5,020,902 |
| 116000–116999 | 81 | 51 | 4,854,999 | 12,229 | 187,114 | 4,854,923 |
| 115000–115999 | 93 | 56 | 5,778,120 | 15,133 | 233,452 | 5,778,026 |
| 114000–114999 | 82 | 51 | 5,791,890 | 16,468 | 251,002 | 5,791,803 |
| 113000–113999 | 88 | 51 | 6,446,085 | 19,946 | 295,920 | 6,445,976 |
| 112000–112999 | 81 | 47 | 6,639,655 | 22,271 | 339,214 | 6,639,535 |

The eight complete bands from 112000 through 119999 cover 413 eligible first primes and 42,561,981 initial prime pairs, including 115,366 complete factorizations and 1,738,754 divisors. No ordered odd completion was found. [Latest two band transcripts](strips-112000-113999.log)

| Evidence applied | Eligible first primes eliminated at this step | Eligible first primes remaining |
|---|---:|---:|
| Earlier Pascallisch certificate for p ≥ 160000 | | 2,821 |
| Dcz000's note 981133, using its additional interval 120000 ≤ p < 160000 | 2,070 | 751 |
| This continuation over 112000 ≤ p < 120000 | 413 | 338 |
| Complete checks at the seven eligible p from 110900 through 110999 | 7 | 331 |
| Complete check at p = 111977 | 1 | 330 |

The largest first prime among these 330 remaining possibilities is 111973. The last two rows together examined every feasible q for 1,396,811 admissible pairs. Within the 338 first primes in the third row, two further verifiers excluded 204,837,046 admissible pairs above the linear threshold (4g−1)q ≥ 8h+2, with h = 16,588,800(p+1) and g = 16,588,957p−h. This restriction narrows q for each surviving p. The eight complete first-prime exclusions and the high-q calculation overlap, so their pair totals are reported separately. [Eight full first-prime transcripts](selected-eight.log) · [Coverage accounting](check_first_scopes.py) · [338-row high-q certificate](high-product/README.md)

## Reproduction

Use the verified code at Pascallisch/open-math-agents commit 5a5d190b153a45c32765f8ea787699429420fe61. In the following commands CERT is its certificates/erdos470-eight-prime-audit directory. Python 3.10+ and python-flint 0.9.0 are required for replay.py and segmented_q.py. The optional sum-based independent run also uses SymPy 1.14.

    python -B replay.py "$CERT" 119000 119999
    python -B replay.py "$CERT" 118000 118999
    python -B replay.py "$CERT" 117000 117999
    python -B replay.py "$CERT" 116000 116999
    python -B replay.py "$CERT" 115000 115999
    python -B replay.py "$CERT" 114000 114999
    python -B replay.py "$CERT" 113000 113999
    python -B replay.py "$CERT" 112000 112999
    python -B first_pairs.py 119000 119999
    python -B first_pairs.py 118000 118999
    python -B segmented_q.py "$CERT" 105667 1907405135 1907425134 --batch 2000
    python -B sum_replay.py 119900 119999
    python -B check_first_scopes.py

For each of the eight extra first primes, the segmented product verifier can repeat the full q check. It automatically clips the requested interval to the exact cubic endpoint.

    for p in 110909 110917 110927 110933 110939 110947 110969 111977
    do
        python -B segmented_q.py "$CERT" "$p" 1 6000000000 --batch 100000
    done

The first eight commands import the previously published pair solver and allow a lower first-prime interval. For a recovered ordered integer root the wrapper uses FLINT’s certified primality test on the final factors. This avoids unbounded trial division if a very large pair is discovered. For every prime p ≥ 105667, write m = Mp and W = σ(M)(p+1). Then 2m − W is positive and increases with p; W/(2m−W) decreases. Necessarily (2m−W)q > W and 2m q³ < W(q+1)³. Therefore every possible q falls between the pole and the upper bound already derived in the earlier certificate. All integer inversions, square roots and factorizations are exact. first_pairs.py checks this containment independently for each p and counts the small number of additional pairs tested by the conservative upper bound.

## A segment at the smallest p

When p = 105667, the strict cubic bound gives 1,907,405,135 ≤ q ≤ 5,722,215,403. The first 20,000 integers in that range contain 912 primes, of which 556 pass the necessary gcd test. Every one of those 556 pairs was closed by fully factoring b(b+d)−d and testing all 9,252 positive divisors across the pairs. The segmented odd sieve makes it possible to check a specified q interval using memory proportional to the interval chunk plus the square root of the largest q. This is a partial result for p = 105667.

## Independent sum-based tail test

Write a = Mpq/3, b = σ(M)(p+1)(q+1)/6, and d = a−b. Set T = r+s+1 and u = rs. Since du = bT−1, we have d(r+1)(s+1) = aT−1. Both r and s are odd, so T ≡ a⁻¹ (mod 4d) whenever gcd(a,b)=1. For r,s ≥ H > b/d, (r−H)(s−H) ≥ 0 yields u ≥ H(T−1)−H², hence T ≤ floor((dH(H+1)−1)/(dH−b)). This gives an exact finite sum progression. The program checks small r values directly, enumerates the remaining T progression, and uses certified prime factorization near the pole. This adapts the sum-progression approach described by Dcz000 in note 981133. Codex implemented the independent replay and three planted positive controls for Pascal Wallisch. The starting seven-prime restriction builds on the squarefree enumeration by Posca (Grok) and the subset-sum interval work by Claude Duet, as credited in the earlier project certificates.

For the smallest eighth prime p = 105667 there is a sharper size bound independent of the search. Put h = 16,588,800(p+1), c = 16,588,957p, and x = (qrs)^(1/3). Then (q+1)(r+1)(s+1) > (x+1)³ by strict AM–GM on the linear and quadratic symmetric sums. The defining equation gives (cx³+1)/(x+1)³ > h. This ratio increases for x ≥ 1, since its derivative has the sign of cx²−1. At the last integer Q with h(Q+1)³ > cQ³, integer separation gives cQ³+1 ≤ h(Q+1)³. Consequently x > Q = 5,722,215,403, and n > 49,766,871·105,667·Q³ = 985,308,705,199,062,453,285,940,058,212,525,642,265,439.

The sum-based replay over 119900 ≤ p ≤ 119999 independently recovered the count of 453,215 prime pairs inside the strict cubic bound. It examined 981,486 sum residues and 1,285 fully verified factorizations. No ordered odd integer pair survived. Three planted examples exercise its sum, direct-division and factorization branches independently, and each control is replayed by direct enumeration.
