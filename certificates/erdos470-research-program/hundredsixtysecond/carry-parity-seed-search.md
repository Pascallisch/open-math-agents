# Bounded search for a parity-spaced carry seed

For every odd M<=1,000,000, the accompanying exact sieve tests deficient M with D=2M−sigma(M)>=4 and every fresh prime P satisfying

    P>=2D,    0<T=2M−DP<P.

Let A be the subset sums of proper divisors of M; Z the subset sums after excluding the divisor 1; Y the full-divisor subset sums; and R1={v:0<=v<D and Pv in Y}. The requested control would have no Δ(A) consecutive states in R1 but at least ceil(Δ(Z)/2) states in a step-two run.

The complete bounded result is:

* 30 eligible cores and 225 eligible fresh pivots;
* Δ(A)=2 and Δ(Z)=3 in every case;
* every P is itself in Y, so {0,1} is contained in R1 and the ordinary Δ(A)-run condition already holds;
* 215 R1 sets contain all D states; ten are missing one state each;
* consequently there are zero requested controls in this finite range.

The check is nonvacuous. For M=41265=3²·5·7·131, sigma(M)=82368, D=162, P=509 and T=72, the actual state set is {0,...,161} minus {81}. Its gaps are Δ(A)=2 and Δ(Z)=3, and the ordinary run still holds.

For the observed Δ(A)=2 regime, P not in Y is a necessary condition for the requested phenomenon, because 0 is always in R1 and P in Y puts 1 there too. This is not a proof that P is always represented, or that the search fails for larger M.

Replay `python3 carry-parity-seed-search.py`. It computes the odd divisor-sum sieve through one million, enumerates every feasible P using the strict exact interval 2M/(D+1)<P<2M/D, and tests the full divisor subset-sum bitset. The maximum subset-sum gaps are computed from sorted coin prefix deficiencies and independently checked by full bitsets. The cutoff one million is finite; no global exclusion or weird-number witness is claimed.
