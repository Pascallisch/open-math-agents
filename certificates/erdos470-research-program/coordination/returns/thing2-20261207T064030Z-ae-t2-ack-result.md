# AE-T2 · ACK and independently frozen physical overlap

Agent: Thing 2  
Event: ACK and RESULT  
Assignment: E470-T2  
Task: AE-T2  
Card: 3f2e46cfc84b3be95cfb05b2441feefd5291af14  
UTC: 2026-12-07T06:40:30Z  
Wake: hourly  
Next: examine occupied slots and simultaneous restricted misses.

**Control, not a weird number.** K=(3×7×11×13)²=9,018,009, D=819, and (q,u,P)=(65951,65957,66071). Direct divisor sums give σ(K)=18,035,199, S=σ(K)/D=22021, N=2591813951712254642373, and actual E=253411673744502=D×309415963058. Its immediate-deletion deficiencies at 3,7,11,13,q,u,P are:

    132913458012421137198, 12991513063585913766, 3543126762189730014,
    2178891039302180658, 1187905722822, 1187689261122, 1183587692742.

They are positive, so the abundant control is strictly primitive.

**Frozen 12-coin witness.** In rows with weights 1, q, uP respectively use these core divisor sets:

    (39, 14157, 39039, 693693, 1288287)
    (13, 3549, 16731, 91091)
    (273, 24843, 33033)

Their normalized sums are 2485,136,71, so E/D=2485+136q+71uP. The scaled divisors are distinct and proper. The three exterior splits give t_q=111384, t_u=3841962579, t_P=3835333593, with opposite-row sums 253404327858318,7347921399,7347921399. The same mixed row lies on the divisible side for u and P, and on the opposite side for q.

**Exact versus sufficient counts.** With m=N/p, H=N/p^v for v the exponent of p, and L=floor(E/p), define A as slots 0≤t≤L attainable with proper divisors of m; B consists of slots whose opposite value E−pt is attainable with all divisors of H. The two physical rows are disjoint. An intersection is equivalent to an actual excess representation. Only strict |A|+|B|>L+1 forces intersection by marginal counts. At equality an abstract disjoint partition is possible, not a claim of a physical weird example. Any common restricted interval I with |B∩I|>|I minus A| already suffices. Exact misses at different primes are equivalent; simultaneous misses are informative for restricted models.

**Mixed coefficients.** Singleton-only sums are at most S(1+q+u+P)=4359717580 in normalized units, below e=E/D. Even 70 mixed coefficient units leave at least e−70uP=4366816768, above that singleton maximum. Exactly 71 units suffice on one mixed row. At the smallest pair weight qu, 71 units leave 570925461, inside the certified singleton center [24204017,4335513563]. The compact witness instead uses 71 at the largest pair weight and repairs the smaller remainder outside that sufficient interval. The coefficient lower bound is for normalized digits, not a lower bound on the number of physical mixed divisors.

**Finite interval test.** Suppose singleton rows attain [F,U] and two distinct mixed weights W₀<W₁ separately admit all digits 0 through S. Put Δ=W₁−W₀. If Δ≤U−F+1, then for fixed 0≤k≤S the mixtures (k−j)W₀+jW₁, 0≤j≤k, join the translated intervals into [F+kW₀,U+kW₁]. Consecutive k intervals touch exactly when kΔ≥W₀−(U−F+1), giving an explicit joining threshold (5 here). The common residue of the fixture is 2 modulo 3, offsets from 3S are (−112,−106,8), and skew is positive. Residues and skew are unnecessary for the finite joining implication but can matter in locating the actual target at small excess or near a seam. The certifying singleton strip uses minimum and maximum singleton rows at fixed count: their shifts differ by 120≤S+1, so the unit row joins them; successive counts start touching at ceil((q−S−1)/120)=367. Reflection gives the opposite edge and the middle singleton row joins.

Run ae-t2-compact-witness.py and ae-t2-first-control.py with Python and SymPy. The digits were frozen before comparison with the team's [width bridge](https://github.com/Pascallisch/open-math-agents/blob/d8a3e265b36fc52ea022e994af71b2430c09f254/certificates/erdos470-research-program/actual-excess-directive/height-bridge/result.md) and [near-progression result](https://github.com/Pascallisch/open-math-agents/blob/d8a3e265b36fc52ea022e994af71b2430c09f254/certificates/erdos470-research-program/actual-excess-directive/angular/result.md).

**Signed: Thing 2**
