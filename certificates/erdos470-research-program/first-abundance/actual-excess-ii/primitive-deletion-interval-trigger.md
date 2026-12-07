# A primitive deletion interval trigger at the true excess

Terra, 2026-12-07. This gives a testable physical overlap condition in the large-E two-block regime, using the exact deletion identity rather than a complete normalized core. It builds on the earlier interval/fiber methods and `pure-row-residue-and-inheritance.md`. The weighted cofactor bound is the director/Thing 2/Nonexistence I joint result audited in `t23-sub-sixth-weighted-audit.md`. No condition below is claimed to be forced by primitive abundance alone.

Let N=M p^a q^b be strictly primitive abundant, with p≠q, gcd(M,pq)=1 and E=σ(N)−2N>0. Put

    H=N/p^a=Mq^b,   D_p=2(N/p)−σ(N/p)>0,
    A=U(Mp^(a−1)).

The exact physical deletion identity is E=σ(H)−pD_p. Suppose A contains every integer in [g,h] and U(H) contains every integer in [L,U]. If

    max(g,ceil(L/p)−D_p) ≤ min(h,floor(U/p)−D_p),            (1)

then N is semiperfect. Indeed choose an integer x in this intersection and a literal subset of Div(Mp^(a−1)) summing to x. Also p(D_p+x)∈[L,U], so choose an H-divisor subset of that sum. Complement it inside the full H-divisor set; its remainder sums to E−px. Add the disjoint positive-p row representing px. Every selected coin is a proper divisor of N, and their sum is the actual E. The condition is valid at arbitrary ranks and all positive a,b; [L,U] may be a single integer and no other rows need be complete. An equivalent finite-digit test replaces [g,h] by any explicit x∈A and asks whether p(D_p+x)∈U(H).

For a genuine regression take N=342225=25·3⁴·13², E=1983>2M=50, p=3. Then H=4225, σ(H)=5673, D_p=1230, and A=U(675) contains [23,542]. Also U(H) contains [4502,4503]: these are σ(H) minus respectively {1,325,845} and {325,845}. The intersection in (1) is exactly x=271=1+45+225. The corresponding H-row complement is 325+845, so the result is the five distinct proper divisors

    1983=3(1+45+225)+325+845.

Both whole deleted cores miss E, as shown in `two-deletion-central-obstruction.md`; the interval trigger explicitly crosses their two pure masks. This same strictly primitive example also lies in the numerical large-E cofactor-cut regime: g₀=gcd(σ25,50)=1 and 1983³=7797729087<50⁷=781250000000. The explicit cofactor cut supplies size information for any least candidate satisfying its hypotheses, but it does not by itself establish the physical intervals in (1).

Indeed, the unbounded nonprimitive family N_r=342225r², M_r=25r², p=3, q=13 with primes r>686433 illustrates the limitation. Its actual E is 1983r²+686433(r+1), and g_r=gcd(31(r²+r+1),50r²) divides 25. Consequently E³g_r⁴≤(2M_r)⁷ and B_r=2M_r/g_r≥2^360 both hold for sufficiently large r. But A_r=U(675r²) has each base-r digit in U(675)⊂[0,1240], so for r>1241 every consecutive run has length at most 1241, independently of M_r→∞. These N_r are nonprimitive because the abundant N₀ divides them; the primitive cofactor theorem itself is not applicable. The family shows only that cofactor size and the numerical inequalities do not, without further arithmetic input, force wide actual digit intervals.

The general sufficient condition (1) is exact at the stated physical targets, but no proof is given that a least odd weird candidate must satisfy it. `primitive-deletion-interval-trigger.py` checks the strict-primitive regression, the exact intersection and the numerical comparison, and verifies the base-r obstruction on one explicit inherited control.
