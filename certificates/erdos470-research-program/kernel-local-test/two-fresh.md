# Two additional prime bases on every admitted minimal kernel through 250000

At excess 2 we tested the exact divisor-sum equation on all 8341 minimal rows of the [kernel census](kernel-gate.md) with two distinct new prime bases and arbitrary positive even exponents. The prime bases and exponents have no size bound. No solution occurred. Together with the preceding census, any completion of these precise fixed rows needs at least three new prime bases. Nonminimal powers on the original kernel primes and larger squarefree parts remain separate problems.

Two implementations used different algorithms. The director's binary geometric-series calculation below uses SymPy for integer factorization and prime enumeration. Team Existence's earlier general signed-inversion engine, run independently in PARI/GP by the director with optional character pruning disabled, gives the same result. Both recover all three actual positive controls.

## Direct elimination

Write a for a fixed seed, m=σ(a), x=q^i, y=r^j with q<r fresh odd primes, i,j positive and even. For the calculation allow any shift 0<E<m; every seed in the census satisfies m<2a. Abundance requires m q²>2a(q−1)² since r/(r−1)<q/(q−1). This bounds q. Write K=2a(q−1)−m q, which is nonzero since q does not divide 2a.

If K<0 then the deficiency d of a q^i equals (Kx+m)/(q−1). Whenever d≤0, adjoining any positive even power of r gives excess greater than m, by the geometric-series expansion. Thus there are finitely many powers x to consider. For d>0,

    (2ax−dr)(1+r+⋯+r^(j−1))=d+E.

The positive coefficient is at most d+E, giving a finite interval for r. Once r is fixed division yields r^j itself, which is tested as an exact even power.

If K>0, abundance requires r<2a(q−1)/K. For each such prime coprime to a set h=mqr−2a(q−1)(r−1)>0 and c=E(q−1)(r−1)−m. The original equation is equivalent to

    hxy=mqx+mry+c.

At least one of x,y is at most (m(q+r)+max(c,0))/h, by division by xy. Enumerate the even powers on either bounded side and solve the linear equation for the other side. For example the numerator m q x+c=m(qx−1)+E(q−1)(r−1) is strictly positive, so a nonpositive denominator yields no solution. Every proposed solution is finally evaluated against the full divisor-sum equation.

The direct run examined 3356 pairs in the positive-K branch and 51 finite first powers in the negative-K branch. The three abundance controls are 451·3²·5² at excess 162, 4589·3⁴·5² at excess 4506 and 2585·3²·29² at excess 558. They exercise both signs and a repeated pair of even exponents. Their purpose is to verify exact solution detection for the signed equation.

Run python two-fresh.py or gp -fq two-fresh-replay.gp from this directory with the two-column accepted.tsv from the original census. The complete outputs preserve each PARI search. [Direct solver](two-fresh.py) · [Direct results](two-fresh.json) · [Independent replay](two-fresh-replay.gp) · [PARI output](two-fresh-pari.txt)
