# A divisor-sum valuation bound with an arbitrary cofactor

7 December 2026. Director's extension of the [deficiency-three Wieferich argument](excess-two-wieferich.md). This theorem uses the actual output even if the displayed core shares primes with the rest of the integer.

Let g≥2, n≥1, Z=g^n−1 or g^n+1 with Z>1, N=CZ^e for positive integers C,e, and ℓ an odd prime dividing e+1. There is no coprimality restriction on C. Write E=σ(N)−2N and t=v_ℓ(e+1). Take m distinct integers d>2, each divisible by ℓ, such that g^d−1 has a primitive prime divisor. In the minus case take d|n. In the plus case require d|2n and d∤n. Excluding (g,d)=(2,6) is enough for primitive divisors at d>2 by the Bang–Zsigmondy theorem for (g,1).

At least

    m − ω(gcd(nC,Z)) − floor(v_ℓ(2N+E)/t)

distinct prime divisors r of Z are Wieferich to base g, meaning g^(r−1)≡1 modulo r². Each has ord_r(g) equal to one of the specified orders. The assertion has content when the lower bound is positive. It applies at arbitrary rank, cofactor and excess provided the indicated full core divides N. A smaller exception count can be used, namely the number of primes r|Z either dividing n or satisfying t>0 and ℓ^t ∤ v_r(C).

**Proof.** For each d select a primitive prime r of g^d−1. Its order is d, so r≡1 mod ℓ, it is odd, and different d's give distinct primes. In the plus case d∤n and d|2n imply g^n≡−1 mod r. In either case r|Z. If such an r is non-Wieferich, v_r(g^d−1)=1. Indeed d|(r−1) and the prime r does not divide (r−1)/d. If r∤n, the lifting-the-exponent identity gives v_r(Z)=1, using g^(2n)−1 in the plus case. Write w=v_r(C). Then the exact r-exponent in N is e+w, and

    v_ℓ(σ(r^(e+w))) = v_ℓ(e+w+1),

by the same identity at the odd prime ℓ, because r≡1 mod ℓ. When ℓ^t|w this is at least t, including w=0. Distinct r give separate full prime-power factors in the multiplicative divisor sum, so at most floor(v_ℓ(σ(N))/t) such contributions fit. All other selected non-Wieferich primes divide n or contribute an exceptional cofactor valuation. The coarser count of those exceptions is at most ω(gcd(nC,Z)). This proves both statements. A further direct consequence when ℓ|N and v_ℓ(E)<v_ℓ(N) is that the displayed output valuation can be replaced by v_ℓ(E). This last simplification requires E≠0.

**Sharp controls.** Take g=2, n=12, Z=4097=17·241, e=2, ℓ=3 and select d=24. Here r=241 is non-Wieferich and v₃(σ(Z²))=1; it uses exactly one unit of output valuation. For C=241 the same selected r has exponent 3 in N and v₃(σ(N))=0, with one permitted cofactor exception instead. Ignoring either cost would incorrectly force 241 to be Wieferich. For C=241³ the selected exponent is 5, and its divisor sum is again divisible by 3. The refined exception count correctly charges the output. [Exact replay](check-order-output-budget.py) · [Output](order-output-budget.out).

For g=2, e≡2 mod 3, 12|n=2^a3^b h and C=1, take all d=2^(a+1)3^j u for 1≤j≤b and u|h. Only ω(h) of the selected primes can divide n and all are 1 mod 24. A multiple of this square-pattern core with arbitrary extra factors therefore has an explicit three-way constraint on its actual divisor sum, overlaps with the cofactor, and required Wieferich primes. There is no present argument that every odd weird number must have such a core.
