# Deficiency 18, singleton pair: a second unit-row bridge

Terra Nonexistence I, 7 December 2026. This conditionally excludes (a,b)=(1,1), d=18, E≥954 in the fixed-H physical setting of `first-abundance/actual-excess-ii/singleton-d30-wide-row.md`. It extends Nonexistence II's d=30 construction and the director's independently checked near-pair theorem; the director independently checked the d=18 argument, with external referee review outstanding. It does not claim a prefix exists or settle other heights, deficiencies, or E<954.

Let P be odd, H|P, S=σ(P)=2P−18, and assume the proper divisors of P represent every integer in [g,M], where g=954 and M=P−18−g. Let q<r be fresh odd primes, N=Pqr abundant, both N/q and N/r deficient, and E=σ(N)−2N≥g. Put T=P/9, k=q−T. The fixed H makes T an odd composite integer. Deficiency of Pq gives q>T−1, hence prime q≥T+2 and k≥2. The director's near-pair theorem handles 2r−q≤P−18−1907. In the complementary wide branch it gives r>P/2; abundance under saturation gives

    0<J=T(q−1)−kr,     r<Tq/2=Pq/18,
    q< P/7.

The last bound follows from kr<Tq, r>P/2, and k=q−P/9.

## Bridging the 951 jump

The 13 H-divisors 1,3,5,7,9,15,21,35,45,63,105,315,317 sum to 941. In this order each is at most 6 plus the sum of its predecessors. Let W₀=M−g+1=P−18−1907. Since W₀>6q, successively adjoining q times these 13 literal proper divisors expands the center to [g,M+941q].

The full P-divisor subset sums also cover [P+g,S−g]: complement a proper-divisor subset in all divisors of P. These divisors are proper in N. With the same 13 q-row coins they give [P+g,S−g+941q]. The two intervals overlap because 941q≥18+2g; hence their union is [g,S−g+941q]. The next literal divisor 951q, with 951|H|P, connects to that whole interval because

    951q≤(S−g+941q)−g+1  iff  10q≤S−2g+1.

The latter follows from q<P/7 and the fixed, enormous H≤P. Adding 951q therefore covers [g,S−g+1892q], which meets the broad row interval below. Neither of the preceding two intervals uses 951q: their q-row selections are limited to the 13 listed coefficients, while their other selections use only the unit row. The second unit-row construction may use the divisor P, which is proper in N. All selected q-row coins and unit-row divisors are distinct proper divisors of N. The initial lower center alone cannot bridge 951q here: q>T=P/9 forces 10q>P>W₀. The extra full-divisor center is the required bridge.

## Broad rows and actual excess

As in the d=30 proof, the independent proper P-center and q-row centers provide

    A=[qg+g,qM+M],     B=[q(P+g)+g,q(S−g)+M].

Each is an interval because W₀>q. The low bridge reaches A because S−g+1892q≥qg+g. Each A or B interval has W=(q+1)(M−g)+1 integers, and the gap from A to B is at most Cq for C=2g+18=1926. For r>Cq, the single r-divisor bridges A to B and the translated B reaches qS; W>r follows from r<Pq/18 and the fixed-H bound M−g>P/2. For r≤Cq, use the 15 distinct r-row divisors with coefficients 1,3,5,7,9,15,21,35,45,63,105,315,317,951,1951, whose sum is 3843. Since W>1951Cq≥1951r, their successive shifts preserve connectedness; 3843r>Cq and >gq, so the expanded A reaches B and the expanded B reaches qS. Every r-row divisor has exterior valuations (0,1), distinct from the unit row (0,0) and q row (1,0), so it is unused in every A/B representation even if its P-factor occurred in those rows. The expanded A and B are alternative representations, not sums of one another. Likewise the low bridge and the broad bands are separate representations of overlapping target values: the broad construction does not add its r-coins to the low bridge or require the q-coins to be reserved across those alternatives.

Consequently every integer [g,qS] is represented by proper divisors of this same N. The exact singleton identity gives

    E=qS+S−δr,    δ=18q−S=18(k+1)≥54.

Since r>P/2 and S=2P−18, δr>27P>S, so E<qS. Therefore E≥g is represented, and complementing inside all proper divisors represents N. N is semiperfect, contrary to weirdness.

The finite 13/15-coin data and divisibility 1951|H are exactly those verified by `first-abundance/actual-excess-ii/singleton-d30-literal-control.py`. The inequalities used here are also checkable directly from its H: H>2(18+1908), H−18−1908>1951·1926, and 2H−18−1908+1>10H/7. No scan or claim about the existence of P,q,r is involved.

Standalone finite replay: `python nonexistence/nonexistence-i-20261207/check-singleton-d18-wide-row-terra.py`. It checks the fixed H divisibilities, the 13-coin predecessor bound and all displayed fixed-size inequalities; it does not independently prove the continuous-interval or physical-row arguments.
