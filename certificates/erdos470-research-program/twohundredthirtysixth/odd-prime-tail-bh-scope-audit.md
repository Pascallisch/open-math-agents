# Scope audit: M=2 Baker–Harman supplier closure

Assume the separately audited Baker–Harman dyadic statement: for large Z, ≫Z/log Z primes p∈[Z,2Z] have a prime factor r>Z^0.677 of p+1. Also assume the previously audited progression-block interval/fusion result, including its O_H(x⁴/log x) low-excess fringe. This note checks only the application and arithmetic, not those inputs.

For fixed odd deficient H with I(H)<677/500=2·0.677, choose

    1/0.677 < D < 2/I(H),      2Z=x^D.

The reciprocal prime theorem implies that the index through all odd primes from x to x^D tends to I(H)D<2, so this complete block occurs before the first abundant crossing. Each Baker–Harman supplier p lies in that block. Its factor r satisfies r>Z^0.677>x for all sufficiently large x. Since p is odd, p+1 is even and exceeds 2, so any prime factor r>Z^0.677>2 is strictly less than p; hence r also lies in the block and is distinct from p.

One r can serve at most O(Z^0.323) suppliers: p+1=jr≤2Z+1 gives O(Z/r)=O(Z^0.323) possible integers j. Thus there are ≫Z^0.677/log Z distinct r. Every one divides both the crossing N and σ(N), since the exterior factors are singleton primes. Their product is at least exp(Ω(Z^0.677)), divides the positive E=σ(N)−2N, and eventually exceeds every fixed polynomial in x. This contradicts the previously established O_H(x⁴/log x) fringe for a non-semiperfect crossing.

The numerical condition is strict: such a D exists exactly when I(H)<2·0.677=677/500. This includes H=3, H=5, and every odd prime H, since I(H)=1+1/H≤4/3<677/500. It also includes H=1, whose index is 1. In the H=1 case, exterior row coins remain proper: each has a proper P₀ divisor as its old factor, so multiplying by any tail divisor never produces N=P₀R itself. The first crossing is still strictly primitive abundant by fresh-prime deletion, with no old-prime direction to check.

This verifies the asymptotic closure for the specified full consecutive odd-prime tail, conditional on the cited inputs. It gives no result for a thinned tail, the equality boundary I(H)=677/500, or arbitrary odd first crossings.
