# Strict primitive semiperfect extensions of a fixed deficient seed

Let B be any fixed odd deficient integer, L a positive modulus, and e≥2 a fixed even integer. There exist odd integers

    N=B ∏pᵉ

whose fresh primes have arbitrarily large minimum, with arbitrarily many of them, satisfying all of the following simultaneously. Every proper divisor of N is deficient, N is semiperfect, I(N) tends to 2 from above, N≡B and σ(N)≡σ(B) modulo L, and gcd(N,σ(N))=gcd(B,σ(B)). The exponents already in B are retained exactly. Necessarily every proper seed in a strictly primitive abundant integer is deficient.

This is the fixed-core extension of the literature scout's finite-difference construction of rough primitive semiperfect squares. The available logarithmic increments, their spacing and the mandatory dense shell are the scout's. Actual semiperfection uses Team Nonexistence's earlier proper-divisor interval and the director's cofactor fold. [Scout's original theorem and full tuning proof](../literature/rough-primitive-squares.md) · [Dense shell and cofactor fold](dense-dyadic-divisors.md)

Choose h divisible by L, B, and rad(e+1), and require all new p≡−1 modulo h. Require also p>σ(B), e+1, and each old prime. Put T=log(2/I(B))>0 and λ=exp(φ(h)T). For any fixed ε>0 choose 0<γ<β<1 with β/γ>λ and 1/γ<λ+ε. These choices are possible since λ>1. In the scout's construction replace its target log 2 by T. The ingredients independent of the target are as follows.

* The mandatory choices in [R/2,3R/4] give a baseline O(1/log R), eventually below T, and retain ≫R/log R primes there.
* The peak spacing of attainable increases is at most 1/(10Rᵉ). The optional primes in (Rᵞ,Rᵝ) have total logarithmic weight tending to log(β/γ)/φ(h)>T by the prime number theorem in the fixed progression.

Therefore actual choices of the new primes attain a log index between T+1/(4Rᵉ) and T+1/(2Rᵉ). For the complete N this puts log(I(N)/2) between 1/(4Rᵉ) and 1/(2Rᵉ). Deleting one occurrence of a fresh p loses more than 1/(2Rᵉ) in log index by the scout's single-power estimate. Deleting one occurrence at any old prime incurs a fixed strictly positive log loss, which exceeds 1/(2Rᵉ) for sufficiently large R. This gives strict deficiency for every proper deletion. Also E(N)>N/(2Rᵉ).

The selected full powers in [R/2,3R/4] form a shell H with proper sums containing [g,σ(H)−H−g], g=5(R/2)³. The cofactor N/H is deficient and all its prime bases are ≤R for large R. Since H grows faster than any fixed power of R, the cofactor fold places every integer from g through σ(N/H)(σ(H)−H)−g among the proper sums of N. The exact identity E=σ(N/H)(σ(H)−H)−H d(N/H) and d(N/H)≥1 give the upper bound, and N/(2Rᵉ)>g gives the lower one. Thus E is genuinely represented.

Both pᵉ and σ(pᵉ) are 1 modulo h by their alternating sums. No fresh p divides σ(B). A fresh q cannot divide σ(pᵉ) at any different fresh p. If p≡1 modulo q this would require q∣e+1; otherwise it requires ord_q(p)>1 dividing both q−1 and e+1. From q≡−1 modulo rad(e+1) and e+1 odd we have gcd(q−1,e+1)=1. Hence all fresh bases are coprime to σ(N), and σ(N)≡σ(B) modulo B gives the original gcd exactly.

The fresh prime spread obeys P⁺_fresh<(P⁻_fresh)^(λ+ε), by the choices of β,γ. Conversely the product of all saturated prime indices in [Y,Y^a] in this one progression has log tending to log(a)/φ(h). If a<λ it cannot supply the fixed deficit T. Thus this is the sharp limiting exponent for the *fresh* prime spread, at this fixed B and h.

In particular, if an odd-exponent kernel with deficient base A permits correction by a fresh prime q in some fixed reduced class so that its required local conditions hold, q can be chosen large enough that B=Aq² remains deficient. The construction then preserves the specified pair of residues and every old exponent while producing an actual strictly primitive semiperfect completion with all other exponents exactly two. This applies to a specified local system when its conditions depend only on those residues and exponents. For every resulting N the formula σ(N)−2N>N/(2R²) makes clear why this fixed-modulus conclusion leaves a fixed small target open. Director's kernel construction

At a small concrete core, B=175=5²·7 is deficient and coprime to σ(B)=248. The single fresh prime 3 is −1 modulo 4, and its square produces N=1575, σ(N)=3224. Both pairs reduce to (3,0) modulo 4 and both gcds are 1. All maximal proper divisors of N are deficient, and its excess equals the sum of 5,9,15,45. For a many-prime control, retain 5² from the scout's 149-digit example and view the other 35 prime squares as fresh blocks modulo 3. Both input and divisor-sum residues equal 1, all one-prime deletions are deficient, and 277 distinct actual proper divisors represent its excess. Small certificate · [Scout's complete large certificate](../literature/rough-primitive-squares.md) · Independent large replay
