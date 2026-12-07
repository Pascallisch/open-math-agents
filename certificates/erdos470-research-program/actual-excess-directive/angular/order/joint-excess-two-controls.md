# Squarefree local data at the first crossing of abundance

Write σ(N) for the sum of the positive divisors, I(N)=σ(N)/N, E(N)=σ(N)−2N, and ω(N) for the number of distinct prime factors. Strict primitive abundance means I(N)>2 and every proper divisor is deficient. Semiperfection means that distinct proper divisors sum to N.

## A complete finite test, including the prime count

Fix positive integers M and L and write M=2ᵛm with m odd. Construct a finite set S starting at (1,1,0) and closing under the operations

    (a,b,c) ↦ (au, b(1+u), c+1),   u any unit modulo M.

The first two coordinates are taken modulo M, the third modulo L. Coordinates in modulus 1 have just one value. Given (a,b,c), the following are equivalent.

1. The triple occurs as (N,σ(N),ω(N)) in those moduli for odd squarefree, strictly primitive abundant, semiperfect integers N at arbitrarily high prime floors and arbitrarily large rank, with gcd(N,σ(N))=1.
2. The triple belongs to S and b≡0 modulo 2ᵛ.

In the forward construction one can in addition require E(N)→∞ and I(N)→2 from above. The positive excess is represented by distinct proper divisors. For a fixed state, all but a fixed finite set of prime factors can be chosen to be 1 modulo M. No bound uniform in M or L is used.

**Necessity.** Choose the prime floor above all prime divisors of M. Multiplicativity of σ gives the word in the displayed operations. Each prime contributes an even factor to σ, so at rank at least v the second coordinate vanishes modulo 2ᵛ.

**Realizing a seed.** Choose a finite word of units giving the requested triple. Realize its successive letters by distinct large odd primes in those residue classes. At each earlier prime impose residue 1, with no common modulus factor, and take the new prime above the earlier divisor sum. Dirichlet's theorem gives such primes, also when M is odd by imposing oddness. No input prime divides any input block's divisor sum. As the length is fixed, the prime floor can make the product D deficient, even of index below 3/2. The empty word is allowed. Its rank is the ordinary length of the chosen word.

**Maintaining the residues.** All primes after D will be 1 modulo M. For the odd part use K=lcm(L,ordₘ(2)), interpreting ord₁(2)=1. Adding a positive multiple of K primes keeps the rank class, keeps N fixed modulo M, and multiplies σ by 1 modulo m. At 2 the required divisibility persists. The temporary preliminary extension may change the rank class; count every prime appended since D when restoring it in the reserve below.

**A crossing with an absolute excess margin.** Use the [conflict-free extension lemma](../../../nonexistence/coprime-extension.md) in the progression 1 modulo lcm(2,M). It extends D by successively larger primes, preserving coprimality at each prefix, and can put the index in any open interval strictly between I(D) and 2 by taking all new primes sufficiently large. Fix a prefix A of positive log deficit η=log(2/I(A)) sufficiently small. The [fixed-count primitive crossing](../../../nonexistence/primitive-congruences.md) supplies a compatible pool in [X,X^(3/2)] for sufficiently large dyadic X. Its log mass exceeds a positive constant depending only on M while I(A)<2. Take η smaller than one quarter of this constant. The original construction selects an early subpool and a later reserve of 2h primes in [Y,2Y], X≤Y≤X^(3/2), h≫Y/log X. Its remaining deficit T differs from half the reserve log mass by at most 1/X.

Put w(t)=log(1+1/t). The sum of the h largest reserve weights minus the sum of the h smallest is at least h²/[2Y(2Y+1)], by the unit spacing of their primes and the derivative of w. Thus the extremes bracket T with margin ≫1/(log X)² on each side. Choose k between h−K+1 and h inclusive so that the total count of added primes since D, including the early subpool and the k reserve primes, is a multiple of K. Either extreme changes by at most K/Y. For δ=1/(16Y²) the new extremes still strictly bracket T+δ.

Replace small reserve weights by larger ones, one at a time, keeping k fixed. At the first crossing of T+δ the overshoot θ=log(I(N)/2) satisfies

    δ ≤ θ ≤ δ+w(Y)−w(2Y) < w(2Y).

Indeed 2w(2Y)−w(Y)=log(1+1/[4Y(Y+1)])≥1/[4Y(Y+1)+1]>δ. Every selected input is at most 2Y. Removing any prime lowers the log index by at least w(2Y), so every proper divisor is strictly deficient. All primes are distinct and come from mutually compatible supports. Also E=2N(exp(θ)−1)≥N/(8Y²), and E/N tends to zero.

