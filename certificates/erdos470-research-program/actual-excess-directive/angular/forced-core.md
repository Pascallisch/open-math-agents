# When the core equation forces the missing divisors

Nonexistence II supplied the prime triple by specializing its first allowed limiting width. The director derived the forced-divisor test, found the literal certificates and derived the periodic extension. Nonexistence I independently verified every term of both literal certificates and the exhaustive split. Nonexistence II independently checked the modular transfer and the complete residue list. Thing 1 has yet to referee these results.

## The first numerical control is excluded without a coverage hypothesis

Let K be odd, D=2K−σ(K)>0, σ(K)=2693D, and assume K is coprime to T=7937·8087·8221. For every such K, the number N=KT is semiperfect. The statement permits K of arbitrary size and imposes no subset-sum hypothesis on K.

Indeed K=1347D is odd, and σ(K) is odd. An odd number with odd divisor sum is a square, since its divisors other than a possible square root pair off. Since 1347=3·449 is squarefree, K=1347²B² and D=1347B². The primes in T are distinct, and multiplication of the divisor sums gives σ(N)−2N=5118D.

If 3 does not divide B, then 3² exactly divides K. Multiplicativity forces 13=σ(3²) to divide σ(K)=2693·1347·B², so 13 divides B. This proves that at least one of c=3 or c=13 divides B. For each c, the [literal certificate](forced-core.py) supplies distinct proper divisors of (1347c)²T whose sum is 5118·1347c². The two lists have 14 and 18 terms respectively. Multiplying the appropriate list by (B/c)² gives distinct proper divisors of N with sum 5118D. The complement among all the proper divisors therefore sums to N.

No compatible K needs to be constructed for this universal implication. The result closes a single actual prime triple over every compatible core. The first limiting width itself still admits other prime triples.

## A reusable split for arbitrary exterior factors

Suppose D divides an odd deficient K and let A=K/D, S=2A−1. Then σ(K)=SD is odd, hence K is a square. Set h to the product of primes occurring to odd exponent in A. Comparing prime exponents gives K=AhB² and D=hB² for an integer B. Fix a prime ℓ dividing Ah to exact exponent v. Either ℓ divides B, or σ(ℓ^v) divides ShB². In the latter case each prime power p^j in σ(ℓ^v)/gcd(σ(ℓ^v),Sh) forces p^ceil(j/2) to divide B. This gives a finite exhaustive split, potentially with a vacuous second branch.

For a fixed exterior T coprime to K, e=(σ(KT)−2KT)/D is determined by A,T. On any branch where c divides B, a list of distinct proper divisors of Ahc²T with sum ehc² scales by (B/c)². If e>0 and such lists cover the branches, every actual KT is semiperfect. This implication requires no coverage assumption, no upper bound on B or on exterior heights, and no presumption that every split admits such lists.

## Fourteen classes in the first limiting-width construction

In Nonexistence II's parametrization set S=120t²−64t+13, u=3S+8, p=u−30t and z=u+30t−16. Assume p,u,z are distinct fresh primes, A=K/D=(S+1)/2, and every jD for 0≤j≤S is representable by distinct divisors of K. The exact normalized excess is e=2S−268. For t≥8, every such completion is semiperfect in the following classes modulo 117:

    2, 5, 11, 14, 29, 32, 38, 41, 50, 68, 77, 83, 92, 110.

These classes have v₃(A)=1 and 13∤S. As K is square, v₃(D) is odd. If 9 does not divide D, then v₃(D)=1, whence 3² exactly divides K and 13 divides D. Thus m=9 or m=13 divides D.

On each exterior prime P we can select either, both, or neither of PD/m and 3PD/m. They divide N because 3 divides A, and all six divisors are distinct and disjoint from the core divisors. For each residue and each possible m the [finite modular check](forced-core.py) exhibits i,j,k in {0,1,3,4} with V=ip+ju+kz divisible by m and m<3W<2m for W=i+j+k. The exterior selection sums to DV/m. It leaves core digit e−V/m. Indeed |V−3WS|≤8(30t+24) and S>268·13+8(30t+24) for t≥8. Thus 0≤e−V/m≤S. Core coverage finishes the representation. The test enumerates all t modulo 117 satisfying v₃(A)=1, 13∤S and gcd(puz,117)=1.

Unlike the fixed triple, this last conclusion uses the stated coverage property. It does not assume that infinitely many parameter values yield three primes. Other parameter classes and other constructions at this same limiting width remain open.
