# Two shifted factors give a direct route to an odd weird number

**Construction.** Let v be any deficient positive odd integer, let q>2v be prime, and put t=vq+v+1, N=vqt. The three factors v,q,t are pairwise coprime because t≡1 modulo v, t≡v+1 modulo q and q>v+1 (with v=1 the same inequality holds). The identity qt+1=(q+1)(t−v) gives the exact equivalence

    σ(N) = 2N + 2v    if and only if    σ(v)σ(t) = 2v(t−v).

If every prime of t exceeds 2v, all divisors of N at most 2v divide v. They sum to σ(v)<2v. At the stated excess, writing N as a sum of distinct proper divisors would require the unused proper divisors to sum to 2v. Thus any solution under this roughness condition is odd weird. Also gcd(t,σ(t))=1 at any solution. A common prime would divide 2v² by the displayed identity, although t is odd and coprime to v.

**Excess ten.** For v=5 the cofactor equation reduces to 3σ(t)=5(t−5), t=5q+6. In this case *every* solution with q>10 is odd weird. Both q and t are coprime to 3. The only possible divisors of N through 10 are 1,5,7 and none of their subsets sums to 10. The equation gives t≡2 modulo 3. At least one prime congruent to 2 modulo 3 occurs to odd exponent in t, so 3 divides σ(t). Hence t≡5 modulo 9 and q≡7 modulo 9. Also v₅(σ(t))=1 since t≡1 modulo 5.

**Excess eighteen.** For v=9 the equation is 13σ(t)=18(t−9), t=9q+10. If q>18 and all primes in t exceed 18 then any solution is odd weird. The only small divisors are 1,3,9. We have v₃(σ(t))=2 since t≡1 modulo 3. The size bounds below for this row assume t has least prime at least 19.

| Condition on t | Distinct primes of t, exponents unrestricted | Distinct primes of t when t is squarefree |
|---|---:|---:|
| v=5, every solution | ≥7 | ≥14 |
| v=9, least prime of t at least 19 | ≥12 | ≥21 |

For the all-exponent column, let k count distinct primes and let r₁,…,rₖ be the first k allowed odd primes starting at 7 or 19. Then T=max(v(2v+1)+v+1, ∏rᵢ)≤t. An actual solution must satisfy

    (2v/σ(v))(1−v/T) ≤ σ(t)/t < ∏ rᵢ/(rᵢ−1).

The exact comparisons exclude each smaller positive k. At fixed k the bound does not require an upper limit on the prime bases or exponents.

For squarefree t, consider which of the first 18 allowed primes occur. Their set B must exclude any pair r,s with r dividing s+1 because gcd(t,σ(t))=1. Write ℓ=5 with budget 1 when v=5 and ℓ=3 with budget 2 when v=9. The sum of vℓ(r+1) over B cannot exceed the appropriate budget. Among admissible B with j elements, maximize ∏(r+1)/r. The remaining k−j primes, regardless of size, contribute at most the product of (p+1)/p on the **first** k−j primes after those 18. We deliberately allow every such later prime in this upper bound. Taking the maximum over j and comparing with the same lower bound above proves the squarefree column.

A recursive enumeration of admissible sets and a second independent implementation using cached include/exclude recursion reproduce every rational bound in the receipt. The last row marked open in each series is where this upper bound reaches the target. It provides no candidate.

```sh
python -BI check_shifted_witness.py > shifted-replay.txt
cmp shifted-replay.txt shifted-ranks.txt
python -BI audit_shifted_witness.py shifted-replay.txt
```

Team Existence discovered the shifted v=5 and v=9 witness equations and the small-divisor certificates. The director checked them, extended the construction to all deficient odd v, derived coprimality and the modulus-nine constraint, and wrote both rank computations. The Existence team retains the exact positive search. Team Nonexistence can use the reduced equations directly. Both external referee review and the existence of an actual solution are open.
