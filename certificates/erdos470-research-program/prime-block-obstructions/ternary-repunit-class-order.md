# An exact class-group inverse for the near-square output family

Let ℓ be an odd prime, P=3^(ℓ−1), r=(3^ℓ−1)/2 and h=2·3^ℓ−5. The director's construction asks for r prime and σ(h)=8P−4. These conditions give the odd weird integer N=Ph at excess 2. The nonexistence team and director showed how this family arises from 2r²≤N+1<3r². The result below selects a single possible ℓ from the squarefree kernel of h.

Write h=Kx² with K squarefree. At a solution h is nonsquare since σ(h) is even. Thus K>6, (K,30)=1, and K≡1 mod24. Also ω(K)≤2 because v₂(σ(h))=2. In the field F=Q(√−5K) of fundamental discriminant −20K, each prime above 3 has exact ideal class order 2ℓ.

Indeed O_F=Z[√−5K], 3 splits, and the norm of α=Kx+√−5K is 2K·3^ℓ. Every rational prime of 2K is ramified and occurs to exponent one in this norm. Their prime-ideal product A satisfies A²=(2K). The two primes above 3 cannot both divide α, since its imaginary coefficient is 1. Thus (α)=A P₃^ℓ for one of them and [P₃]^ℓ=[A]. The ideal A is nonprincipal. An element of norm 2K would give u²+5Kv²=2K, hence K|u as K is squarefree, so Kc²+5v²=2. Likewise A P₃ is nonprincipal, since norm 6K would require Kc²+5v²=6. Neither equation has an integral solution for K>6. Thus [P₃]^ℓ is a nontrivial class of order two and [P₃] itself cannot have order two. Since ℓ is odd prime, ord([P₃])=2ℓ. Its conjugate gives the same order. Gauss genus theory also gives 2^(ω(K)+1)ℓ dividing the class number.

The inverse is explicit. The prime over 3 is represented up to conjugation by the positive form (3,2,(5K+1)/3), and A by (2K,2K,(K+5)/2). Compute the order o of the first form. If o/2 is an odd prime, its middle power equals the second form, and K divides 2·3^(o/2)−5, test the quotient for a square and h for the required σ. This determines at most one exponent for K, with no prior cap on the exponent or on the square part of h.

Every odd-exponent input prime p|K is 1 mod3 since 3∤σ(h). With two such p their binary divisor-sum valuations are exactly one, forcing both p≡1 mod4; with one, p≡1 mod8 follows from h≡1 mod8. All odd prime divisors of σ(h) see 2 as a square because σ(h)/4=2·(3^((ℓ−1)/2))²−1. The odd part of p+1 must therefore be 1 or 7 mod8, forcing p≡1 or13 mod16 in these cases. From p|2·3^ℓ−5 one also gets (30/p)=1. The four combined possibilities are p≡1,13,49,157 mod240. As the director observed, the 49 class makes 5|p+1, impossible since (2/5)=−1. In the single-prime case only p≡1 mod240 remains and v_p(h)≡3 mod8. With two primes both are 1 mod240 or both in {13,157} mod240, because their residues mod8 must agree. If both odd exponents equal one, some additional base ≡1 mod3 has exponent 4 mod6: the two singleton σ factors give product 1 mod3 but σ(h)≡2 mod3.

## Two independent kernel computations

The first calculation tests all 117301 squarefree K≤5000000 with K≡1 mod24, (K,30)=1 and one or two prime factors. It does not require the stronger residue filters. An independently verified exponent multiple for the ideal class is divided by certified prime factors until its exact order is obtained; every final order divides that checked multiple, and removing any remaining prime factor fails the identity. There are 29873 odd-prime half orders and 6881 matches to the prescribed ramified class, reaching ℓ=1061. Four (K,ℓ) pass K|h, and all four have x=1.

| K | ℓ | σ(h) | Required | r prime |
|---:|---:|---:|---:|---|
| 481 | 5 | 532 | 644 | No |
| 4369 | 7 | 4644 | 5828 | Yes |
| 354289 | 11 | 381556 | 472388 | No |
| 3188641 | 13 | 3188642 | 4251524 | Yes |

A second method avoids class-group computation after the proven order bound. The analytic class number formula gives h_F=√(20K)L(1,χ)/π. Splitting the Dirichlet series at its modulus D gives L(1,χ)≤log D+2 from the harmonic sum and partial summation over its mean-zero periods. Hence 2ℓ≤h_F<70000 at this K limit. The independent program covers every odd prime ℓ≤40000. It constructs K by products of primes, then uses square residues at every prime from 5 to 299 on Kx²=2·3^ℓ−5. Exactly four pairs survive even this necessary test. All are the same four above by full integer arithmetic. No required divisor-sum equality occurs.

    cat ternary_repunit_kernel.gp ternary-repunit-kernel-5000000.gp | gp -fq
    python verify_ternary_repunit_kernel.py 5000000

[Class-order receipt](ternary-repunit-kernel-5000000.txt) · [independent residue receipt](ternary-repunit-kernel-independent-5000000.json)
