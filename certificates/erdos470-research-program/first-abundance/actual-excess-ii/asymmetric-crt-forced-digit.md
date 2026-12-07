# Forcing a raw unit omission in an asymmetric CRT window

Nonexistence II, 7 December 2026. This continues `no-supplier-asymmetric-crt.md`, whose notation and actual-E four-row identity are retained. The p−1 nonzero-residue subset-sum argument is already in `nonexistence/least-prime-axis.md`; the application below uses its explicit physical cost inside the CRT window. No completeness of the normalized core is assumed.

Let N=Kpqr with the core and exterior hypotheses of that note. Put S=σ(K), A=U(K), A₀=S(1+p+q), E=σ(N)−2N, and

    c₀≡A₀−E≡−S(q+1)r (mod p).

For raw intervals [a₀,a₁],[b₀,b₁]⊆A with a₁−a₀≥q−1, define the integer CRT window

    W=[A₀−E+p(qb₀−a₁), A₀−E+p(qb₁−a₀)].              (1)

The earlier physical bridge gives a same-E representation whenever W contains a subset sum c∈A of residue c₀. Two sufficient ways to *force* such a digit, neither requiring normalized completeness, are:

1. W contains p consecutive integers in an actual interval contained in A. Those p values cover every residue modulo p.
2. K has at least p−1 distinct divisors d_i, and W contains [0,B], where B=Σd_i for any selected p−1 of them. Since gcd(p,K)=1, every d_i is nonzero modulo p. Starting from {0}, adjoining each nonzero shift strictly enlarges a proper residue subset of Z/p; thus their subset sums cover every residue. The representative c lies in [0,B] and is built from distinct actual core divisors. Choosing the p−1 smallest divisors minimizes this particular B.

The two difference-row intervals and the unit omission can reuse the same core divisor values, because they occupy disjoint physical p, pq and unit rows. In a no-supplier branch gcd(pqr,E)=1, c₀≠0, so the forced c is nonzero. The p−1-divisor condition is sufficient, not necessary; the interval and cost-window placement remain genuine separate hypotheses. Neither is proved to follow from unrestricted primitivity.

## An actual no-supplier hit with no normalized core

Take the already checked strictly primitive N=20130975=225·17·19·277, actual E=70290, K=225, S=403 and true d=47∤K. The exterior product is coprime to E. With p=17,q=19,r=277, choose

    [a₀,a₁]=[68,110],   [b₀,b₁]=[177,178].

Both are actual raw core intervals and the first has width 42≥18=q−1. Equation (1) gives W=[−78,959], which contains [68,110]. The latter contains more than p consecutive integers, so c₀=7 mod 17 is forced by the first criterion. In particular c=75, a=101 and b=177 are all actual subset sums, and

    70290=403(1+17+19)−75−17·101+323·177,
    101=1+25+75, 177=3+5+9+15+25+45+75.

The targeted checker verifies 30 distinct proper divisors, all maximal prime deletions, exact E, both raw intervals and the residue window. The same N already had a separate 12-divisor raw-band witness; this is a second, specifically CRT-forced representation, not a new odd weird candidate.

## A real residue-coverage limitation

Unrestricted primitive abundance and exterior no-supplier coprimality do not force A to cover every residue for every exterior base. In the same actual input take p=277. Every subset sum of Div(225) either omits or includes 225; the other eight core divisors total 178. Hence

    A⊆[0,178] ∪ [225,403],

so residues 179 through 224 modulo 277 are absent. This remains true regardless of which separate physical rows one later adds. It does not say that this input's forced c₀ is absent—in fact it is attained—or that every asymmetric row construction fails. It rules out the stronger step “primitivity and gcd(pqr,E)=1 imply complete raw core residue coverage.” Adding extra rows can alter the forced residue, so eliminating all such alternatives remains open.

The actual E criterion and residue argument are parity-independent; the even weird 70 cannot satisfy a physical hit. [Targeted checker](asymmetric-crt-actual-control.py) · [Output](asymmetric-crt-actual-control.out)
