# Fixed-order sieve in the v₂(a+1)=1 branch

Suppose 8633V−8064σ(V)=1, gcd(V,906465)=1, and V=r^aW² with r the unique odd-exponent prime and m=a+1≡2 mod4. Set A=8633=89·97. Let D be a fixed set of distinct positive odd integers containing 1, all dividing m. Define

    g = #{d∈D : d>1 and 89·97 ∤ d},
    κ = 1 + (|D|+g)/2.

Then possible prime bases r≤X have cardinality O_D(X/(log X)^κ), with the fixed constants also depending on A. In particular D={1,3} gives exponent 5/2. The input is the exact output condition that Ar is a square modulo every odd prime dividing σ(V); the statement is conditional on the unique-kernel form and the specified divisors of m.

For each sieve prime p outside a finite exceptional set dividing 2A∏D, a nonzero r of exact odd order d>1 modulo p makes p|Φ_d(r)|σ(V) and (r/p)=1. Therefore χ_A(p)=−1 forbids all φ(d) such residue roots. A nonzero r of exact order 2d gives p|Φ_{2d}(r); because d is odd, (r/p)=(−1/p), so χ_{−A}(p)=−1 forbids all φ(2d)=φ(d) such roots. This applies also to d=1, giving order two; the odd order-one term is omitted since Φ₁(r) is not a mandatory sigma factor. Any two distinct tested orders have disjoint root classes, and none is zero. Add residue 0, which is forbidden for a candidate prime r larger than the sieve cutoff. Only odd output primes are discussed; 2 can divide Φ₂(r).

For each d>1, χ_A has primitive conductor 89·97, so its restriction to p≡1 mod d is nontrivial precisely when 89·97∤d. By fixed-modulus prime number theory, the forbidden odd-order root contribution has mean 1/2 in those cases and zero otherwise. χ_{−A} has primitive conductor 4·89·97 and its restriction to p≡1 mod 2d is always nontrivial because d is odd and 2d has only one factor of 2; each even-order contribution has mean 1/2. Thus for the number ν(p) of deleted residue classes,

    Σ_{p≤z} ν(p) log p/p = κ log z + O_D(1),   ν(p)=O_D(1).

After discarding finitely many small p where ν(p)≥p, the standard fixed-dimensional Selberg upper-bound sieve, applied with z=X^θ for a sufficiently small fixed θ, yields the displayed count. Candidate primes r≤z, temporarily removed by the zero-class sieve, can be restored at cost O(z). Fixed-modulus Dirichlet/Mertens estimates and the standard Selberg upper-bound theorem are the needed analytic inputs; no uniformity in a growing set D or growing d is asserted. For individual nonprimitive output factors at primes dividing d, the preceding sieve deliberately discards those finitely many primes; no special factor-order analysis is needed for the estimate.
