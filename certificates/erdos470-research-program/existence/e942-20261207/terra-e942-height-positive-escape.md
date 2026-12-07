# Positive height escape and the fixed-modulus question

Internal existence checkpoint. This note tests the director's fixed-prefix positive-terminal modulus argument against free earlier heights. It uses the already certified trap H and t, the director's positive-pair lemma in `actual-excess-directive/angular/order/positive-two-terminal-congruence.md`, and the team's bounded-rank spectrum result. It neither proves nor disproves a single common modulus for all varying earlier heights.

With a fully specified deficient prefix F, the positive-pair theorem supplies a finite M(F) detecting equality of R=104σ(Frs)−105Frs with 157 on positive R and genuine terminal primes. If earlier exponents vary, the proof's factors C(r+1)−157, with C=104σ(F), change and grow without bound; taking the least common multiple of the displayed per-prefix moduli does not provide a finite uniform modulus. This is a limitation of that proof, not a proof that some different common modulus cannot exist. Likewise the all-moduli controls for a fixed prefix can be chosen with negative residual; they do not refute a positive-only modulus.

A concrete physical fixed-rank escape shows that positivity and coprimality alone do not bound earlier exponents. Let H be the physical trap, t=1000000000000000079, r=1093, and set A=104σ(H), B=105H. All three new primes t,r,q=68581 in this note are certified prime; t uses the inherited Pocklington certificate. Exact arithmetic gives

    B(t−1)−At > 0,
    A(r+1)−Br = 35104367391582144415445072311424591803008735504335651 > 0.

Therefore every prefix Ht^e is deficient, including its saturated limit, while adjoining r already makes the index exceed 105/104 for every e≥1. Let ℘ be the prime divisors of 105·157·H·r·q and take e to be any positive multiple of

    L=lcm{ℓ(ℓ−1): ℓ∈℘}
     =4969033592400613817972717014461008702950048187153102581071704113814167481236080.

All palette primes are coprime to t. The geometric-sum identity gives t^e≡1 and σ(t^e)≡1 modulo every ℓ∈℘. Hence these unbounded even heights preserve the seed/input/output gcd conditions through Ht^e r. Choose any fresh prime s>σ(Ht^e r) with s≡1 mod 105·157·Htr; Dirichlet supplies arbitrarily many. The true Q=Ht^e r s then satisfies gcd(Q,σ(Q))=gcd(σ(Q),105·157)=1. Its actual R is positive, in fact

    R=[104σ(Ht^e)(r+1)−105Ht^e r]s+104σ(Ht^e)(r+1)>0.

Thus there are infinitely many genuine positive controls with this fixed 14-base support size and e→∞. They are not exact E942 solutions and the arithmetic supplies no common congruence R≡157 across the whole family.

Indeed this particular height progression is excluded by one small fixed modulus: q=68581 divides Br−A(r+1), is coprime to t, and

    A(r+1)−157 ≡ 45269 (mod q).

For every such height and every integer s, the literal residual R−157 is therefore 45269 mod q. This rejects the selected positive escape rather than proving a positive modular escape for every modulus. The script checks the 79-digit step L and these relations by modular powering, without constructing enormous prime powers.

The proposed saturation-equality escape also fails at fixed rank under E942 support: the existing bounded-rank abundancy-spectrum proof shows 105/104 is not in the closure. If a fixed base saturates, its largest saturated prime divides the numerator but not 105, the smaller saturated denominators, or the distinct finite-block denominators. With no saturation, the limiting finite input is odd and cannot have reduced even denominator 104. Thus a positive fixed-rank gap exists, though its effective size is not supplied. This does not itself settle the common positive modulus: unbounded positive residuals remain possible, as above, and for unbounded rank the fixed-rank gap is not uniform.
