# Pure-row residue fibers and an unbounded inheritance obstruction

Terra, 2026-12-07. This continues `two-deletion-central-obstruction.md` and the actual-E row-fiber methods of Thing 2 and the director. The previously known strictly primitive control N₀=342225 supplies the regression. The unbounded family below is deliberately nonprimitive; it does not address a least odd weird number.

Let N=M p^a q^b, p≠q prime and gcd(M,pq)=1, with actual E=σ(N)−2N>0. Put

    T=U(M),  A=U(Mp^(a−1)),  B=U(Mq^(b−1)).

Here each U includes full-divisor subset sums and zero. The unit, positive-p-only and positive-q-only masks are disjoint, and all their divisors are proper in N. Thus the exact no-mixed-mask criterion is

    E=u+p x+q y,   u∈T, x∈A, y∈B.                            (1)

For a physical u∈T and an interval [L,U] contained in A, let

    I_u=[ceil((E−u−pU)/q), floor((E−u−pL)/q)]∩Z,
    ρ_u ≡ q^(−1)(E−u) (mod p).

If B contains a y∈I_u in the actual residue class ρ_u, (1) holds. This is a direct same-E sufficient criterion and makes no completeness assumption on B or on all of A; a finite list of actual y digits can be tested. For example, if a known actual consecutive run in B inside I_u has at least p values, it contains the required class. A missing residue fiber does not preclude another u or a mixed-mask representation.

At N₀=342225=25·3⁴·13², E=1983 and M=25, the actual A=U(675) contains [23,542]. With u=0, the interval I₀ contains y=90=25+65∈U(325), and 90≡0≡13^(−1)1983 mod3. The complementary digit is x=271=1+45+225. Thus

    1983=3(1+45+225)+13(25+65)=3+135+675+325+845.

All five coins are distinct and proper. This rechecks the earlier actual strict-primitive control, whose two complete one-deleted cores both miss E.

## Unbounded actual inputs where all pure masks miss

Let r be any prime greater than σ(N₀)=686433, and set N=N₀r², with p=3, q=13, M=25r². Since N₀ is semiperfect, every such N is semiperfect, but N is nonprimitive because N₀ is already abundant. Its true excess is

    E(N)=1983r²+686433(r+1),     E(N)≡686433 (mod r).           (2)

The divisors of N using at most one of the bases 3 and 13 split into r-levels. At level r⁰ their *entire* sum is

    σ(25)(σ(3⁴)+σ(13²)−1)=31(121+183−1)=9393.

All higher r-levels vanish mod r. Since 9393<686433<r, no subset of any unit/p-only/q-only rows can have the actual residue (2); hence (1) fails for every such r. Nonetheless these inputs are semiperfect by inheritance, so physical mixed p-q masks repair their true E. The infinitely many r follow from the infinitude of primes, not a numerical search. This is a genuine unbounded obstruction to a universal pure-row theorem without primitivity; it does not show that a strictly primitive or least-weird input has this behavior.

`pure-row-residue-check.py` verifies the regression interval, digits and five coins, and checks the exact actual E and residue calculation at one prime r. The infinite-family proof is the displayed congruence and mass bound.