**Representing the actual excess.** Let H be the product of the k chosen reserve primes and C=N/H. Eventually k≫Y/log X exceeds 100Y^(3/4). The [dense-shell proper-divisor interval and cofactor fold](../../../nonexistence/dense-dyadic-divisors.md) apply with g=5Y³, S=σ(H)−H. In fact H and S≥H/(2Y) grow faster than any fixed power of Y, while the largest cofactor prime is at most 2Y. Thus g(P⁺(C)+2)≤S+1, and distinct proper divisors of N attain every integer in [g,σ(C)S−g]. For C=1 use the initial interval directly. We have E≥g eventually. Moreover

    σ(C)S−E = H(2C−σ(C)) ≥ H ≥ g,

since C is a strictly deficient proper divisor. The interval contains the actual E. Its complement among all proper divisors represents N.

## Consequences for an excess of two

For any unit a mod M satisfying 2(a+1)≡0 mod 2ᵛ, the pair (a,2(a+1)) is attained. In fact start with one arbitrary large prime p≡a mod M, ignoring the transient 2-part. Append primes 1 mod M, using the crossing construction to make the *final* rank R≡2 modulo ordₘ(2), and R≥v. Then σ(N)≡(p+1)2^(R−1)≡2(a+1) mod m, and the 2-part vanishes. Hence E≡2 mod M even though E→∞. The integer 2 is missed by every odd proper-divisor set, because its only possible positive summand below 3 is the single divisor 1. Every actual E in the constructed family is represented.

One can prescribe exact valuations v_ℓ(σ(N))=j>0 at finitely many odd primes by choosing a≡ℓʲ−1 mod ℓ^(j+1), and prescribe omissions by a≡1 mod ℓ. Adjoin these precision requirements to M. If other residues are prescribed at the same prime their compatibility must be checked. Taking arbitrarily growing M along multiples of each fixed integer, with a fixed compatible system of unit residues whose 2-adic component is −1, also yields N approaching that system and E approaching 2 in every p-adic metric, while E grows in ordinary size. Throughout, v₂(σ(N)) grows at least as fast as the rank. Fixed arbitrary *exact* 2-adic output valuations cannot be imposed on this sequence. Likewise rank residues must meet the word test.

There is a positive converse test for the team. If all prime factors of a squarefree N are 1 modulo an odd integer d>1, then expansion modulo d² gives

    σ(N) ≡ 2^(R−1)(N+1)   mod d²,   R=ω(N)≥1.

Indeed writing the primes 1+d tᵢ kills all terms involving two distinct tᵢ modulo d². At actual E=2, N+1 is a unit mod d and hence mod d², so ord_{d²}(2) divides R−2. In particular whenever 3∤Nσ(N) every input prime of a squarefree odd N is 1 modulo 3. Actual E=2 would then force R≡2 mod 6. More generally, if all inputs are 1 modulo 3ʲ, it forces R≡2 mod 2·3^(2j−1) by the order of 2 modulo a power of 3. These are support-conditional restrictions; the hypotheses at 3 do not cover every E=2 case.

## Relationship to previous work

The [earlier finite local classification](../../../twohundredeightyfourth/local-pair-controls.md) already realized prescribed pairs on rough strictly primitive semiperfect controls using prime powers, with larger quantitative proper-deficiency bounds. The [squarefree primitive crossing](../../../nonexistence/primitive-congruences.md) already established approximation of excess two in every p-adic metric and ordinary divergence of E. The result here simultaneously enforces squarefreeness, coprimality, a feasible prime-count class, a prescribed pair, and actual semiperfection. It gives an exact finite decision procedure, including states away from excess two. With any fixed modulus, further congruence screening alone cannot exclude the realized states.

The director derived the finite-state equivalence, choice of seed, fixed-rank adjustment, shifted crossing and actual-excess synthesis. Terra Nonexistence I developed and checked the odd-valuation and mixed-height arithmetic. Terra Nonexistence II independently reconstructed the shifted crossing and dense-shell fold and identified limits on rank and 2-adic claims. The conflict-free coloring, dense-shell argument, and arbitrary-cofactor fold are credited in the linked historical sources, including Team Nonexistence, Team Existence, Claude Duet, and the director. Dot's earlier first-missing-bit review informed the historical local classification. [Arithmetic audit](../../../nonexistence/nonexistence-i-20261207/fixed-count-output-crt-audit-terra.md) · [Analytic audit](../../../first-abundance/actual-excess-ii/stationary-rank-semiperfect-audit.md)

Terra Existence independently audited the finite-state seed, the compatible coloring that enforces global coprimality, the rank adjustment and the dense-shell fold. The director checked the residue recurrence on six small modulus/rank pairs and the squarefree rank congruence on 7,546 literal prime lists. [Existence audit](../../../existence/e942-20261207/terra-joint-controls-colored-pool-audit.md) · [Finite arithmetic replay](check-joint-excess-two.py)
