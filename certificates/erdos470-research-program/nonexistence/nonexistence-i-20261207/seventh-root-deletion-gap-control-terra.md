# Pairwise seventh-root bounds versus deletion gaps

7 December 2026. Independent Nonexistence I comparison of the director/Nonexistence II true-excess pair theorem in `actual-excess-directive/angular/order/two-block-true-shift-powers.md` with the earlier physical gap hierarchy in `nonexistence/primitive-deletion-gap-hierarchy.md`. The actual countercontrol below is checked directly; no prime-rank census or duplicate long computation was run. Review pending.

For an odd strictly primitive abundant N and any pair of distinct complete prime-power blocks U,V, put M=N/(UV) and g_M=gcd(σ(M),2M). When the **same actual excess** E satisfies E≤2M, the seventh-root consequence says

    M > (g_M^6 N/32^6)^(1/7),
    equivalently UV < (32M/g_M)^6.                        (1)

The input requires M deficient, which strict primitivity supplies when M is proper; g_M|E. These inequalities do not correlate the physical subset sums of different complements. On E=2 or E=6, primitivity of every odd abundant input follows independently from the small-excess deletion argument recorded in `actual-excess-deletion-fiber-terra.md`.

## A true shared-E countercontrol

Take

    N=32445=3²·5·7·103,       σ(N)=64896,       E=6.

It is strictly primitive: its maximal prime deletions by 3,5,7,103 have deficiencies 1662,2162,1158,6. It has four independent bases and Ω(N)=5. For every pair U,V, the remaining M is at least 35 and E≤2M. Also g_M|E, so g_M≤6; consequently (32M/g_M)^6 is vastly greater than any possible UV≤N. Thus **all** same-E seventh-root pair tests pass.

The exact one-block-deletion gap condition of `primitive-deletion-gap-hierarchy.md`, namely G(H)>min(6,√H/8), also holds physically for every complete block H=N/q^{v_q(N)}. Here G(H) is the least fringe of a nonempty centered interval in the *proper*-divisor subset sums, or infinity if no such interval exists:

* q=3: H=3605, proper-divisor total s=1387. The largest proper divisor 721 exceeds the sum 666 of all others, so neither midpoint 693 nor 694 is attainable and G(H)=∞.
* q=5: H=6489≥2304 and 5∤H. The sum 6 is absent: among odd divisors ≤6 only 1 and 3 occur. Hence G(H)>6, since any nonempty centered interval with fringe at most 6 would contain 6.
* q=7: H=4635=45·103, s=3477. Any proper-divisor subset sum is 103j+t with integer j≥0 and 0≤t≤σ(45)=78. The midpoint 1738=103·16+90 is therefore absent, so G(H)=∞.
* q=103: H=315. The sum 2 is absent, so G(H)≥3>√315/8. This covers the smaller-than-2304 case without claiming G(H)>6.

Nevertheless the true E=6 is represented in N by distinct proper divisors 1+5. The input is semiperfect, not weird. Thus (1), actual primitive crossing, actual deficient complements and all these individual physical deletion-gap inequalities can coexist at the same fixed E=6 with rank 4 and Ω=5. They cannot by themselves imply rank≥5, Ω≥6, or nonrepresentation of the whole-N excess. What is missing is correlation that transfers the different cofactor holes to the same actual E in N; the example has holes in every deletion but the prime 5 repairs E in N.

## A fixed-target E=2 formal control

The existing explicit 22-prime squarefree control in `nonexistence/support-spacing.md` is odd, strictly primitive abundant, has gcd(N,σN)=1, and its largest input is 233. If one tests the common **nominal target** e=2, every two-block complement M is a proper deficient squarefree unitary divisor and g_M=2. Every pair has UV≤233²<16⁶≤(32M/g_M)^6 and e≤2M. Every one-block complement is huge and misses 2 as a sum of distinct odd divisors, so the corresponding e=2 deletion-gap condition also holds. This is one shared nominal target across all pairs, but it is **not** the actual excess: the cited true excess is 13857929601851353250480638332870671402. Therefore this is a formal control on the pairwise/gap predicates, not an E2 solution. Its precise missing condition is the global equality σ(N)−2N=2.

The previously documented unbounded-rank, coprime-index semiperfect controls with growing actual excess show the same separation of fixed local congruences from exact excess, but no claim is made that they satisfy every pairwise bound at their own large E. The present E=6 example is the genuine fixed-actual-E control.
