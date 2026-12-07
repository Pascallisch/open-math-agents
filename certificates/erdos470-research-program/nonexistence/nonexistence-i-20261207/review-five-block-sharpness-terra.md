# Independent review of the no-supplier lower-endpoint construction

7 December 2026. Reviewed the director's sequence using the existing filtered five-block endpoint `terra-shift-filtered-endpoints.md` and the earlier `coprime-extension.md` coloring lemma. No census was started. The exact prime and divisor-sum factorizations were checked directly; the coloring/prime-distribution lemma is used as a cited input, not independently reproved in full here. No exact E942 solution or odd weird number is asserted.

Write

    G=317⁴·631,    X=105G/(104σ(G)),
    L=I(1091²)∏_{p∈{953,971,1061,1129}}p/(p−1).

The prior endpoint result gives L<X. The checked values are

    σ(G)=2³·11·79·311·2961121,
    σ(1091²)=1191373.

Each listed input base 3,5,7,157,317,631,953,971,1061,1091,1129 is prime, and the displayed product of the two divisor sums is coprime to their product. This is a finite exact factor check; no claim about any unknown candidate follows.

Let m=rad(105·157·G·1091·953·971·1061·1129), a fixed odd integer. For every integer a divisible by all ℓ(ℓ−1), ℓ|m, and each of the four bases p∈{953,971,1061,1129},

    σ(p^a)≡1 mod ℓ  for every prime ℓ|m.

If ℓ=p this is immediate; if p≡1 mod ℓ, it is a+1≡1; otherwise Fermat and the geometric-series formula give it. Therefore H_a=1091²∏p^a satisfies gcd(m,σ(GH_a))=1, with H_a→L in index as a→∞. The modulus m depends on the support, not on the varying heights.

Choose a_n→∞ through such multiples and choose a floor Y_n→∞ larger than 104 and every prime divisor of σ(GH_{a_n}). The prior coloring lemma, starting at A=1 and using the fixed reduced progression 1 mod m, supplies arbitrarily much multiplicative index from an increasing sequence of distinct fresh primes above Y_n with gcd(J,σ(J))=1 at every prefix. For each prefix J, every prime ℓ|m is coprime to σ(J), since each new j≡1 mod ℓ has j+1≡2 mod ℓ and ℓ is odd. Every new j is coprime to σ(GH_{a_n}) by the floor. Thus

    gcd(105·157·G H_{a_n} J, σ(G H_{a_n} J))=1.              (1)

Starting below X, stop at the first prefix with I(H_{a_n})I(J)≥X. Such a prefix exists by the divergent extension lemma. Equality cannot occur: a prime j|J exceeds 104, does not divide σ(GH_{a_n}) by the floor and does not divide σ(J) by no-supplier coprimality. Hence j does not divide 104σ(GH_{a_n}J), whereas it divides 105GH_{a_n}J. Therefore the crossing is strict. Deleting the last new prime leaves index below X, and its factor is at most 1+1/Y_n, giving

    X < I(H_{a_n}J_n) < X(1+1/Y_n).

Consequently log I(J_n)→log(X/L). Because all j≥Y_n,

    0≤Σ_{j|J_n}1/j−log I(J_n)
       ≤(1/(2Y_n))Σ_{j|J_n}1/j=o(1),

where the sums are bounded by the corresponding log product times 1+1/Y_n. Thus

    Σ_{j|J_n}1/j → log(X/L)
                  = 2.4369677355379176320… ×10⁻¹¹.          (2)

The rank of J_n grows at least Y_n times a positive constant, since the limiting reciprocal mass is positive. In particular it is unbounded. The J_n terms can be selected by the cited fixed-modulus prime-distribution and coloring procedure with each H_n held fixed before choosing its floor. The floors may depend on n and on the growing divisor sums; no uniformity in those changing integers is assumed.

This proves sharpness of the real reciprocal-mass cost at unrestricted rank subject to the listed output-coprimality condition. It does not imply that a true solution has a five-block prefix arbitrarily near L, that the exact shifted equation 104σ(GHJ)=105GHJ+157 holds, or that the resulting number is weird. The crossing ensures only the strict sign of that equation's left-minus-right side before the 157 shift; controlling the absolute integer residual remains a separate problem. The construction also does not assert strict primitivity or semiperfection.
