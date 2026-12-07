# Multiplicative support for affordable donor residues

Terra, 2026-12-07. This strengthens the p−1 donor criterion in `primitive-donor-residue-window.md`. It gives exact physical costs and a genuine strict-primitive countercontrol to removing the remaining magnitude condition. There is no assertion that one of the support hypotheses must hold in an odd weird candidate.

Let N=M p^a q^b, p≠q odd primes, gcd(M,pq)=1, and E=σ(N)−2N>0. Set T=Mq^(b−1) and A=U(Mp^(a−1)). A donor set is a set of distinct divisors of T; each represents a distinct physical q-row coin after multiplication by q. A reserve B₀ is a separate subset of Div(T), with sum b₀, disjoint from every donor. Write S for the total donor sum.

If donor subset sums cover Z/p and A contains a physical interval [g,h], the same-E window

    pg+q(b₀+S) ≤ E ≤ ph+q b₀                                  (1)

forces an exact representation E=p x+q(b₀+v), with physical x∈A and v a donor subset sum. Indeed choose v in the required residue class and use the two bounds to place x in [g,h]. The masks are distinct and proper. A cheaper one-residue check uses μ_ρ, the smallest actual donor subset sum in the required residue: it suffices that pg+q(b₀+μ_ρ)≤E≤ph+q(b₀+μ_ρ). That replaces the worst-case S by the cost of the actual residue, but another nonminimal representative may work even when this test fails.

## Small-divisor and radix support

Two independent multiplicative support certificates guarantee full donor residue coverage and explicit costs.

**Divisor-count certificate.** If F|T and τ(F)≥2p−3, at least p−1 divisors of F are at most √F, by pairing d with F/d. Choose p−1 of them. Each is nonzero mod p; iterated subset sums cover Z/p, since a proper subset cannot be invariant under addition of a nonzero field element. Their total cost is at most (p−1)√F. Any prescribed reserve must avoid the selected divisor coins. This condition is sufficient, not necessary.

**Radix certificate.** Let ℓ be a prime, c∈{2,…,p−1}, k the least integer with c^k≥p, and suppose ℓ≡c mod p. Suppose ℓ^(k−1)H|T, gcd(ℓ,H)=1, and H has c−1 distinct divisors w₁,…,w_(c−1) all in the same nonzero residue class α mod p. Select the k(c−1) divisors w_j ℓ^i, 0≤i<k. They are all distinct by ℓ-height; at each level selecting d_i of them supplies residue α d_i c^i, for every digit 0≤d_i≤c−1. Hence the subsets cover α·[0,c^k−1] modulo p, i.e. all of Z/p. Their exact total cost is

    S=(Σw_j)(ℓ^k−1)/(ℓ−1).                                  (2)

For c=2 use H=1,w₁=1. Thus if a divisor ℓ of T satisfies ℓ≡2 mod p and ℓ^(k−1)|T, only k=ceil(log₂ p) independent physical coins are needed. Fewer coins do not necessarily mean lower cost: (2), not their count, must be compared with the actual E window. Reserve coins must still be disjoint; they may use other ℓ-heights or other literal divisors.

The earlier actual example p=3,q=13,N=342225 uses ℓ=5≡2 mod3, k=2, donor coins 1,5 of total 6, and reserve 25+5q=90. The interval A⊃[23,542] follows from 675|Mp^(a−1), as checked in the earlier note. Its true E=1983 satisfies (1) and gives the known five-divisor witness. The divisor-count certificate also sees F=25, since τ(25)=3=2p−3; its generic cost bound 10 is weaker than the actual 6.

## Actual primitive countercontrol to residue-only forcing

The numerical window cannot be discarded. Use the same strictly primitive N=342225 but choose donor modulus p=13, other base q=3, M=25, so a=2,b=4 and the true E is again 1983. Then T=675 and A=U(325). The five distinct divisors 1,3,5,9,15 of T have total cost only 33 and their subset sums cover every residue mod13; in particular qS=99<E. Nevertheless, for *every* one of their subset sums v, any integer x=(1983−3v)/13 lies between 145 and 152. The core A has σ(325)=434 and misses its central gap (109,325), so none of those donors can produce a hit. In the actual required residue the least donor sum is v=24, giving x=147, explicitly inside the gap.

Other physical donors do repair this same E: 1983=13·90+3·271, with 90=25+65∈U(325) and 271=1+45+225∈U(675). Thus full, affordable residue coverage is not itself a counterexample to semiperfection; it refutes the proposed automatic bridge from donor coverage to the target window. The strict primitive property and true E are verified in `multiplicative-donor-support-check.py`, which also checks all 13 residues and the positive p=3 regression. There is no broad rank or prime search.
