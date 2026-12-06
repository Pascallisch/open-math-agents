# Audit: deficient deletion from the first polynomial boundary

On any of the three R258 parameter lattices, suppose H is a positive odd integer with σ(H)=2H−10. For an exact prime power r^a‖H, let M=H/r^a and d=2M−σ(M). Since H is deficient, its proper divisor M is deficient. The terminal factorization with signed excess −10 gives

    (2M−rd) σ(r^{a−1}) = d−10.

The coefficient cannot vanish because r∤M and r is odd. Hence d≠10. For any fixed bound on d, the repeated case a≥2 has σ(r^{a−1}) dividing one of finitely many nonzero integers d−10; this bounds r,a, and the identity then bounds M.

For a=1, elimination of r gives

    (4M+10−d)² = 8dH+(10−d)².

The R260 exact resultant computation for the primitive polynomial A(t)=25H(t) has strictly alternating coefficient signs and positive leading coefficient. Thus Res(A−z,A′)>0 for z≤0: every polynomial 8dH+(10−d)², d>0, is squarefree of degree 7. Each corresponding hyperelliptic curve has genus 3, so Siegel's theorem gives finitely many integer lattice parameters for each fixed d. This finiteness is not claimed uniformly in d or effectively from Siegel's theorem alone.

The irreducible degree-7 H polynomial and the Thue–Mahler theorem imply that, on any unbounded exact parameter sequence, the largest prime factor r of H tends to infinity: otherwise H-values would be supported on a fixed finite prime set. For a full deletion of such r, I(M)=I(H)/I(r^a) tends to 2. The fixed-d argument above then forces d→∞, since each bounded d permits only finitely many parameters.

On the t≡2 mod 8 lane, H≡3 mod 8 and σ(H)=2H−10≡4 mod 8. Thus exactly one prime r of H has odd exponent: two such primes each contribute a factor 2 to σ(H), but H≡3 mod 4 requires at least one of their divisor sums to be divisible by 4. If that unique r stayed fixed along an unbounded sequence, H=r y² would put the parameters on one fixed genus-3 curve, contradicting Siegel. Therefore r→∞ and deleting its full odd-exponent block leaves M square, deficient, I(M)→2, and d(M)→∞.

The argument is conditional on the exact resultant sign computation and on the exact core equation. It proves no uniform bound as d varies and does not show that the polynomial family contains an exact core.
