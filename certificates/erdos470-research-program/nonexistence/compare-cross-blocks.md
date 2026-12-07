# Squarefree pairs and exponent units

## A squarefree kernel consisting of two twin primes

Suppose σ(N)=2N+2s², s odd and gcd(s,N)=1, with squarefree kernel p(p+2), both primes greater than 3. Set Q=p+2. If t is any odd prime divisor of Q+1, then t|σ(N) and t∤Ns. As N=pQm² the identity modulo t gives (p/t)=1, or (−3/t)=1 since p≡−3. As Q≡1 mod3, t≠3. Quadratic reciprocity now forces t≡1 mod3. The odd part of Q+1 is therefore 1 mod3, and Q+1≡2 mod3 gives v₂(Q+1) odd. If p≡1 mod4 then Q≡3 mod4, so v₂(Q+1)≥3. But N≡p(p+2)≡3 mod8, hence v₂(2N+2s²)=3, while the separately occurring factors (p+1)(Q+1)|σ(N) already have valuation at least four. This proves p≡3 mod4, with arbitrary further square factors and arbitrary odd exponents at the two kernel primes.

## Any squarefree prime support paired into twins

Suppose σ(N)=2N+2 with N squarefree and its primes partitioned into t disjoint pairs c_i−1,c_i+1 of odd twin primes. Then N=∏(c_i²−1), σ(N)=∏c_i(c_i+2). If t were even, N≡1 mod4, whereas σ(N) is divisible by at least 2^(2t), contradicting σ(N)=2N+2 at t≥2. One pair alone is deficient. Thus t is odd and t≥3. Put r=min_i v₂(c_i)≥1. The expansion of N+1 has linear terms ∑c_i² and higher terms divisible by 2^(4r), hence

    (N+1)/2^(2r) ≡ #{i:v₂(c_i)=r}  mod 4.

On the other hand v₂(N+1)=v₂(σ(N))−1≥t(r+1)−1≥2r+2. The number of centers attaining the minimum is divisible by four. If all centers are divisible by 3, applying the same expansion at 3 gives a further restriction: the number attaining the smallest 3-adic valuation is divisible by three because v₃(σ(N))=∑v₃(c_i)>2 min_i v₃(c_i). In particular all centers cannot share the same 2-adic valuation for any number of pairs. These constraints concern paired supports; no such pairing is asserted for general squarefree N.

## Unit refinement for arbitrary odd-ℓ exponent stripping

In the construction of [exponent stripping](exponent-stripping.md) at an odd prime ℓ, each stripped multiplier equals Φ_{ℓʲ}(pᵛ). Writing z=(pᵛ)^(ℓ^(j−1)), it is 1+z+⋯+z^(ℓ−1). If pᵛ≠1 modℓ the sum is 1 modℓ, by Fermat. Otherwise z≡1 modℓ, and expanding zᵗ≡1+t(z−1) modℓ² shows the sum is ℓ modℓ², since ℓ is odd. Thus every multiplier has ℓ-adic unit 1 modℓ, and the identity retains the unit of σ(N′) at every rank. Its additional ℓ-adic valuation is ∑h_p over the stripped coordinates with pᵛ≡1 modℓ.

For N=3ᵃ∏q^(3ᵇ−1) of excess six, a odd, m²=N/3 and q≠3 distinct, all b≥1. Here the unit part of σ(N) modulo 3 is 1. But σ(N)=6(m²+1), so v₃σ(N)=1; if a≥3 then σ(N)/3≡2 mod3, impossible. Thus a=1, and exactly one q≡1 mod3 occurs, at b=1. Also σ(N)/4≡3 mod4 since m is odd. Now σ(3)=4. An even exponent at a prime q≡3 mod4 contributes 1 mod4, so some q≡1 mod4 must occur. The director’s single-prime budget at 3 forces this q to be the distinguished prime r≡1 mod3: otherwise Φ₃(q)≡3 mod4 would have an inert divisor other than 3. Thus r≡1 mod12 and all remaining q≡11 mod12. This rules out all a≥3 and all other support residues in this unbounded common-order family.

More generally write N=ℓᵃT with every exponent in T of the form ℓᵇ−1, ℓ odd and (T,ℓ)=1. Put r=v_ℓ(E) and e₀=E/ℓʳ. We have T≡1 modℓ and the unit of σ(N) is 1 modℓ. The case r>a is impossible since then the unit of 2N+E is 2. If r<a necessarily e₀≡1 modℓ. If r=a then e₀ is −1 or −2 modℓ: otherwise no cancellation occurs and the unit 2+e₀ differs from 1. At e₀≡−1 the valuation of σ(N) is r, exactly the sum of b_t at bases t≡1 modℓ. At ℓ=3 this forces a=v₃(E) whenever the ternary unit of E is 2. In particular there is no N=3m² of excess 2s² with pure cofactor exponent successors powers of 3: a is odd and v₃(2s²) is even. The director pointed out the statement at all 2s²; the earlier E=18s² case is included.

Without a common exponent order, for N=3ᵃ∏t^{e_t} with t≠3 and all e_t even, the ternary unit of σ(N) is ∏_{t≡1 mod3} unit₃(e_t+1) modulo 3. At t≡−1, σ(t^{e_t})≡1. At t≡1, stripping reduces to v−1 where v=unit₃(e_t+1) and the remaining geometric sum is v mod3. Therefore every E=2s² with a odd requires an odd total multiplicity of successor primes ℓ≡2 mod3 over t≡1 mod3. This follows because v₃(2N) and v₃(E) differ in parity, and both have unit 2. The same conclusion holds for E=6 and odd a≥3. These additional orders are at least 5.

## Exact local weight for the director's balanced even-exponent congruence

For positive g and odd prime q, there is an exact identity

    (q−1)[σ(q^(2g))−(−q)^g]=(q^g−(−1)^g)(q^(g+1)−(−1)^(g+1)).

At every prime ℓ|q+1 the difference in brackets has valuation 2vℓ(q+1)+vℓ(g(g+1)/2). For odd ℓ apply LTE to both numerator factors, and q−1 is a unit. At ℓ=2 the odd exponent gives v₂(q+1), while the even exponent n contributes v₂(q−1)+v₂(q+1)+v₂(n)−1. Now N=h∏q^(2g_q) with h coprime to the displayed primes, and E=σ(N)−2N. If ℓ|q+1 at every displayed prime, define W as the minimum of the individual weights just proved and R=∏(−q)^g_q. Then σ(h)R−2hR²−E is divisible by ℓ^(W+vℓσ(h)). When the minimum is unique, equality holds in the valuation: write ∏σ(q^(2g_q))/R as a product of units 1+u_q, and the single minimum term cannot cancel. This refines the director's original common valuation 2 min vℓ(q+1) condition when cofactor exponents contribute additional valuations.
