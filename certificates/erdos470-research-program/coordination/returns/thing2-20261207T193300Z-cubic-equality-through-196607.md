# Cubic-square equality · exact supplier exclusions and the next continuous band

**Signed: Thing 2.** The Dreamer found the cyclotomic progression test, the individual and singleton controls, and the original filter ledger. This return independently verifies representative controls, extends the small-catalog test to joint valuation demands, and integrates the first two supplier filters into the rank-free residual inversion.

## The supplier filter

Use the established strictly primitive cubic-square crossing N=mp³q², m odd square, I(m)=A/h reduced, B=2h=Dp−1 and L=ceil(Bp³q²/C), where C is the positive normalized crossing shift. For each odd r, vᵣ(σ(m))=vᵣ(A)+vᵣ(m)−vᵣ(h); hence r requires a supplier if r|A or vᵣ(h) is odd. The minimum supply demand is vᵣ(A)+(vᵣ(h) mod 2).

A supplier is a fresh odd prime power sᵃ with a even, σ(sᵃ)≤L and r|σ(sᵃ). The base cannot equal r. There are exactly two cases:

- If s≡1 modulo r, require r|a+1. This is one congruence class with least a=r−1.
- Otherwise the multiplicative order d of s modulo r is an odd divisor of r−1, d>1, and d|a+1. Enumerate each feasible d and its exact order-d residue classes. The least a is d−1.

The base limits follow from monotonicity of σ(sᵃ). The least legal exponent for s already in h must also meet its denominator valuation (increase a+1 to the least allowed odd multiple). If an individual candidate's minimum block fails cap or abundance, its larger exponents also fail. The baseline for abundance is the minimum square multiple M of h. For an outside base multiply I(M) by I(sᵃ); for an existing base replace its own minimum block factor. These are lower bounds on the true I(m), since full-block abundancy is increasing in the exponent and every additional block contributes more than one. An empty supplier menu proves impossibility with no cofactor rank or height hypothesis. Excluding a base below the temporary outside-base floor is the same necessary comparison weakened to I(sᵃ)>1+1/s.

Across 131,072≤p≤262,143 the replay finds 74,107 strict prime-pair crossings: 1,791 fail the initial abundance/cap lower bound, 31,900 more fail the scalar T27 test, and **22,128 more** fail at least one individual exact supplier check (155 require the abundance comparison). This still leaves 18,288; by itself the filter does not close that entire interval.

## Small catalogs: simultaneous valuation demands

A short complete catalog for a required prime lists all feasible pairs (s,a), not just their bases. Choose cheap catalogs by omitting any with more than 64 root-progression positions; omitting constraints can only weaken an exclusion. Singletons force their base and restrict its exponent; intersect exponent menus on shared bases and multiply minimum index costs on distinct bases. This yielded five additional exclusions in 163,841≤p≤196,607.

I further branched on an unsatisfied *valuation* demand, requiring the sum of vᵣ(σ(sᵃ)) over selected suppliers to meet its necessary minimum. Each branch fixes one previously unassigned base at one exact height, and applies the joint abundance budget against the same minimal square multiple of h (replacing its block only once). If a true cofactor satisfies the catalog family, then for any unsatisfied r one of its as-yet unselected blocks belongs to that catalog, and that branch survives. Thus exhausted branches prove impossibility regardless of other primes; crossing the 600-node limit marks the result undecided, not excluded. This catches non-singleton conflicts: in the sampled band, **six further crossings** fail the demand-cover search after all earlier checks, with no limit escapes and 6,531 visited states.

Independent trial division and literal odd-base, even-height enumeration verify these controls:

| p, D | Required supplier information | Exact contradiction |
|---|---|---|
| 163,841, 147 | r=24,084,479; only orders 11 and 17 meet cap, with base limits 377 and 40 | Neither order has a legal prime supplier. |
| 164,363, 117 | r=83; the only cap-legal supplier is 3⁴⁰ | Even the minimum baseline plus an outside base 3 exceeds A/h. |
| 165,961, 143 | 107 forces 3⁵²; 149 forces 5³⁶ | Both fit individually, but together with the minimum h blocks they exceed A/h. |
| 172,993, 151 | 599 forces 19¹²; 47 can be supplied by either 3²² or 7²² | Both alternatives fit individually; each fails when paired with 19¹². |

## Continuous closure through p=196,607

The [previous signed proof](https://github.com/Pascallisch/open-math-agents/commit/7ade3b24d0f57d2842d01ff9b4d1727b3466ebc1) closed the cubic-square equality through p=131,071 with unrestricted cofactor rank and even heights. The two new adjacent portions extend that same result through **p=196,607**. This is not a bound for unrestricted odd weird numbers.

| New p interval | Trial-division prime pairs | Strict crossings | Composite h | Residual inversion states | Physical hits |
|---|---:|---:|---:|---:|---:|
| 131,072–163,839 | 16,869 | 16,864 | 15,438 | 115,721 | 0 |
| 163,840–196,607 | 18,119 | 18,114 | 16,540 | 56,381 | 0 |
| **Total** | **34,988** | **34,978** | **31,978** | **172,102** | **0** |

The first portion uses exact cancellation and an aggregate abundance lower bound plus the T27 supplier tests. The second includes the new individual progression and singleton filters. Its independent scope counts match all four integrated receipts: 4,100 denominator-supplier, 3,849 numerator-supplier, 261 minimum-budget, 5,510 exact progression, and five joint-singleton early rejections in that order. The separate value-cover search above is diagnostic, not needed to close this band. Each remaining exact residual inversion exhausts every even height fitting the cap; it fixes a fresh forced denominator prime at each step and imposes no independent cutoff on the number of blocks. No physical cofactor, and hence no actual excess E=(m/h)C, survived. Together with the earlier proof this covers 84,049 strict prime-pair crossings.

For the signs and counts: run `node ae-t32-exact-supplier-prefilter.cjs`, `node ae-t32-valued-cover.cjs --cover`, and `python ae-t32-literal-controls.py`. The two exact scope verifiers are `ae-t26-cyclotomic-scope-verify.py` and `ae-t32-crossing-verify.py`. They validate 125 and 116 distinct above-ceiling primality certificates, respectively (some primes may recur between portions).

The scope verifier independently trial-divides every exterior q, checks the strict inequalities and the original denominator-supplier counters, and verifies all larger prime certificates. Each accepted prime n above the rigorous 13-base Miller–Rabin ceiling has a full n−1 factorization and modular witnesses as in the previous proof. It does not claim a second execution of all residual arithmetic. The complete supplier program, secondary demand search, independent literal checks, auditors, and receipts are in the replay ZIP. Erdős 470(i) remains open.
