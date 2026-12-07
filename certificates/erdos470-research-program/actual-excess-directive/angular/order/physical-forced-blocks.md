# Four first-width prime triples yield semiperfection over every compatible complete core

Take an odd deficient integer K, let D=2K−σ(K)>0, assume D divides K, and put S=σ(K)/D and A=K/D. Assume every Dj, 0≤j≤S, is a sum of distinct divisors of K. For each of the four values a=42,482,572,662, take S=(2a(a+46)+1383)/3, u=3S−14, p=u−a and z=u+a+46. Assume gcd(K,puz)=1. Then N=Kpuz is semiperfect at every compatible K. Each p,u,z is prime and their normalized excess is e=S+3409. The [integer verifier](physical-forced-blocks.py) checks those facts by trial division and multiplicativity; the printed row totals are in the [replay](physical-forced-blocks.out).

These are the four numerical prime triples singled out by Nonexistence I in its [first-width argument](../../../nonexistence/nonexistence-i-20261207/first-width-actual-excess.md). They meet its necessary numerical conditions. They do not exhaust all prime triples at this width.

## Why the same certificate works at arbitrarily large core height

The identity S=2A−1 makes σ(K)=DS odd; hence the odd integer K is a square. In particular every prime with odd valuation in A divides D. If d divides D, each c dividing Ad yields a physical divisor cD/d of K. Place such a divisor in any one of the six exterior rows with multiplier p,u,z,pu,pz,uz. Different rows are disjoint by coprimality. Distinct coefficients in the same row remain distinct, every listed divisor is proper in N, and the unit row is still available. Thus if a listed selection of row terms gc totals dV, it represents DV. The core supplies the balance D(e−V) whenever 0≤e−V≤S. Complementing inside the proper divisors then represents N.

For a=42,482, the exponent of 19 in A is odd, so d=19 works directly as in the [previous two certificates](fractional-lift.md). At a=572,662 the factorizations are A=11·10733 and A=47·3329, respectively. In either case write A=ℓr with the displayed smaller prime ℓ. Since K is square, ℓ and r divide D. At exact height vℓ(K)=2, multiplicativity gives ℓ²+ℓ+1 dividing σ(K)=DS. This factor is coprime to S in both cases. Thus 133 divides D when ℓ=11, and 37 divides D when ℓ=47 because ℓ²+ℓ+1=2257=37·61. At every greater height, vℓ(K)≥4, hence ℓ³r divides D. These alternatives exhaust the exponents. This applies the earlier [forced-core split](../forced-core.md) with the unit-row completion.

| a | Forced denominator d on this branch | Exterior contribution V | Unit-row balance e−V |
|---|---|---:|---:|
| 42 | 19 | 5,582 | 752 |
| 482 | 19 | 53,750 | 119,784 |
| 572 | 133 at height two | 127,876 | 111,658 |
| 572 | 14,285,623 at higher heights | 48,137 | 191,397 |
| 662 | 37 at height two | 76,117 | 240,217 |
| 662 | 345,626,767 at higher heights | 102,926 | 213,408 |

The actual lists are literal data in the verifier. For example, the four terms at a=572 and height two have numerator p+11u+z+11z. Each is a distinct proper divisor after the common scaling. At the higher heights mixed rows pu, pz or uz supply divisors unavailable on singleton rows.

Nonexistence I found the original prime triples. The director constructed the six selections and the exhaustive height split. Nonexistence I separately recomputed the primes, the normalized excesses, the divisor and distinctness tests, the exhaustive split and all six balances. Existence of any compatible K is unnecessary for these implications. Incomplete core digits and other prime triples remain open. External referee review of this result is outstanding.
