# Odd weird numbers of small absolute excess must be primitive

Let e=σ(N)−2N. If an odd weird N has e≤130930734141595, every proper divisor of N is deficient. This is an absolute-excess cutoff, independent of the size of N. It follows from the divisor identity below and Fang’s reported exhaustive search. This reference matters: Fang excludes odd weird numbers M<10²⁸ only when σ(M)−2M<10¹⁴ in that larger range. Both strict inequalities will apply to M.

Suppose an abundant proper divisor exists. Choose an odd prime p so that M=N/p contains it; M is then abundant. A perfect or semiperfect proper divisor of a weird integer is impossible by scaling, so M is weird and k=σ(M)−2M≥2. Indeed e=1 is always an available omission. Write M=pᵃH with (H,p)=1, allowing a=0. Taking the difference of the divisor sums at adjacent powers of p gives the two exact identities

    e = pk+σ(H),
    e−k = pᵃ D,       D=pσ(H)−2(p−1)H.

Thus D is a positive integer and H< pσ(H)/(2(p−1)). In particular

    M < p(e−k)(e−pk)/(2(p−1)D).

If D≥2, this is <3e²/8 since p≥3. If D=1 then σ(H) is odd, so H is an odd square. Reduction modulo p gives 2H≡1 (mod p), which requires 2 to be a quadratic residue. This rules out 3 and 5, hence p≥7. In this case M<7e²/12. Consequently M<7e²/12 in both cases. The integer cutoff above is floor(sqrt(12·10²⁸/7)); also k<e/3<10¹⁴. Fang’s Theorem 1.2 now makes M semiperfect, a contradiction. If the only nondeficient proper divisor were perfect, it would already represent N by scaling. [Fang, Theorem 1.2](https://arxiv.org/pdf/2207.12906#page=2)

For every excess in this range it is therefore valid to apply any primitive-only restriction directly to every odd weird candidate. In particular its reduced abundancy denominator exceeds the entire verified census interval. This does not exclude all such candidates. At e=2 the primitivity conclusion also follows from Li, Ma and Zhang, Proposition 2.1.

The underlying cubic height bound for imprimitive near-perfect numbers is classical. Our identities also yield 4k·pH≤(pk+H)²≤e² and pᵃ≤e−k, giving N<e³/8. Cohen's corollary to Theorem 2 gives the stronger N<2(e+1/2)³/27 in this setting. The improvement used in the Fang application is to bound the specific weird predecessor M instead of N. The director derived the divisor identities and effective predecessor bound, Team Existence identified the use of Fang’s second theorem, and the director and literature scout independently obtained the square-residue factor 7/12. [Cohen, Corollary to Theorem 2, p. 128](https://doi.org/10.1017/S1446788700019819)

A finite way to enumerate possible imprimitive inputs at prescribed e follows from the same identities. Loop over k≥2 with 3k<e and primes p satisfying pk<e. For each a≥0 with pᵃ dividing e−k, set D=(e−k)/pᵃ and H=[p(e−pk)−D]/[2(p−1)]. Retain only positive odd integral H coprime to p with σ(H)=e−pk. Check the original abundances and distinct-divisor sums for each returned N=p^(a+1)H. This finite reduction enumerates every imprimitive odd weird possibility at that e and generally returns semiperfect controls as well; it provides no cap on primitive candidates.
