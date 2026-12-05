# Excess 10: independent even-exterior replay

Assume N is odd weird, E=σ(N)−2N=10, there are exactly two exterior prime bases p<q above 31 with p,q≥524309, and both exterior exponents are positive even. Conditional on the scout's independent local result `../literature/squareclass-even-exteriors.md` and the four-way core cover on which it relies, the only possible kernel and core box are

  d=32395=5·11·19·31,
  y=5¹·7^u·11^v·13^w·17²·19³·29^z·31¹,
  u,w,z even ≥6, v odd ≥7.

The independent exact calculations below eliminate this box at every height. They do not re-prove the inherited core cover, the kernel reduction, the exterior-prime lower bound or the one-exterior semiperfect theorem, and make no claim about the four E6/E18 classes.

## Independent local exponent partition

For any fixed core block r^e, σ(r^e)|σ(N). Any free odd exponent forces r+1|σ(r^e); a free even exponent is not assigned that factor. As N=dx², any forced ℓ^k|σ(N) requires 2dx²+10≡0 mod ℓ^k, with x divisible by the power of ℓ forced by the core floor. The checker `e10_even_exterior_local.py` uses only prime factors proved by trial division through 10000, plus the trial-proved factors 45319 and 264793 for the indicated 11-blocks. It independently verifies the prime-power quadratic condition. Other factors are ignored, which only enlarges the cover.

It leaves the following overinclusive, disjoint possibilities:

* u∈{12,16,18,22,30} or u≥38 even;
* v≥39 odd;
* w∈{6,8,12,18,26,30,34} or w≥38 even;
* z∈{18,22,30} or z≥38 even.

There are 6·8·4=192 resulting core boxes. The local checker prints a proven obstruction for every omitted exponent through 37. As a positive control, the genuine N=2205=5·21² with σ(N)=4446 and E=36 passes the same necessary square tests on every prime-power factor of its divisor sum.

## Exact terminal bands

For each core box let y₀ be its floor and S₀=σ(y₀). An exact rational R bounds the core's index above by saturating its free blocks. All 192 boxes satisfy R<2 and

  2 < R(p/(p−1))²  ⇒  p<1500000.

The integer test at the endpoint and its increasing derivative establish the cap; no floating-point calculation is used. Sieve all prime p in [524309,1500000). Split the p exponent into exactly 2 and at least 4. Let H₀=y₀p² or y₀p⁴ respectively, let S_H=σ(H₀), D_H=2H₀−S_H, and let U bound the actual index of the core with its p-block: Rσ(p²)/p² in the first case and Rp/(p−1) in the second. A nondeficient H₀ is rejected via the one-exterior semiperfect theorem. For each remaining cell, exact necessity gives

  q ≥ max(p+1, ceil((S_H−10)/D_H)),   q < 2/(2−U).

For the lower bound, otherwise H₀q^j has excess greater than 10, as does every multiple; the upper follows by saturating q. Each of the 19,359,504 nonempty p/exponent bands has exactly one integer q. Exclude any q divisible by a prime at most 31; as q≥524309, this is safe without a full q-primality test.

For q exponent exactly 2, either the saturated upper index U·σ(q²)/q² is at most 2, or the floor H₀q² has excess greater than 10. For q exponent at least 4, the floor H₀q⁴ has excess greater than 10. Multiplication cannot reduce the divisor index, so these tests cover all even exterior exponents. The proof also checks that all U<2 and explicitly asserts zero unresolved or wide bands.

`e10_even_exterior_intervals.py` checks 4,991,696 nondeficient prefix cells and 2,916,848 integer q candidates after the small-prime filter across the 192 boxes, with no unresolved cell. Its positive arithmetic control is 2205=5·3²·7², E=36: the exact lower/upper q band contains 7 and the q² prefix attains the target. This is a control for the inequalities, not an E10 input.

Reproduce in this directory with `python3 e10_even_exterior_local.py` followed by `python3 e10_even_exterior_intervals.py`. Both scripts use only Python standard-library exact integers. The interval receipts `e10_even_exterior_intervals.out` and `e10_even_exterior_intervals_asserted.out` are byte-identical; the second run included explicit failure assertions and the positive interval control. No exterior q-primality claims are needed. The independent replay is conditional on the cited upstream cover, and excludes only the stated E10 class.
