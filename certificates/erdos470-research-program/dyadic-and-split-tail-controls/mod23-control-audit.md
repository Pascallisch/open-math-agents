# Audit: 23-adic split-output control and 3-adic obstruction

`python -BI mod23-control-audit.py` checks the full factorisations and verifies primality of r=1974361, s=1855171, L=1461606049, M=2369005216117379957623141 by explicit complete n−1 certificates (all auxiliary factors are trial divided). It independently checks Φ₃(r)=3·7·127·L, Φ₅(s)=5M, r,s≡18,14 mod23, L,M≡2,8 mod23 (both quadratic residues), U₀=r²s⁴ deficient for X=40005, and 13312σ(U₀)−13335U₀≡0 mod23.

All nonexempt outputs split for −23. The 5 in Φ₅(s) is inert and must be explicitly exempted: it divides X, as do 3,7,127. This is not a statement that every output prime splits.

For every fresh p≠0,1 mod23, the length-23 block σ(p²²)=Φ₂₃(p) is 1 mod23; its prime factors have order 23 and are 1 mod23. Thus these factors are odd, avoid 23, and preserve valuations of all old outputs 3,5,7,127,L,M (none is 1 mod23). Excluding finitely many old inputs and outputs from the new bases retains a divergent reciprocal sum in a chosen nonzero non-1 class mod23. Since σ(p²²)/p²²≥1+1/p, finite distinct blocks can make XU abundant. Exponents and all old valuation claims refer to the divisor sums; accidental new input/output coincidences are not excluded globally.

For any such accumulated U write K=13312σ(U), J=13335U, so K≡J≠0 mod23. For t≠0,1 mod23, Φ₂₃(t)≡t²²≡1 and

    F(t)=KΦ₂₃(t)−Jt²²−13335·23 ≡0,
    F′(t)≡−J/[t(t−1)] ≠0 mod23.

Hensel gives a unit residue modulo each 23^k, and Dirichlet supplies a fresh prime in that class. This extra factor preserves abundance. The script explicitly verifies the t≡2 lift through 23^5. This establishes arbitrary finite 23-adic congruence, not the integer equality nor compatibility at every other prime.

## Other-prime obstruction and extended seed

The exact target is 13312σ(U)=13335(U+23). For any square U coprime to 3, U≡1 mod3 and hence ν₃ of the right side is ≥2, while the original σ(U₀) has ν₃=1. Every fresh p²² with p≠3 has σ(p²²) a 3-adic unit, so the original two-supplier seed with only those extra blocks can never satisfy the exact target. This does not invalidate the finite 23-adic control.

The extended seed adds t=1847221, with Φ₃(t)=3·1137409090021. Both primes are verified by explicit complete n−1 certificates in the same script. Here t≡−1 and the new output ≡8 mod23; the resulting U remains deficient, preserves the mod23 congruence, satisfies U≡1 mod9, and has ν₃σ(U)=2. Restricting subsequent fresh p≡−1 mod9 makes both p²² and Φ₂₃(p) 1 mod9, preserving this 3-adic state. Simultaneous lifting at further old primes and at 2 is not proved here.

Related project antecedents include `../existence/sparse-231-three-adic-lifts.md` for finite-adic controls plus an independent unaddressed output condition, and `../existence/coprime-three-five-twelfth.md` for Hensel/Dirichlet continuation at split outputs. They have different fixed cores and equations; no external priority claim is made.
