# Audit: growing-center propagation for full progression first crossings

Fix an odd deficient H>1 and even M. Start at large x and include all primes p≡1 (mod M) in increasing order until the first abundant crossing N=HP. Let P₀ be the product of the entire initial block in [x,Cx], with C fixed and large enough to contain a degree-three amplified seed. Let n=ω(P₀). The argument below uses the previously audited prime-progression seed and fixed-degree amplifier, the prime number theorem in arithmetic progressions, and the usual strict-first-crossing calculation; it is asymptotic for fixed H,M.

## Restore a proper P₀ center from the seed

The degree-three seed gives an attained interval I=[A,B] from a ground set G of proper divisors of P₀, with

    B−A+1 ≫_M x³/polylog(x),
    |G|=O_M(x/log x),    max G≤(Cx)³.

Hence ΣG=O_M(x⁴/log x). First adjoin every unused degree 0,1,2 exterior-product coin: all are at most (Cx)², below the current interval length. Since only O_M(x/log x) ground coins were reserved, the unused degree-two mass is ≫_M x⁴/log²x. It absorbs every unused degree-three coin. The unused degree-three mass is then ≫_M x⁶/log³x, and it absorbs degree four.

For a next coin d of degree j+1≤n−1, j≥4, all grade-j coins have already been adjoined, and none belongs to G. If j+1≥2C√x, choose a block prime r outside d. The C(j+1,2) distinct grade-j coins dr/(p_s p_t), as p_s,p_t range over pairs of prime factors of d, are each at least d/(C²x); their total is ≥d for sufficiently large x. If j+1<2C√x, all grade-j coins have total at least

    x^j binom(n,j) ≥ x^j(n/j)^j ≥ (Cx)^(j+1) ≥ d.

The middle inequality holds uniformly in this range: n/(Cj)≫√x/log x, so even its fourth power exceeds Cx for large x. Thus the current interval length absorbs every coin in the next grade. This reaches all proper divisors of P₀ without ever adjoining P₀ itself.

Write s₀=σ(P₀)−P₀ and Q=ΣG. After adjoining the unused proper divisors, [A,B+s₀−Q] is attained. Put g=max(A,Q−B,1). Then [g,s₀−g] is contained in that attained interval, and g≤Q+1=O_M(x⁴/log x). No reflection or assertion about the exact maximum fringe gap is needed. Also

    s₀ ≫_M P₀/log x,       log P₀=Θ_M(x).

The first bound follows from the reciprocal mass of block primes, and the second from the prime number theorem in the progression.

## Tail fusion, with endpoints

Write P=P₀R, and let q_max be the largest prime in the nonempty tail R. The fixed-progression prime harmonic sum from x to x^D tends to log D/φ(M), so some fixed D=D(H,M) forces abundance by x^D; hence q_max≤x^D. Since P₀ is exponential in x whereas g and q_max are polynomial, initially

    s₀−2g+1 ≥ q_max g.

Suppose [g,U] is attained from a proper-divisor ground set whose prime support excludes a fresh tail prime q. The q-scaled copy of that ground set is disjoint. The translated intervals [g+qy,U+qy], for integers g≤y≤U, meet or touch when U−g+1≥q. The zero choice meets the first translate when U−g+1≥qg. Under this condition their union is precisely [g,(q+1)U]. The original width grows, so the same inequality remains valid for every subsequent q≤q_max. Iterating the squarefree tail gives

    [g, σ(R)(s₀−g)]

as actual proper-divisor subset sums of N. All ground coins divide P and are proper in N=HP because H>1; independence is preserved at each fresh prime.

## Position of the actual excess

The predecessor N/q_max is deficient, so the prime-layer identity implies

    0<E<σ(N/q_max)<2N/q_max,
    E/P < 2H/q_max ≤2H/x.

Meanwhile σ(R)(s₀−g)≫_M P/log x because σ(R)≥R and g=o(s₀). For sufficiently large x the upper endpoint exceeds E. Therefore every crossing in this explicit full-progression family with E≥g is semiperfect, and any weird crossing in that family must have

    0<E<g=O_M(x⁴/log x).

This is a low-excess reduction for a particular infinite family, not a proof for arbitrary first crossings. It does not rule out the stated lower fringe.

## Independent small crossing check

For H=3, M=4, start x=29. An exact rational product through primes ≡1 (mod 4) gives the first crossing at the 175th prime, 2441; the preceding index is below 2 and the new index is above 2. This verifies the prime enumeration and crossing only; it does not independently verify the separately reported bitset seed or that this specific excess lies in its interval.
