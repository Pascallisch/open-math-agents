# Audit: a height-sensitive pair of complete blocks

Let an odd weird N of excess E>0 be written N=AQR, with complete fresh blocks Q=p^a, R=q^b and p<q. If A is perfect, N is semiperfect. If A is abundant, E≥(σ(A)−2A)QR≥QR. Thus take A deficient, put S=σ(A), δ=2A−S, and T=min(Q,R). Doubly saturated abundance implies

    (2−δ/A)(p/(p−1))(q/(q−1))>2,

and hence p<4A/δ≤4A.

If b≥2, J=I(A)p/(p−1)q/(q−1)<15/4. The saturated excess numerator is a positive integer, and comparison with the actual blocks gives

    1 ≤ E(p−1)(q−1)/(QR)
        + J A[(q−1)/Q+(p−1)/R].

Because p<q=R^(1/b), Q,R≥T and N=AQR,

    1 ≤ E/T^(2−2/b) + (15/2)N/T^(3−1/b).

Thus T≪max(E^{b/(2b−2)},N^{b/(3b−1)}), with an absolute implied constant uniform in b≥2. In particular b≥3 gives T≪max(E^{3/4},N^{3/8}).

For b=1, let H=AQ. A perfect H makes N semiperfect. If H is abundant, E=q(σ(H)−2H)+σ(H)≥q+σ(H), so T≤E. Otherwise H is deficient. Put h=pδ−2A, nonzero because p∤A. Then

    (p−1)d(H)=hQ+S,       q=[σ(H)−E]/d(H).

If h<0, Q<S<2A and N≥AT² imply T³<2N, a stronger estimate than T⁵<8N². If h>0, q<Sp/h<2Ap<8A²; using A≤N/T² gives T⁵<8N². The two cases prove T=O(max(E,N^{2/5})) for arbitrary pair heights and arbitrary cofactor rank.

The possible near-extremal singleton case must have h>0; the negative case has exponent 1/3. In the b≥3 bound, exponent 3/8 is the weakest member and occurs at b=3. These are structural indications, not constructed extremizers or an odd-weird exclusion.

## Near-extremal consequences

Suppose along an unbounded sequence E=o(T) and T≥cN^(2/5) for some fixed c>0. The pair bound above gives T≍N^(2/5). The height-sensitive b≥3 estimate would instead give T=o(N^(2/5)), so b is eventually 1 or 2.

For b=1, H=AQ must be deficient: it cannot be perfect, and if abundant its unitary extension has E≥q≥T. The h<0 case gives T=O(N^(1/3)), so h>0. From T≤q<8A² and N≥AT², obtain A≍N^(1/5). Since QR=N/A and Q,R≥T, both Q,R are ≍N^(2/5).

For b=2, E/T=o(1). The exact saturated inequality has the two error terms bounded separately by JN/(Q²√R) and JN/(QR^(3/2)), with J<15/4. At least one is bounded below by a positive constant. Since Q,R≥T≍N^(2/5), either alternative forces both Q,R≍N^(2/5), and A=N/(QR)≍N^(1/5). The smaller block cannot be a singleton, because then Q=p<4A. Also H=AQ must be deficient: a perfect H is impossible for a weird N, and an abundant H gives E≥R(σ(H)−2H)≥R≥T. If h=pδ−2A<0, then Q<σ(A)<2A, contradicting the established scales; hence h>0.

The same smaller-singleton exclusion and h>0 conclusion also hold in the b=1 branch. If δ=2A−σ(A)=O(1), then p>2A/δ≫N^(1/5), whereas Q=p^a≍N^(2/5); thus a=2 eventually. These are necessary conditions on the stated near-extremal sequence, not a construction of such a sequence.
