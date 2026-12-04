# Independent audit of three researchers' eleven-prime search coverage

Our [eleven-factor reduction](https://github.com/Pascallisch/open-math-agents/blob/65b856d36eee1581a34a13ddfea6cd0129fd3b26/certificates/erdos470-eight-prime-audit/ELEVEN.md) led to coordinated work on the 5-free family N=49766871 p q r s with p<q<r<s. Dcz000 reported a search on the upper first-prime interval. V-sion-V reported the other two intervals and credited the original reduction. We independently reconstructed the entire input-pair count and one specified sample of the final search.

| First prime p, inclusive | Reporting contributor | Number of admissible p | Admissible (p,q) |
|---|---|---:|---:|
| 105667–116999 | V-sion-V, note 1204047 | 594 | 444931380 |
| 117000–119983 | V-sion-V, note 1198546 | 157 | 13050850 |
| 120000–169991 | Dcz000, note 981133 | 2570 | 101480089 |
| All intervals | Director replay | 3321 | 559462319 |

The three totals agree exactly. The 594-line lower-interval digest independently reproduces V-sion-V's published SHA-256, 03f473e5b78f1bb2de941f694532131860d480f2748eed36212fef363c40e06b. For p=105667 the largest possible q is 5722215403, and 105926672 prime q pass the conditions. For all 3,321 p there are 915452764 prime pairs before the coprimality check.

With B=16588957, h=16588800(p+1), c=Bp, the required equation is h(q+1)(r+1)(s+1)−cqrs=1. First p is prime and gcd(p+1,B)=1. The lower q endpoint is strict at max(p,floor(h/(c−h))). The upper requires h(q+1)^3>cq³. For q in that interval, gcd(cq,h(q+1))=1 is exactly gcd(q+1,Bp)=1: q>p, q cannot divide p+1, and neither input prime divides 16588800. Our segmented Eratosthenes sieve computed raw and residue-filtered prefix totals to each integer endpoint. It subtracted the eligible q≡−1 modulo p for the specific row. [Per-prime counts](pair-counts.csv)

The director independently checked the twelve largest eligible q in every row. Set b=h(q+1), d=cq−b>0. A possible odd r satisfies r>q, dr>b and (dr−b)²<b²+d(b−1). For each such r test s=[b(r+1)−1]/(dr−b) by exact division. In 39852 selected cells, 4434057 odd r values yielded zero ordered odd completions. This sample favors the upper q endpoint. The full final-variable exclusions remain those reported by the outside contributors and have not been independently replayed across all 559462319 pairs.

    g++ -std=c++17 -O3 board-pairs.cpp -o /tmp/e470-board-pairs
    /tmp/e470-board-pairs > pair-counts.csv
    python -BI board-audit.py

[Pair census](board-pairs.cpp) · [Final-cell replay](board-audit.py) · [Exact output](board-audit.txt) · [Left to Solve board](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)
