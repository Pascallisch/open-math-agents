# What finite congruences can detect in the 631 and 953 construction

7 December 2026. The director combined the Existence team's corrected terminal equation with the earlier [R376 argument](../../../threehundredseventysixth/finite-screen-barrier.md). Team Existence checked the [general local construction](../../../existence/e942-20261207/terra-e942-general-kappa-local-audit.md) and the [finite-difference transfer](../../../existence/e942-20261207/terra-e942-r376-finite-difference-audit.md). Nonexistence II independently checked the [dense interval, strict deletions and physical miss](../../../first-abundance/actual-excess-ii/r376-631-953-dense-shell-audit.md). The analytic inputs are the literature scout's [fixed-progression tuning](../../../literature/rough-primitive-squares.md) and Team Nonexistence's [dense interval and fold](../../../nonexistence/dense-dyadic-divisors.md). External referee review is outstanding.

## Statement

Write σ for the sum of positive divisors, I(n)=σ(n)/n, G=317⁴·631, r=953, a=104σ(G)σ(r²)=605342824863301205824 and b=105Gr²=607633218947994367695. Here a<b, (a,b)=(157,ab)=1. Let κ be a positive integer with

    gcd(κ,157ab(b+157)) = gcd(κ+157,b) = 1.

Examples include 1 and 19. Fix any modulus M≥1, rank cutoff R and tolerance ε>0. There exist odd N=315Q of arbitrarily large size with Q=Gr²Vs, s a fresh prime, and more than R distinct prime factors. For k=bV−aσ(V) and F=104σ(Q)−105Q−157 they satisfy

    k≡κ,   κ(s+1)≡bV−157,   F≡0                   (mod M)
    gcd(Q,σ(Q))=gcd(σ(Q),105·157)=1
    0<(k−κ)/(bV)<ε,     0<F/(105Q)<ε.

Every proper divisor of N is strictly deficient. N itself is abundant and semiperfect. The nominal target 942 is absent from its proper-divisor subset sums, but its actual excess E=σ(N)−2N=942+6F is represented. Both k−κ and F tend to positive infinity in this construction. The modulus is prescribed before choosing N. This supplies a separate family for each finite test or finite collection of congruence tests.

For an actual solution with prescribed defect κ both integer equalities k=κ and κ(s+1)=bV−157 would hold. Indeed F=bV−157−k(s+1). In our controls even the second congruence holds while κ(s+1)/(bV) tends to zero with s fixed. Thus the conclusion about relative precision applies to the two displayed normalizations only. Absolute defect and constraints at primes depending on an individual factorization remain available to a proof.

## Satisfying both congruences on the same integer

Let J=lcm(M,κab,157). Seek units t,s,z modulo J with

    bt−a(t+1)z≡κ,      κ(s+1)≡bt−157.

All following divisions are by units modulo the full prime power ℓ^v dividing J.

* If ℓ divides a, take z=1, t=(a+κ)/(b−a), s=(bt−κ−157)/κ. These are units, including at 2, since s≡−157/κ mod ℓ.
* If ℓ divides b, then ℓ is odd. Take t=1, z=(b−κ)/(2a), s=(b−κ−157)/κ. The assumptions ensure all are units. Both t+1 and s+1 are units.
* If ℓ divides κ, take s=1, t=(157+2κ)/b, z=(bt−κ)/(a(t+1)). Modulo ℓ the quantities t, t+1 and bt−κ are nonzero by the assumptions.
* Otherwise both coefficients and κ are units and ℓ≥11, since 2,3,5,7 divide ab. Choose t avoiding 0,−1,κ/b,(κ+157)/b modulo ℓ. Set s=(bt−κ−157)/κ and z=(bt−κ)/(a(t+1)). At ℓ=157 the choices also make t+1 and s+1 units.

