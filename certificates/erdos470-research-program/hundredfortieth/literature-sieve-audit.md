# Odd shift, fixed successor order: sieve and priority audit

Fix any odd integer E (positive or negative) and odd prime ℓ. Define the permitted input set as primes p for which no prime r≡1 modℓ with (−2E/r)=−1 divides Φ_ℓ(p). If an odd positive N satisfies σ(N)=2N+E, then σ(N) is odd and N=x². For p^e||N with ℓ|e+1, the geometric sum Φ_ℓ(p) divides σ(N). An inert r dividing it is coprime to 2E and the equation gives 2x²≡−E mod r; x is nonzero mod r and hence (−2E/r)=1, contradiction. Thus every such p is permitted. This holds independently of prime rank, sizes of other exponents and gcd(E,N).

The squarefree part of −2E has exact 2-adic valuation one, so the associated primitive quadratic conductor D is divisible by 8. Its nontrivial dyadic component is independent of the condition r≡1 mod odd ℓ, even if ℓ divides D. Therefore inert primes in that progression have density 1/[2(ℓ−1)] among primes. Each such r has exactly ℓ−1 primitive ℓth roots, all nonzero. Sieve input primes by excluding zero modulo each r≤z and those extra roots at the inert primes; primes p≤z are absorbed separately. The total sieve dimension is 1+(ℓ−1)/[2(ℓ−1)]=3/2, yielding

    #{p≤X permitted} ≪_{E,ℓ} X/(log X)^(3/2),
    Σ_{p permitted} 1/p < ∞.

A precise general upper-bound sieve is Tao–Teräväinen, [*The Hardy–Littlewood–Chowla conjecture in the presence of a Siegel zero*, Lemma 3.2, p. 12](https://arxiv.org/pdf/2109.06291#page=12), whose bounded residue multiplicity applies for fixed ℓ. Standard Mertens estimates in the fixed joint modulus give the product exponent. This is a necessary sieve and does not produce solutions or a global nonexistence result; a finite set of possible ℓ gives a finite union of convergent prime sets.

## Closest prior work

Tomohiro Yamada, [*On the divisibility of odd perfect numbers, quasiperfect numbers and amicable numbers by a high power of a prime*, Theorem 1.4 and §5, pp. 14–15](https://arxiv.org/pdf/1609.08795#page=14), uses exactly the same cyclotomic-output input-prime sieve when the output primes avoid 5 and 7 mod8. His displayed (52)–(57) give a fixed-order O(X/(log X)^(3/2)) bound and a convergent prime-reciprocal tail, with explicit constants. Theorem 1.4 applies to abundant odd squares whose σ has no such primes and whose successor exponents each have a prime factor from a fixed finite menu; it yields a bound on the least prime. The quasiperfect equation E=1 supplies that output restriction. Its stated theorem is for the character −2, not a direct statement for every odd E.

Earlier project work `../nonexistence/odd-excess-height.md` already develops the fixed odd squarefree kernel −2E₀ character and a stronger order-averaged height argument; `../nonexistence/exponent-stripping.md` records fixed-order reciprocal convergence for the relevant odd-excess tails. Thus the observation should not be presented as a new sieve mechanism. The general fixed odd E statement above is an elementary fixed-order specialization of these tools.

## Growing successor orders and arbitrary prime span

For fixed odd E and any η<1/2, the earlier `../hundredninth/growing-successor-sieve.md` already proves convergence for the global union of permitted primes p with some order ℓ≤(log p)^η; its statement has no restriction on input-prime span. The fixed odd-shift equation supplies its output-character hypothesis for every prime, not just r below P⁻(N): inertness excludes r|E, and then the congruence forces splitting. In particular it needs no E<P⁻(N) assumption. Because the dyadic part of the character is independent of odd ℓ, no exceptional order occurs.

For a quantified application, fix E>0 odd, a fixed odd deficient unitary core Z, and η=1/2−δ with 0<δ<1/2. For every ε>0 there is Q depending on E,δ,ε such that every solution N=ZT with all prime bases of T>Q satisfies

    Σ_{p^e||T: P⁻(e+1)>(log p)^η} log I(p^e)
       > log(2/I(Z))−ε.

Indeed the complementary, small-successor bases lie in the earlier convergent set, and their saturated log mass past Q is <ε. If every tail block were in that set, abundance would fail once ε<log(2/I(Z)). For a unitary odd-shift solution, Z must itself be square; otherwise this formulation has no solutions. The convergence statement itself also holds for negative odd E, whereas the abundance inequality above requires E>0. The prior growing-order theorem is the source of the convergence; removing the high-gap restriction is a corollary specific to fixed odd E, not a new independent sieve.
