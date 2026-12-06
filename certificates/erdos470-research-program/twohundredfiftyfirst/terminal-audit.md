# Audit: exact terminal deficit factorization

Let N=Hq^a, q∤H, δ=2H−σ(H), and E=σ(N)−2N>0. Put S=σ(H) and K=qS−2H(q−1). Then K>0 and

    K σ(q^{a−1}) = δ+E,
    2H = K σ(q^a)−Eq.

The first equation follows by expanding δ+E and using σ(q^a)−1=qσ(q^{a−1}); the second is the definition of K. Conversely these equations reconstruct the exact excess when the reconstructed H is positive odd, q∤H, and σ(H)=2H−δ. For fixed δ,E, every repeated terminal block a≥2 satisfies σ(q^{a−1})|(δ+E), q+1≤δ+E and q^{a−1}≤δ+E. This is a finite list independent of the rank or size of H.

For δ=10,E=6, the only repeated-block candidates are (q,a,K)=(3,2,4),(7,2,2). The first reconstructs H=17, but σ(17)=18 gives deficiency 16, not 10. The second reconstructs even H=36. Thus no odd H occurs. At a=1, K=16 and the equations reduce to

    H=5q+8,      σ(H)=10q+6.

The further assertion q≡1 mod 3 requires the coprimality setting of R250 (or an equivalent exclusion of 3|gcd(N,σN)). Indeed q≡2 mod 3 forces 3|H and 3|σ(q), contradicting that coprimality; q=3 would give H=23 with the wrong divisor sum. The two displayed singleton equations alone do not yield q≡1 mod 3 by this argument.

In the all-odd-height, E=6, coprime setting with P⁺(N)≤x^B fixed B and x=P⁻(N)→∞, R250 gives ω(N)≫x^4.22. For a singleton q, H=N/q≥x^{ω(N)−1}, whereas H=5q+8≤5x^B+8. Thus fixed δ=10 cannot persist at large x in this conditional family. More generally fixed δ,E give H=((δ+E)(q+1)−Eq)/2 for a singleton and hence the same polynomial-versus-rank contradiction when the coefficients are positive. This does not bound rank in the absence of the stated profile and spread conditions.

## Repeated-block cofactor size

Assume δ>0, put A=δ+E, and suppose a≥2. The exact identities also give 2H=qδ+K and K(q+1)≤A. Thus q∈[3,A−1] and

    2H ≤ δq+A/(q+1) ≤ δ(A−1)+1.

The last step is convexity: the endpoint at A−1 dominates the endpoint at 3 by (A−4)(δ−1/4)≥0. If 4|S, then 4|K, so q≤A/4−1 and the same convexity argument gives

    2H ≤ δ(A/4−1)+4.

Here A≥16 and the endpoint difference is (A/4−4)(δ−1)≥0. In particular, with bounded E, δ=o(√H) excludes a repeated single-block completion. It does not exclude a complementary product with several distinct terminal bases.

For E=6 and gcd(N,σ(N))=1, suppose additionally 3∤δ. Then 3∤Nσ(N). A base q≡−1 mod 3 cannot have odd a, and if a is even then σ(q^a)≡q^a≡1 mod 3, which would force δ≡0. Hence q≡1 mod 3; reducing the exact equation and using 3∤δ then gives a≡1 mod 3. If a is odd and ≥2, a≥7. With 4|S, K≥4 and σ(q^{a−1})≥q^6, giving δ+6≥4q^6. These refinements use all the displayed hypotheses.
