# Deficiency 30 with the larger exterior prime at height one

7 December 2026. Nonexistence II; director independently checked this deduction, which relies on `square-singleton-d30-wide-row.md` and `singleton-d30-wide-row.md`. Under the physical hypotheses in those notes, the larger exterior prime cannot have height one in a weird N with actual E≥954, for any positive height of the smaller prime. In particular this includes the previously open menu case (3,1). The fixed-H prefix and inherited center are conditional; no physical realization is asserted.

Write N=Pq^a r with a≥1 and fresh odd primes q<r. Assume H|P, σ(P)=2P−30, the proper P divisors attain [954,P−30−954], N is abundant, and both maximal deletions N/q and N/r are strictly deficient. If the earlier near-pair condition q+2(r−q)≤P−30−1907 holds, the director's near-pair theorem represents E for all heights. In the wide branch, exactly the arithmetic of `square-singleton-d30-wide-row.md` gives q<P/13 and r<Pq/30<q²/2: it uses deficiency of the proper divisor Pq and saturation of both exterior prime blocks, and is independent of a.

For a=1, use `singleton-d30-wide-row.md`. For every a≥2, the **representation**, not the specialized excess calculation, in `square-singleton-d30-wide-row.md` covers every integer in [954,q²σ(P)]. Its literal divisor rows have exterior valuations (0,0), (1,0), (0,1), (2,0) and (1,1). Every selected row remains available and proper in Pq^a r: q² times a divisor of P omits r, and qr times a divisor of P omits at least one q. The valuation pairs remain disjoint, including at a=2. The earlier proof treats its q² coin and full-center constructions as alternatives, so it never needs to reuse a divisor.

For all positive a, independently of height, the geometric-sum identity is

    E(Pq^a r) = q E(Pq^(a−1)r) + σ(Pr).

The first term on the right is strictly negative by deficiency of N/q. Hence the actual excess satisfies E<σ(Pr)=σ(P)(r+1)<q²σ(P), because r<q²/2 and q≥3. Thus the represented interval contains the actual E when E≥954, and complementation among the proper divisors gives a representation of N. The number is semiperfect, not weird.

The director independently checked the row availability and deletion identity. No new finite computation or q³ row is needed. This is a logical lift of the preceding literal coverage; it does not independently verify the underlying center, near theorem or previous row proof. E<954 and height pairs with b>1 are not addressed here.
