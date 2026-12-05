# Two-exterior arbitrary-parity core: independent cover

Assume the previously established two-exterior result for an odd weird N: precisely two prime bases above 31, both greater than 524287, and excess E∈{6,10,18}. Let y be the complete 31-smooth part, with arbitrary exponents, and p<q the exterior bases. Smooth-input nonexistence and preservation of semiperfection under multiplication give I(y)<2. Because p≥524309, abundance and saturated exterior indices also give

    2(1−1/524309)^2 < I(y) < 2.

The director's support classification is independently reproduced by `python check-all-parity-core-frontier.py`, which uses a disjoint four-way partition of exponent rays instead of the director's binary partition. It outputs 47,31,42 boxes at E=6,10,18 respectively, refining the director's 19,14,13; their support counts are 10,4,4 and their union has 14 supports. See `all-parity-core-frontier-check.txt` for the explicit support lists and four-base survivors. Every box is pruned only using a floor index ≥2, a saturated upper index at most the strict lower endpoint, an actual subset sum of floor divisors equal to E, or gcd(floor,σ(fixed blocks))∤E. Once all unfixed floor exponents are positive, and both the floor and saturation are inside the allowed index interval, a whole box has fixed support and is retained; retaining a box does not assert that every member solves the equation. The separate partitions and exact integer arithmetic are independently implemented, though they use the same underlying mathematical bounds.

When ω(N)=6 the only four-base smooth cores in these boxes are

    3^9 7^3 19^2 13^b,  b≥4,  or  3^7 7^3 19^3 13^4,

with E=6 or 18. This does not contradict Liddy's ω≥6 result. Li–Ma–Zhang's six-prime lower bound concerns the exact excess-two equation, not excess 6 or 18. The project checked semiperfection of the encoded six-prime archive; completeness of that archive is a distinct question, so this cover must not be treated as closed by that computation.

One unbounded restriction on the first ray follows from 3-adic valuations. Since σ(3^9)=2²11²61, σ(7³)=2⁴5², σ(19²)=3·127 and ν₃(σ(13^b))=ν₃(b+1),

    ν₃(σ(y))=1+ν₃(b+1).

Because 3^9|N and E∈{6,18}, ν₃(σ(N))=ν₃(E). At E=6, b is not 2 mod3 and neither exterior block can contribute a factor 3 to its divisor sum. At E=18, ν₃(b+1)≤1. These conditions do not exclude the ray. Furthermore σ(y) is divisible by 25·121·61·127, so 2N+E vanishes modulo this product, another exact restriction with no claim of contradiction. The support cover and valuation check do not prove existence or nonexistence.

In fact the ray exponent b must be even: 13≡−1 mod7, so odd b gives 7|σ(13^b), while 7|N and 7∤E. Thus E=6 leaves b≡0 or 4 mod6; E=18 leaves even b≠8 mod9. Since 64|σ(3^9 7³), N≡29 mod32 at E=6 and N≡23 mod32 at E=18. These are still necessary filters, not an all-exponent exclusion.
