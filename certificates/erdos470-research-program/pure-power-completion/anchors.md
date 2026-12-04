# A prime-pair construction and an obstruction preserved by every further exceptional power

Team Existence constructed

    B = 9·313·2137⁴·3456227² = 701793679900814571096894341673,
    u = (B−7)/2 = 350896839950407285548447170833,      v=u+4.

Both u and v are prime. The proper divisors of Buv through 30 are exactly 1,3,9. The cofactor divisor sum has the exact factorization

    σ(B) = 2·13·157·11·1896831168511·11945508531757.

All five odd prime factors are quadratic residues modulo 313, gcd(B,σ(B))=1, and σ(B)≡2B−8 modulo 312·313. The director supplied a deterministic recursive primality certificate for the two exterior primes and all of the factors used here. Buv is deficient: the required cofactor value 2B−8 exceeds σ(B) by 386170323062706953933783043384. The construction tests the reach of local obstructions.

## An obstruction at unbounded rank

For odd B, any L≥1, and a target σ(A)=2A−D, suppose A=B T^L and σ(B)|σ(A). At every odd prime power ℓ^a exactly dividing σ(B) with ℓ∤2BD, (D/(2B)) modulo ℓ^a must be an Lth power. Equivalently its power with exponent φ(ℓ^a)/gcd(L,φ(ℓ^a)) must equal one. This is the power-membership criterion in the cyclic group of units modulo an odd prime power. It includes the case of adjoining arbitrarily many fresh coprime prime powers whose exponents are multiples of L. It also includes increases of old exponents when their old successors divide their new successors and the increments are multiples of L. When multiplier primes can overlap B there is also an exact formula requiring no separate assumption on divisor sums. For B=∏p^e define

    H(B,L)=∏ S_(gcd(e+1,L)−1)(p),      S_k(p)=1+p+⋯+p^k.

Then gcd_{T≥1} σ(BT^L)=H(B,L). Indeed gcd(S_e(p),S_(e+L)(p)) equals S_(gcd(e+1,L)−1)(p), by gcd(p^m−1,p^n−1)=p^gcd(m,n)−1. This common factor divides S_(e+kL)(p) for every k≥0. Taking products gives global divisibility. Conversely, for each prime valuation choose at each base of B whichever of its exponents e and e+L gives the lower valuation, and take T to be the product of the bases receiving e+L. The resulting valuation of σ(BT^L) is exactly the valuation of the displayed product. This proves equality of the gcd. Team Nonexistence found this strengthening; the director independently checked the proof. Every odd prime power dividing H(B,L) and coprime to 2BD gives the same power-residue obstruction, unconditionally on the full family BT^L.

On the excess-30 curve the deficiency is D=8 and the Euler prime in this construction is 313. Adding new primes at exponents 313^a−1 makes their exponents multiples of 312. Every resulting divisor sum remains divisible by 157, which already divides σ(313)=314. Exact deficiency eight would force A≡4 modulo 157. Yet B≡108 modulo 157 and every unit to the 312th power is one there. A multiplier divisible by 157 would give zero instead. Thus no number of these extensions can complete the seed. In fact 313 always has odd exponent 1+312v₃₁₃(T), so 157 is forced even at arbitrary overlap. Its other obstructing output prime, 11945508531757=σ(3456227²), is also forced because 3 divides 312. The full literal family BT³¹² is excluded, with arbitrary T.

The earlier seed 9·313·75967¹⁰ has residue 99 modulo 157 and is ruled out in the same unrestricted extension family. For a replacement seed 9·313^(4j+1)·p¹⁰ under the same extensions, p must be 3 or −3 modulo 157: these are all roots of 9p¹⁰≡−4 modulo 157. Further ordinary bases or different exponents can change these conditions.

## Which other tests the construction can satisfy

For every fixed integer bound L₀≥30 and arbitrarily small ε>0, this starting example can be extended to other cofactors A on both sides of σ(A)/A=2, within ε, so that gcd(A,σ(A))=1, every odd output prime is a quadratic residue modulo 313, and σ(A)≡2A−8 modulo 97656. At the same time both integers (A−7)/2 and (A+1)/2 have no prime factor through L₀, and the proper divisors of their product with A through 30 are still 1,3,9. The exhibited genuine prime pair belongs to the starting example. For the arbitrary extensions only the stated finite prime-divisor condition is proved.

To see this, adjoin full 312th powers of distinct primes t≡2 modulo 313, t≡1 modulo 312, each larger than L₀ and avoiding the old divisor sum. For a prime factor of Φ₃₁₃(t), the order of t modulo that prime is 313, except potentially 313 itself; the latter is excluded by t≡2 modulo 313. Hence every new output prime is 1 modulo 313 and divides no old or new base. Both t³¹² and Φ₃₁₃(t) are one modulo 312 and modulo 313. Each new block preserves the congruences and the gcd.

For each odd prime ℓ≤L₀ distinct from the two initial exterior primes, take t≡1 modulo ℓ on the first step except where 313 dictates t≡2. At 313, A always vanishes and both exterior forms are units. At either initial exterior prime ℓ≤L₀ choose a unit t modulo ℓ for which Bt³¹² is neither 7 nor −1. There are at most 624 excluded units at either of these large primes. These instructions agree with t≡1 modulo 312, and the fixed congruence modulo 312 keeps the exterior forms odd. The Chinese remainder theorem and Dirichlet's theorem give arbitrarily large first inputs satisfying the conditions; in particular the first extension can stay deficient. Thereafter fix t≡1 at every odd ℓ≤L₀ except 313, retaining the original conditions modulo 312 and 313. The reciprocal sum of primes in the resulting reduced progression diverges. Each abundancy multiplier is 1+1/t+⋯+1/t³¹². By starting with arbitrarily large t their log increments can be made arbitrarily small, while the sum of the increments diverges. Just before and just after the first crossing of two one can therefore obtain the two required strict approximations. In the event of exact equality, use the previous and the following term. Lowering the maximum permitted increment makes the number of new bases arbitrarily large.

Thus these tests can coexist at increasing rank and arbitrarily close relative abundancy; the modulo-157 obstruction still excludes exact deficiency eight throughout these extensions. Team Existence found the example and the split-output construction. The director independently certified the example and identified the additional persistent power-residue failures. Team Existence checked the general prime-power test and has incorporated it into replacement searches. [Elementary verification](anchor_check.py) · [Exact values](anchor-check.txt)

## Testing the full common-divisor congruence

For every prime power ℓ^k exactly dividing H=H(B,L), the local equation is 2BT^L≡D modulo ℓ^k. If ℓ^k divides D a sufficiently divisible T works locally. Otherwise write a=v_ℓ(2B), b=v_ℓ(D)<k. It is necessary and sufficient that a≤b, that L divides b−a, and that the unit (D/ℓ^b)/(2B/ℓ^a) is an Lth power modulo ℓ^(k−b). This follows by writing the prescribed v_ℓ(T)=(b−a)/L and then solving for its unit. For odd ℓ use the cyclic-unit power test above. At two every odd power acts bijectively; for even L a unit is an Lth power modulo 2^m exactly when it is one modulo 2^min(m,2+v₂(L)), by the structure of the units modulo powers of two. The Chinese remainder theorem combines the local solutions. Thus these tests decide the entire congruence modulo H; further constraints come from the variable part of σ(A).

Team Nonexistence supplied the full valuation criterion, and the director implemented and exhaustively checked the finite-ring cases, including nonunits and powers of two. Run the verifier with no arguments for its tests or supply B, L, D to test a new family. [Reusable congruence sieve](power_sieve.py) · [Enumerated controls](power-sieve.txt)
