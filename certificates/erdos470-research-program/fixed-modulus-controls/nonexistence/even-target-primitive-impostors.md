# Primitive semiperfect controls at any prescribed even residue

For every even integer e, positive modulus M and prime floor Y, there are strictly primitive abundant odd semiperfect numbers N of arbitrarily large rank such that

    gcd(N,σ(N))=1,  E(N)=σ(N)−2N≡e (mod M),

all prime bases exceed Y, exactly one prime has exponent one, and every other prime has exponent two. For positive even e the floor can be taken above e, and then E(N)≠e. For e≤0 inequality follows from abundance. The construction is the director's arbitrary-modulus seed upgrade combined with the previously established [fixed-seed even-power extension](primitive-even-power-fixed-seed.md); the proof below audits their fit. It gives no example of an odd weird number.

## CRT seed

Take e even and factor M into prime powers ℓ^a. The odd integers e−3 and e−1 differ by 2, so are coprime. At each ℓ choose one of the following local options:

    q≡ 1 (mod ℓ^a),    p≡e−3 (mod ℓ^a),
    q≡−1 (mod ℓ^a),    p≡1−e (mod ℓ^a),

choosing a line where the displayed p-residue is a unit modulo ℓ. At least one exists. Both displayed q-residues are units, including at ℓ=2. CRT and Dirichlet give arbitrarily large primes q in the chosen reduced class modulo M; take q>M and q>max(Y,|e|,3). In the trivial M=1 case there is no local restriction. Since q∤M, a second CRT gives a reduced class for p both satisfying the designated residues mod M and p≡1 mod q. Dirichlet gives p>max(Y,|e|,σ(q²)).

Put B=pq². Expanding the exact excess gives

    E(B)=(p+1)(q²+q+1)−2pq².

If q≡1 mod ℓ^a this is p+3; if q≡−1 it is 1−p. Thus E(B)≡e mod M. Also q∤p+1, and p>σ(q²) excludes p|σ(q²); consequently gcd(B,σ(B))=1. Since q and p are arbitrarily large, I(B)=(1+1/p)(1+1/q+1/q²)<2, so B is deficient. Its exact exponents are one and two.

Apply the fixed-seed theorem to B with modulus M, adding fresh exponent-two primes beyond any chosen floor. It preserves the old exponents, both B and σ(B) modulo M, and gcd(B,σ(B)), and yields actual strictly primitive abundant semiperfect extensions with unbounded rank. In particular the excess retains its target residue.

For positive e, choose the floor above e. Every proper divisor at most e is then 1; no sum of distinct such divisors equals the even number e. If the actual excess were e, omitting divisors summing to e from the full proper-divisor sum would be necessary for semiperfection, a contradiction. This proves E(N)≠e. Equivalently, an odd abundant number with least prime >e and actual even excess e would be weird.

## Scope and checks

Earlier `primitive-congruences.md` achieved arbitrary fixed-modulus residues with primitive squarefree coprime-index inputs, without the present semiperfection and singleton/square profile. `excess-six-three-free-two-adic.md` supplied primitive semiperfect one-singleton controls at a special family of moduli and target 6. The arbitrary even target and arbitrary finite modulus, with both properties together, are the director's new combination.

`python -BI check-even-target-seeds.py` constructs six explicit deficient CRT seeds, including mixed choices at target 8 modulo 35, and tests the local unit choices systematically for all even targets from −20 to 20 and moduli through 100. The seed examples are not themselves claimed abundant or semiperfect. Infinite semiperfect controls rest on the cited fixed-seed extension and Dirichlet's theorem.
