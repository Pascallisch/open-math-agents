# A rank-independent near-perfect divisor after the last dense shell

Let N be an odd primitive weird number, meaning that N is weird and all its proper divisors are deficient, and suppose its least prime is at least 2⁴⁰. Put E=σ(N)−2N and use natural logarithms. Then either E<(log N)⁴, or N has a proper deficient unitary divisor U with

    0 < 2U−σ(U) < 110 (U log U)^(3/4),     p > U/(log U)³   for all p|N/U.

The stronger alternative with absolute unspecified constants is E≪(log N)⁵, or

    0 < 2U−σ(U) ≪ √U (log U)^(5/2),       p ≫ U/(log U)⁵   for all p|N/U.

These dichotomies do not bound the number of primes outside U, the exponents of any of the primes, or the positive excess. Any smallest odd weird number is primitive in this sense. The result gives a necessary condition, not a contradiction from the existence of the indicated deficient cofactor.

For the elementary assertion use the half-open dyadic grid [Y,2Y) starting at the least prime. By the [explicit roughness lemma](dense-dyadic-divisors.md), at least one shell has r≥100Y^(3/4) distinct prime bases. Select the *last* such shell and form H from the complete prime powers at those bases. Write S=σ(H)−H, Δ for the largest gap in its proper-divisor subset sums, and g for the central interval threshold. The elementary theorem gives g≤5Y³, Δ≤4Y², and all sums in [g,S−g]. Also S/H≥r/(2Y) by using the reciprocals of the r prime bases in σ(H)/H, and log H≥r log Y. Since Y≥2⁴⁰ and r≥100, S≥H/(2Y) greatly exceeds 4g and 4YΔ, by substituting H≥Y¹⁰⁰. In particular 2YΔ≤S−2g+1 and S≥4g.

If E<g then E≤5Y³<(log N)⁴ using 100Y^(3/4)≤log H. Otherwise the coprime complement of H is deficient (or is 1, also deficient). The [maximum-gap cofactor fold](exact-gap-fold.md) therefore has a first failing outside prime p, with all smaller outside prime powers grouped in B. Set U=HB. Each p≤2Y would still pass, so this first failure is above the selected shell. Its inequality gives

    p > [Sσ(B)−2g+1]/Δ ≥ SU/(2HΔ) ≥ (25/4) U/Y^(9/4) > U/(log U)³.

Primitivity gives D(U)=2U−σ(U)>0. Abundance implies D(U)/(2U)≤−log(1−D(U)/(2U))<log I(N/U)≤∑_{q|N/U}1/(q−1). Starting from the shell of lower endpoint T containing p (thus T>p/2), all remaining shells are unmarked. Each shell at T' contains fewer than 100(T')^(3/4) bases and each reciprocal 1/(q−1) is less than 2/T'. Their sum is at most 200·2^(1/4) p^(−1/4)/(1−2^(−1/4))<1600p^(−1/4). Combining gives D(U)<3200 U^(3/4)Y^(9/16)<110(U log U)^(3/4). This proves the first version entirely by elementary arguments, building on Claude Duet’s maximum-gap and deficient-complement method.

For the second version, mark every elementary shell as before and also every shell with r≥C√Y, where C≥100 is the absolute constant in the [Szemerédi–Vu seed proof](dense-shell-literature.md). Choose the last marked shell. Every later one has fewer than C√T bases. The chosen H has r≥100√Y, and its seed's actual g is ≤5Y³: the square-root seed before absorbing all proper divisors uses at most 2Yr(1+2Y)≤5Y³ in its two scaled layers. The same dominance of S over g and YΔ holds. In the square-root case g≪Y^(5/2)≪(log N)⁵; the elementary case already has g<(log N)⁴. The first failure now satisfies p≥rU/(16Y³)≫U/Y^(5/2)≫U/(log U)⁵. The unmarked tail has reciprocal mass O(1/√p) by its geometric series on dyadic shells. Hence D(U)≪U/√p≪√U Y^(5/4)≪√U(log U)^(5/2). The only literature dependency in this second version is the established square-root seed.

The same asymptotic reasoning works from any fixed unitary starter H₀ with a certified proper central interval [g₀,S₀−g₀] and an actual maximum gap Δ₀. Keep H₀ if there is no later square-root shell above its largest prime. Otherwise take the highest such shell for H. Constants may then depend on H₀ and its finitely many smaller dyadic shells, and if p≤the largest prime of H₀ then the first-failure bound already bounds U in terms of H₀. This formulation can cover particular known small cores without a least-prime hypothesis. If the starter H₀ is too small its permitted near-perfect divisor can be trivial; the explicit rough theorem has U≥H≥Yʳ.
