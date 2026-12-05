# An exterior prime forced by two fixed large powers

Fix distinct odd primes u,v. There are effective constants C,δ>0 such that for all sufficiently large a,b the divisors of H=uᵃvᵇ represent every integer in [C,floor(δH)]. This earlier proportional-interval theorem uses a finite Birch strip. Reduce δ if necessary so δ<1. The summands are then proper divisors of H. [Earlier proof](../fixed-complementary-support/README.md) · [Independent source and proof audit](fixed-support-review.md)

Let N=HM be a primitive odd weird number, with gcd(M,H)=1. When both selected exponents are sufficiently large, either its excess E is one of the finitely many positive integers missing from the unrestricted u,v divisor sums, or there is an exterior prime p with

    C(p+1)>floor(δH)σ(R)+1,

where R is the product of the full M prime powers at bases smaller than p. This is an actual prime gap after a growing cofactor prefix, uniform in the exponents and rank of M. The two initial prime powers may have arbitrarily different heights.

Begin from the identified centered integer range [C,U], U=floor(δH). If C(p+1)≤U+1, append the rows multiplied by p,p²,…,pᵉ, where pᵉ exactly divides M. At degree one the allowed offsets include zero and all pc with C≤c≤U. The previous interval meets its first translate and then all consecutive translates because C(p+1)≤U+1. At degree j the same comparisons follow from the previous endpoint U(1+⋯+p^(j−1)): in particular U(1+⋯+p^(j−1))−C+1≥p^(j−1)(U−C+1)≥pʲC. Hence the range reaches [C,Uσ(pᵉ)]. The rows are disjoint and proper. If every prime passes, the final upper endpoint is at least floor(δH)σ(M).

Write Q=min(uᵃ,vᵇ). Deleting one occurrence of the base of the larger prime power gives E<σ(M)σ(Q)≤(3/2)Qσ(M). Since H/Q is the larger power, sufficiently large selected exponents ensure floor(δH)>(3/2)Q. The final range reaches E whenever E≥C. Every value below C already represented in the unrestricted u,v sums also belongs to the actual H divisor sums after a finite threshold on a,b. This proves the stated alternative. At fixed u,v,C any such below-C membership can be checked using only monomials at most C.

For u=3,v=5 a stronger explicit initial profile holds at a≥3,b≥2. The proper H divisors miss only 2,7,11,22 and their reflections around s(H), with maximum gap two and central interval [23,s(H)−23]. The criterion here becomes

    2p > s(H)σ(R)−45

at some exterior prime unless E∈{2,7,11,22}. Indeed if all join then the full proper-seed rows through M supply [23,s(H)σ(M)−23]. One has s(H)≥(565/675)H and H/Q≥27, so that its upper endpoint exceeds (3/2)Qσ(M). The proper 3,5 rectangle, its exceptional values and the row-fold principle are prior work; the direct inequality with E above records their unrestricted arbitrary-excess consequence. [Earlier exact rectangle](fixed-support-review.md)
