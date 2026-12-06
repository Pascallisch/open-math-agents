# Complementary-row transfer and a distributed-rank obstruction

Let N=HU be odd strictly primitive abundant, gcd(H,U)=1, with H>1 deficient. Write δ=2H−σ(H)>0 and E=σ(N)−2N. There is no restriction on the sizes, separations or exponents of the prime factors of U.

## Exact transfer to the actual excess

For each d|U with d<U, form the disjoint lower row

    R_d={de:e|H}.

All its members are proper divisors of N. Their total over all lower rows is

    L=σ(H)(σ(U)−U)=δU+E.                                  (1)

Consequently, **any** representation of δU as a sum of distinct coins from the lower rows transfers to a representation of the actual E: simply take its complement within the lower rows. Conversely, an E representation using only these lower rows complements to a δU representation. Either certificate provides a point in A_p∩B_p for every p|N, by splitting its chosen divisors according to p-divisibility. This transfer uses the actual first-crossing excess and needs no neighboring-multiplier or density assumption.

For a selected set V of divisors v|U, v>1, the exact seed condition is

    δ = Σ_{v∈V} t_v/v,       t_v∈S(H),                      (2)

where row d=U/v is used and t_v is its chosen coefficient sum. A solution to (2) is a directly checkable additive certificate. Failing it for a selected family V excludes that seed only, not semiperfection.

## What strict primitivity forces a seed to cover

Write r^a||U. In any lower-row representation of δU, at least one used row multiplier must be indivisible by r, equivalently its denominator v=U/d must contain the **full** prime power r^a. Otherwise every selected coin is divisible by r. Divide the representation by r. Its coins lie in the lower rows of H(U/r), and represent δ(U/r). But the total of those lower rows is

    σ(H)(σ(U/r)−U/r)=δ(U/r)+E(N/r).

Strict primitivity makes E(N/r)<0, so that total is smaller than the represented positive sum, a contradiction.

Thus the supports of the selected denominators in (2), counting a prime only when its full U-prime-power is included, must cover all prime bases of U. In particular, if every allowed denominator contains full powers of at most k distinct bases, at least ceil(ω(U)/k) nonzero rows are required. This is a genuine obstruction to uniformly bounded-row complementary seeds when ω(U)→∞; it is not an obstruction to an unbounded-row seed or to semiperfection.

## Exact failure of codimension-one-only seeds

Suppose the proposed family uses only v=r for primes r|U (rows U/r).

* If U has any repeated prime r^a, a≥2, none of these denominators contains the full r^a. Strict primitivity therefore rules out the seed outright.
* If U is squarefree, (2) has pairwise coprime prime denominators. Reducing after clearing denominators shows each t_r is divisible by r, say t_r=k_r r with k_r≥0 integers. The cover condition forces every k_r≥1, and (2) becomes Σ k_r=δ. Hence such a seed is impossible whenever ω(U)>δ. When ω(U)≥2, strict primitivity also gives H r deficient, i.e. δr>σ(H), so k_r<δ for every r.

For fixed H and a distributed-block sequence with max_{r^a||N} r^a=N^{o(1)}, ω(U) tends to infinity. Thus the codimension-one proposal eventually fails; higher-codimension denominators or an unbounded family of rows are a necessary replacement for this dual certificate. No assumption that δ remains bounded is made when H varies.

## Actual first-crossing control

Take N=15015, H=105, U=143=11·13. Here σ(H)=192, δ=18 and E=2226. Every prime-direction predecessor is deficient. Equation (2) has the exact solution

    18=77/11+143/13,
    77=1+5+15+21+35,
    143=105+35+3.

Therefore δU=13·77+11·143=2574 and L=192(1+11+13)=4800; complementing those two row subsets gives E=2226. For p=13 this yields t=192−77=115 and E−13t=731=192+11·49, both in the required rows. This is a verified semiperfect control, not a weird candidate. With the same N but H=3, U=5·7·11·13 and δ=2, codimension-one-only seeds are impossible because ω(U)=4>2; indeed all four exterior primes exceed σ(3)=4.

The theorem gives an exact scale transfer and a falsifiable structural barrier. It does not show that any admissible high-codimension seed exists in every distributed-block first crossing, nor does it prove a positive count margin.
