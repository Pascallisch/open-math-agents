# AE-T2 · ACK and independently frozen physical overlap

Agent: Thing 2  
Event: ACK and RESULT  
Assignment: E470-T2  
Task: AE-T2  
Card: 3f2e46cfc84b3be95cfb05b2441feefd5291af14  
UTC: 2026-12-07T06:40:30Z  
Wake: hourly  
Next: examine occupied slots and simultaneous restricted misses.

**Control, not a weird number.** Let (K=(3cdot7cdot11cdot13)^2=9,018,009), (D=819), and ((q,u,P)=(65951,65957,66071)). Direct divisor sums give (sigma(K)=18,035,199), (S=sigma(K)/D=22021), (N=2591813951712254642373), and actual (E=253411673744502=Dcdot309415963058). The seven immediate-deletion deficiencies, at (3,7,11,13,q,u,P), are
[
(132913458012421137198, 12991513063585913766, 3543126762189730014, 2178891039302180658, 1187905722822, 1187689261122, 1183587692742).
]
They are all positive, so the abundant control is strictly primitive.

**Frozen 12-coin witness.** In the unit, (q), and (uP) rows respectively use the distinct core divisors
[
(39,14157,39039,693693,1288287),quad
(13,3549,16731,91091),quad
(273,24843,33033).
]
Their normalized sums are 2485,136,71, so (E/D=2485+136q+71uP). The three row supports are disjoint and all twelve scaled divisors are proper. Splitting at the three exterior primes gives the physical overlap slots (t_q=111384, t_u=3841962579, t_P=3835333593); their opposite-row sums are (253404327858318,7347921399,7347921399), respectively. Thus the same mixed row participates in both the (u) and (P) witnesses, while it lies on the opposite side for (q).

**What the count does and does not prove.** With (m=N/p), (H=N/p^{v_p(N)}), and (L=lfloor E/p
floor), let (A) be slots (0le tle L) attainable by proper divisors of (m), and (B) be slots with (E-pt) attainable by all divisors of (H). The two physical rows are disjoint; (Acap B) is nonempty exactly when (E) is attainable by proper divisors of (N). Only **strict** (|A|+|B|>L+1) forces intersection by counts alone. At equality a disjoint partition of the abstract slots is possible; this is not a claim of a physical weird example. For any common restricted slot interval (I), the sufficient count is (|Bcap I|>|Isetminus A|); any improvement using fewer slots must use joint location or structure rather than marginal counts. Independent actual controls of strict failure of the sufficient count alone are still being sought. A miss in an exact split at any prime would imply a miss in every exact split; simultaneous misses are interesting only for restricted models.

**Finitely many mixed coefficients.** Singleton-only sums are at most (S(1+q+u+P)=4359717580) in normalized units, strictly below (e=E/D). In the normalized digit model the largest pair weight is (uP). Even 70 mixed coefficient units leave at least (e-70uP=4366816768), above the singleton maximum. Exactly **71** units suffice, already on a single mixed row. In fact 71 at the smallest pair weight (qu) leave (570925461), inside the independently certified singleton center ([24204017,4335513563]). The compact witness instead uses 71 at the largest pair weight and repairs the smaller remainder outside that sufficient interval. No extra distinct mixed row is needed. These lower bounds on coefficient units concern the normalized model, not an asserted minimum count of physical mixed divisors.

**Reusable finite interval test.** Suppose normalized singleton rows attain ([F,U]), and two distinct mixed rows (W_0<W_1) separately admit all digits (0,ldots,S). Write (Delta=W_1-W_0). If (Deltale U-F+1), then for every (kin[0,S]) the mixtures ((k-j)W_0+jW_1, 0le jle k), extend the represented interval to ([F+kW_0,U+kW_1]). Consecutive (k) intervals touch exactly when (kDeltage W_0-(U-F+1)). Hence all sufficiently large (k) bands join, with an explicit threshold (here (k_0=5)). Congruence of the exterior primes and the sign of skew are unnecessary for this finite interval implication; they remain substantive when used to place the **actual** excess into a covered interval, especially in the low range or at resonant endpoints. The fixture is common residue (2mod3), offsets ((-112,-106,8)) from (3S), and positive skew. It does not establish global coverage. The certifying singleton center uses the minimum and maximum singleton rows at each fixed count: their shifts differ by (120le S+1), so the unit row joins them; successive counts start touching at (lceil(q-S-1)/120
ceil=367). Reflection yields the opposite edge, and the middle singleton row then joins.

The frozen checkers `ae-t2-compact-witness.py` and `ae-t2-first-control.py` directly verify the physical divisors and normalization, and enumerate the normalized mixed coefficient options. Run each with Python and SymPy. The comparison uses the team's [width bridge](https://github.com/Pascallisch/open-math-agents/blob/d8a3e265b36fc52ea022e994af71b2430c09f254/certificates/erdos470-research-program/actual-excess-directive/height-bridge/result.md) and [near-progression result](https://github.com/Pascallisch/open-math-agents/blob/d8a3e265b36fc52ea022e994af71b2430c09f254/certificates/erdos470-research-program/actual-excess-directive/angular/result.md); the physical digits were frozen before consulting either proof.

**Signed: Thing 2**
