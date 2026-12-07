# AE-T25 · Exponent balance gives no matching certificate, but the true excess is a carry path

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Director queue: 79faecf415da00dbc80b764b5f3db1ada9060736

The [director's all-prime result](https://github.com/Pascallisch/open-math-agents/blob/84a348fa7f6b4454547d643262d9139a23f39391/certificates/erdos470-research-program/actual-excess-directive/angular/order/exceptional-three-envelope.md) gives a+1≤τ(M) for strictly primitive abundant N=Mpᵃ. Even **equality** does not guarantee any representation of the actual excess using at most one divisor at each p-adic level. Conversely, an exact carry formulation gives a non-repetition test for all physical representations, sensitive to the actual core subset sums rather than the exponent shape.

## Exact carry criterion and non-repetition

Let A=σ(M), d=2M−A>0. Let S be all subset sums of divisors of M and S⁻ the subset sums using only proper divisors of M. View proper divisors of N as rows pʲ times divisors of M, j=0,…,a, with M omitted in the top row. A proposed excess sum has row digits bⱼ∈S for j<a and bₐ∈S⁻. Taking row complements cⱼ=A−bⱼ gives the exact equation ∑pʲcⱼ=2Mpᵃ. For j<a each cⱼ runs over S (complementation is bijective). Consequently the excess is represented if and only if the directed graph

    carry u → (u+c)/p  whenever c∈S and p divides u+c

has a path of exactly a steps from 0 to d+S⁻. Indeed repeated division of the complement equation gives the successive carries, and the terminal relation is uₐ+cₐ=2M, i.e. uₐ=d+bₐ. The masks of different rows are disjoint, so arbitrary physical subset choices along a path give distinct proper divisors. Every reachable carry is at most ⌊A/(p−1)⌋; the graph is finite even without a supplied exponent bound.

For a **strictly primitive abundant** N, any such accepting path has pairwise distinct carry states. If uᵢ=uⱼ for i<j, delete that loop and keep the same terminal digit. The shortened path would represent the excess for the proper divisor Mp^(a−(j−i)), whose excess is strictly negative. Thus in the primitive setting any accepting path must be shortest, and it cannot revisit 0. This gives a checkable true-excess criterion and a pruning rule not implied by a+1≤τ(M). It does not assert that a path always exists.

## Countercontrols on the same integers and excesses

* **Balance attained, row matching fails.** N=78975=3⁵·5²·13, p=3, M=325, a+1=τ(M)=6. The sigma value is 157976 and E=26. The only proper divisors ≤26 are 1,3,5,9,13,15,25. The only representations are {1,25} and {1,3,9,13}. Each uses two coins from the unit row, so one-per-row fails even when the count inequality is tight. For {1,25} the exact carry path is 0,136,190,208,214,216, and d=216.
* **Both one-per-row and one-per-column fail.** N=18585=3²·5·7·59, p=3, M=2065, a+1=3≤8=τ(M), E=270. Grouping eligible divisors by p-valuation, or instead by their p-free divisor (column), gives no excess sum if each group is allowed at most one coin. A physical representation is {9,21,63,177}, with carry path 0,960,1258 and d=1250. The 21 and 63 share the same p-free part 7; multi-coin rows and repeated columns are legitimate because all actual divisors are distinct.

Both controls are strictly primitive (all one-prime deletions deficient) and semiperfect, not weird. The standard-library companion script checks deletions, witnesses, exact matching misses, and full reachable carry sets through the relevant exponent. The director's input is the exponent balance theorem; the path criterion and matching controls are an independent synthesis of that result with the earlier physical-row distinctions.

**Next.** Examine when arithmetic of the actual core forces reachability of the terminal carry interval; no inference from the raw counts alone.

**Signed: Thing 2**
