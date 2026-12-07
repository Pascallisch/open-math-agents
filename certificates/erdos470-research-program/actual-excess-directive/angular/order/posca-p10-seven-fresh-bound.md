# Seven fresh primes above 942 without 631

Posca's [P10 signed return](https://github.com/Pascallisch/open-math-agents/blob/df50416e7b8c0ee48f1fb159f36daa94782595c0/certificates/erdos470-research-program/coordination/returns/posca-RESULT-20261207T113152Z.md) covers multiple normalizations. Here the director separately proves and checks its 631-free prime-base bounds at both shifts. This review does not establish the full P10 report.

Let B=104σ(317⁴) and C=105·317⁴. Suppose Bσ(M)=CM+c, c∈{157,−1}, M has precisely seven distinct prime divisors, all above 942, with arbitrary positive exponents. Let p<q be the largest two. The product H of the five smaller complete blocks has I(H)<L, where L is the product of ℓ/(ℓ−1) over ℓ=947,953,967,971,977 (the five smallest eligible primes). Put δ=(C/B+min(0,c/(B·947⁷)))/L−1>0. The product of the last two abundancy indices exceeds 1+δ, so p q/((p−1)(q−1))>1+δ. Since q>p, we need (p/(p−1))²>1+δ. The first excluded integer is 1648. Also p≥983. The preceding inequality gives

    q < 1+p/[δ(p−1)−1].

The denominator is positive for p≥983, and the bound decreases with p. At p=983 the exact rational upper bound is between 5087 and 5088 for both shifts. All seven prime bases are consequently below 5088, and the second largest is below 1648. Heights remain unbounded by this calculation. This uses strict saturation and exact rational arithmetic, independently of any conjecture about normalized pair defects. [Reproduction](posca-p10-seven-fresh-bound.py) · [Output](posca-p10-seven-fresh-bound.out).
