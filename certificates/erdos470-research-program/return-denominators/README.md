# Which denominators survive the two return congruences?

Let h be an odd deficient kernel, write L/M=σ(h)/(2h−σ(h)) in lowest terms, and let H be the product of k fresh distinct odd primes. To preserve deficiency and then reach excess 2h through one fresh terminal prime z, the seed must satisfy M(H−1)=L(σ(H)−H) and z+1=(L+M)(H−1)/M. In particular H≡σ(H)≡1 modulo M. The following gives the exact power of just these last two tests. A solution modulo M gives candidate residue classes for the k primes. The integer seed equation and terminal primality both still require verification.

For M=1 the tests impose no restriction. For M>1 and k≥1, the following conditions are necessary and sufficient for residues x₁,…,xₖ with ∏xᵢ≡∏(1+xᵢ)≡1 modulo M.

| k | Admissible M |
|---|---|
| 1 | None |
| 2 | Every prime divisor is 1 modulo 3, except that 3 may divide M exactly once |
| 3 | gcd(M,30)=1 and 49 does not divide M |
| k≥4 | M is odd. If 3 divides M then k is even. If 9 divides M then 6 divides k. For k=4 also require that 25 does not divide M. |

The Chinese remainder theorem combines the local conditions. Dirichlet's theorem supplies arbitrarily large, distinct, fresh primes in the allowed classes. These primes realize the congruences only. In degree two the second residue is the inverse of the first, and the equation reduces to x²+x+1=0. The stated condition follows by orders modulo primes and smooth lifting, with root 1 modulo 3 and none modulo 9.

## Three new primes

With r,s the first two residues and the third (rs)⁻¹, the congruence reads

    r(r+1)s²+(r²+r+1)s+(r+1)=0.

Its quadratic discriminant is f(r)=r⁴−2r³−5r²−2r+1, with polynomial discriminant −2¹⁰·7. At every prime ℓ different from 2 and 7, its smooth projective double cover y²=f(r) has genus one and two rational points above each of r=0,−1,∞. The remaining points correspond exactly to admissible ordered triples. Indeed the coefficient 2r(r+1) is invertible there and the constant term forces s≠0. Substitution excludes a zero successor. Thus the number at ℓ is #C(Fℓ)−6, and smoothness gives ℓ^(e−1) times this at ℓᵉ. For ℓ≥13 the Hasse lower bound is greater than six. At 11 one triple is (1,7,8). At 2,3,5 the counts are zero. The sole triple at 7 is (1,1,1), by finite enumeration. If rᵢ≡1 mod 7 and ∏rᵢ≡1 mod 49 then Σ(rᵢ−1)≡0 mod 49, forcing ∏(rᵢ+1)≡8 mod 49. This proves the three-variable row.

In contrast to local solvability at all good primes ℓ≥11, there is no triple of nonzero rational numbers satisfying both product equalities exactly. Here signs are unrestricted. Set t=y+r²−r−3 and v=4tr−2t−8. Then v²=(2t)³+13(2t)²+48(2t)+64. Put X=t/2+1 and V=(v−2t)/8. This gives the integral Weierstrass model V²+(X−1)V=X³, with discriminant −28. The map is birational since r=(v+2t+8)/(4t) whenever t≠0. The smooth projective curves are therefore isomorphic. Its six rational boundary points exhaust its rational points, as follows.

Translate the rational two-torsion by setting x=4(X+1) and y'=4(2V+X−1). This gives y'²=x³−11x²+32x with dual 2-isogenous curve y'²=x³+22x²−7x. In the elementary 2-isogeny descent the first squareclass image is {1,2} since the quadratic x²−11x+32 is positive and the two-torsion class is 32. The dual image contains {1,−7} and is supported on ±1,±7. The class −1 would give z²=−u⁴+22u²v²+7v⁴ for coprime integers u,v. The right side is 7, 12 or 15 modulo 16 for every pair with at least one odd. Thus the dual image also has size two, and the image-size product 4 gives rank zero. The good reductions at 3 and 5 both have order six, so each primary component of the torsion is bounded by the appropriate reduction of coprime characteristic. The six rational boundary points attain that bound. [Direct checks](check_triples.py) · [Independent PARI rank and torsion](check_triples.gp)

## Four or more new primes

These four rational blocks from Team Existence have both products exactly one. Every numerator and denominator of the entries and their successors is supported on 2,3,5.

| Length | Block |
|---|---|
| 4 | −5, −8/5, −3/8, −1/3 |
| 5 | −3/2, −4/3, 1/2, 1, 1 |
| 6 | 1, −2, −1/2, 1, −2, −1/2 |
| 7 | 2, −2, −3/4, 1/3, 1, −2, −1/2 |

Appending copies of the four-block realizes every length k≥4 over each prime power with prime at least seven. At 2 no element and its successor are simultaneously units. At 3 every entry must be 1 modulo 3, forcing k even. At modulus 9, the first product forces Σ(xᵢ−1)≡0 mod 9, hence the second forces 2ᵏ≡1 mod 9 and 6 divides k. The six-block is valid over the 3-adic integers, proving sufficiency for every power of 3 when 6 divides k.

At 5 and length four the only solutions modulo 5 have four equal entries a∈{1,2,3}. A lift modulo 25 requires (1−a⁴)(a+1)³−(1−(a+1)⁴)a³≡0 mod 25 by first-order expansion of both products. The three residues are 15,10,15. For lengths 5,6,7,8 take respectively (1,1,1,2,3), (1,1,2,2,3,3), (1,2,2,2,3,3,3) and (1,1,1,1,2,2,2,2). Append four ones to get every greater length modulo 5. Each row has two unequal entries. The two Jacobian rows are independent because x↦x/(1+x) is injective on the allowed residues. These smooth solutions lift to every power of 5. [Rational block verification and finite-ring reachability](check_lengths.py)

Team Existence derived the necessary three-prime tests and the complete higher-length classification, including the explicit rational blocks. The proof lead for Team Existence and the director independently found the Hasse converse for triples. The director added the explicit Weierstrass model, rational rank-zero descent, local multiplicity check and direct finite-ring tests. Dot's external review is pending.