Combine the choices by CRT. Choose a prime in the t class above all prime factors of the fixed outputs and above 953. Choose a prime in the s class with s≡1 mod t and s>t+1 and all earlier fixed outputs. Both can be made so large that (a/b)(1+1/t)(1+1/s)<1; choose s also with 1/(s+1)<ε. This realizes two fresh singletons. No prime of Gr² or 105·157 divides their outputs because those primes divide b·157 and t+1,s+1 are units there. The fixed outputs themselves are coprime to Gr² and 105·157, as follows from the constants' factorizations. Also t does not divide s+1 and s does not divide t+1.

To realize z as an actual divisor sum without changing the input residue, take a prime u≡1 mod J, above all previous inputs and outputs and large enough that its saturation factor u/(u−1) preserves the strict deficiency of 315Gr²ts. Choose a prime L≡z mod J above u, all fixed inputs and 157. Then U=u^(L−1)≡1 and σ(U)≡z mod J. Every fixed input or filter prime p<L is absent from σ(U): if u≡1 mod p the sum is L, if p divides u it is 1, and otherwise a zero would force order L modulo p. All required gcds hold. Let C₀=315Gr²tsU, still strictly deficient.

## Reaching the actual first crossing

Choose a fixed prime d≡1 mod J larger than every fixed input and 157, and put e=d−1. Use padding prime powers w^e, w≡1 mod J and w≡−1 mod d, with all w larger than the fixed outputs. Each input and its divisor sum is 1 mod J. A padding prime cannot divide another padding divisor sum since d does not divide w−1 for any padding base. As above no old input or filter prime below d divides a padding output. Thus the product W preserves both gcds and all residues. Set V=tUW.

Apply the fixed-progression finite-difference construction cited above to the constant positive target log(2/I(C₀)). Choose the optional interval to have log-index budget exceeding this target as in R376. For arbitrarily large X its selected blocks give

    1/(4X^e) < log(I(C₀W)/2) < 1/(2X^e).

The bases are at most X and tend uniformly to infinity. At least a constant times X/log X are selected in [X/2,3X/4]. The constants may depend on the fixed modulus and e. Deleting one copy of w costs log(σ(w^e)/(wσ(w^(e−1))))=log(1+1/(σ(w^e)−1))>1/(2X^e) for large X. Deleting one copy of a fixed prime costs a fixed positive amount. Every maximal proper divisor is therefore strictly deficient, and monotonicity of I gives the claim for all proper divisors.

Let H collect the complete selected blocks of the dense interval and C=N/H. The cited cofactor fold provides proper-divisor subset sums throughout [g,σ(C)(σ(H)−H)−g], where g=O(X³). Its size condition g(P⁺(C)+2)≤σ(H)−H+1 holds for large X, since P⁺(C)≤X and the dense blocks give superpolynomial growth even to σ(H)−H. The overshoot bound gives E asymptotic in order to N/X^e, hence E>g. Since C is strictly deficient and H≥g,

    E = σ(C)(σ(H)−H) − H(2C−σ(C)) ≤ σ(C)(σ(H)−H)−g.

This represents E and complementation represents N. In contrast, the only eligible divisors for 942 are the divisors of 315 together with 317 and 631. The 315-divisors sum to 624. Using only 317 leaves 625. Using only 631 leaves 311, between the sum of the proper divisors of 315 (309) and 315 itself. The two extra divisors together exceed 942.

Finally, 105Q=bVs, E=942+6F and E/N→0 while E→∞. Hence F/(105Q)→0 from above. Substitution in k(s+1)=bV−157−F gives k/(bV)→1/(s+1), proving all claims on the residuals.

## Exact information retained for the construction

For an exact solution Q=Hs at fixed preceding defect κ=105H−104σ(H), its marked-terminal gap would be exactly 104sσ(H)−105(s−1)H=κ+157. Team Existence identified this link. It gives moving-mark values 158 and 176 in the two target lanes. A theorem for two fixed marks requires a further argument to control a moving prime.

The [integer replay](check-coupled-defect.py) checks finite prime powers, combined CRT, and the literal 942 miss. The [PARI input](prime-terminal-controls.gp) and [output](prime-terminal-controls.out) also certify primality of the four inputs used in the two earlier explicit deficient controls by PARI isprime. These finite arithmetic checks are separate from the asymptotic proof.
