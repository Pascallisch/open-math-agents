# Exact two-terminal size obstruction and a uniform moving-base tail

Internal existence note, using the prior certified trap H and repeated prime t. The director previously used sum congruences and global size for other fixed prefixes; this note applies that method to the certified Ht² prefix from the all-moduli control and gives an explicit moving-t tail. It is not an exclusion of other terminal shapes or arbitrary additional blocks. No large search or factorization is used.

Let G be a fixed deficient prefix, C=104σ(G), D=105G, d=D−C>0, with gcd(C,d)=1. Any positive integer terminal solution

    C(r+1)(s+1)=D r s+157                            (1)

satisfies

    (dr−C)(ds−C)=K=CD−157d,                          (2)
    r+s ≡ 157 C^(−1)−1 (mod d).                      (3)

The exact equation makes dr−C>0 and ds−C>0 when C>157. If r≤s, (2) gives r≤floor((C+√K)/d); also r≥floor(C/d)+1. The actual s=(C(r+1)−157)/(dr−C) decreases with r because K>0. Thus the endpoint r_min supplies an integer s_max. Comparing the least nonnegative residue in (3) with r_max+s_max is a complete obstruction when the former is larger.

For the certified prime t=1000000000000000079 and physical G=Ht², the replay assembles the actual σ(G), proves t prime by the inherited Pocklington certificate and checks both project gcd filters. The exact endpoints are

    r_min = 345994155362372,
    r_max = 691988310724744,
    s_max = 1400951115703357728402818577663,
    r_max+s_max = 1400951115703358420391129302407.

The least nonnegative residue of r+s from (3) is

    74897803046461003662789858619396986809391316269560216290319202346860043050,

which exceeds that sum bound. Hence there are no positive integer r,s at all, even without primality, freshness, oddness or gcd requirements. The related Möbius note proves actual prime controls modulo every fixed modulus, but those controls need not satisfy the simultaneous global size constraints required by exact equality; there is no contradiction.

## An explicit uniform large-t exclusion

Let A=104σ(H), B=105H, d₀=B−A>0, and write

    r₀=floor(A/d₀)+1=345874484812138,
    h=d₀r₀−A=5783931430973412785856937136514435994,
    M=ceil(8A/d₀)+ceil(4A(r₀+1)/h)+2
     =8396852646791836614210653697214.

Exact arithmetic gives gcd(A,d₀)=1 and M<d₀. For every integer t≥10^99 and every integer a≥1, consider the purely algebraic shape

    A(1+t+...+t^a)(r+1)(s+1)=B t^a r s+157.      (4)

There are no positive integer r,s. In particular no prime t in this range can complete the physical shape Ht^a rs with two fresh singleton primes, for any exponent a. The claim does not require r,s to be prime and does not assert anything about other supports.

To prove it, set V=1+t+...+t^a, C=AV, D=Bt^a and d=D−C. The elementary bound V−t^a≤t^a/(t−1), together with the checked inequalities at t₀=10^99, gives uniformly for t≥t₀ and a≥1

    d ≥ (d₀/2)t^a,
    dr₀−C ≥ (h/2)t^a,
    C ≤ 2A t^a.

At any hypothetical solution order r≤s. Since C/d>A/d₀, one has r≥r₀. Formula (2), the inequality sqrt(CD)<C+d/2, and decreasing s(r) yield

    r < 8A/d₀+1/2,   s < 4A(r₀+1)/h,
    0 < m=r+s+1 < M < d₀.                          (5)

Reduction of (4) modulo d says mC/d−157/d is an integer. Meanwhile

    0 < C/d−A/d₀
      = AB(V−t^a)/(d d₀)
      ≤ 2AB/[d₀²(t−1)].                            (6)

The replay checks (t₀−1)d₀>4MAB and t₀>628. Hence (5)–(6) imply

    |mC/d−157/d−mA/d₀| < 1/d₀.

But gcd(A,d₀)=1 and 0<m<d₀, so mA/d₀ has distance at least 1/d₀ from every integer, contradiction. This argument is uniform in a and uses the same integer t bound for all heights.

The companion replay verifies all constant inequalities and includes a planted exact height-two shift-157 equation (A,B,t,r,s)=(967,1385,5,11,17), checking the factorization and residue formula without claiming it is physical E942.
