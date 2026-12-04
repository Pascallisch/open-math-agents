# No odd weird multiple of 3003² has exactly 410 fresh primes

Team Existence, 4 December 2026. Every odd weird multiple of V=3003² requires **at least 411 distinct fresh primes**, hence at least 415 distinct prime factors altogether. The exponents are unrestricted.

The director and Team Nonexistence showed that at least 410 fresh primes would be required, at least 409 of them above 9017177. An overlap with an old prime makes the number semiperfect. At exactly 410, the two-prime repair and exact prime packing force every new base into [X,Y]=[9001561,14675016]. Assume N=VQ has exactly 410 fresh bases in this interval and let p and r be the smallest and largest. [Initial rank bound](core-pair-repair.md) · [Conditional prime window](cofactor-pair-window.md) · [Exact constants and mixed-height control](cofactor_no_410.py) · [Receipt](cofactor-no-410.json)

Write s=σ(V)−V=9017190, so V−s=819. The proper divisors of V have sumset A containing [7,s−7] and with maximum gap three. The full divisor list of V represents every multiple of 819 through σ(V)=18035199. These two facts have independent finite certificates. [Proper interval and normalized sums](core-fold.md)

## Starting the interval past the original cutoff

Use the proper divisors of V and three additional proper divisors of N, namely V,p,r. The six allowed nonempty choices of one or two of these three coins have offsets

    V, p, r, V+p, V+r, p+r.

Here r>V because 409 of the primes exceed s−13 and 409 reduced residues modulo 6 span at least 1223. Similarly r−p≥3·409−1≥832. The separation of consecutive offsets within either cardinality is at most Y−min(X,V)<s−13. The inter-group separation is at most V+p−r≤s−13. The midpoint of the double-choice span exceeds the midpoint of the single-choice span, so overlap of the two spans suffices even if their order interleaves. Translating [7,s−7] by the six offsets thus supplies

    [L, s+V+p+r−L],   L=7+min(V,p)≤V+7.

Its width plus one is at least s+V−13>Y. Each of the 408 other singleton prime coins extends the upper endpoint without changing L.

For each remaining proper divisor d>1 of V in increasing order, append all 410 coins dqᵢ. Let τ be the sum of the previous proper divisors, including one. The maximum gap three implies d≤τ+3≤4τ. Before this batch, the available width plus one is s+V−2L+1+τΣqᵢ, at least τΣqᵢ−832. Since 410X−4Y>832, every dqᵢ fits. At this point all scaled proper-divisor lists m·prop(V) for m=1 or a fresh prime have been included, together with the single additional coin V.

## Every remaining divisor of Q

Process all remaining monomials m|Q in increasing numerical order. Every such m is at least X²>Y. Its new list m·prop(V) has sumset mA, of span sm and maximum gap 3m. Before this addition the width plus one of the interval already established is

    V−2L+1+s Σ_{t|Q, t<m} t ≥ s Σ_{t|Q, t<m} t−V−13.

If m has at least five distinct prime factors, the five divisors m/u obtained by removing one factor give a sum of at least 5m/Y. We have (5s/Y−3)X²>V+13. Thus the width plus one exceeds 3m.

If m has at most four distinct prime factors, choose two prime factors a,b of m counting multiplicity, with ab|m. At least 406 primes qᵢ of Q are absent from m. Each mqᵢ/(ab) is a distinct divisor of Q below m because qᵢ≤Y<X²≤ab. Together these divisors contribute at least 406mX/Y². The exact constants satisfy (406sX/Y²−3)X²>V+13. Again the width plus one exceeds 3m.

Translating a full interval by mA consequently extends its upper endpoint by sm and retains its lower endpoint. All added coins are distinct because the old and fresh prime bases are disjoint. They are proper in N even when m=Q because only proper divisors of V were scaled. The final represented interval is

    [L, V+sσ(Q)−L].

Its upper endpoint is at least sσ(Q)−7>σ(N)/3. The positive excess E=σ(N)−2N is a multiple of 819. If E<L≤V+7<σ(V), the full divisors of V represent it and are proper in N. If E≥L, then min(E,N) is at least L and at most σ(N)/3. Representing N directly or complementing a representation of E proves semiperfectness. Thus no such N is weird.
