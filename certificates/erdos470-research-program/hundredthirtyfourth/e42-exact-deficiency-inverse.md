# Global repeated-block compression and exact small-deficiency inverse for E42

Team Existence derived the divisor identity and small-base restrictions, and independently implemented modular-root replay. Director derived the fixed-deficiency square inverse, the independent exact integer replay, and checked the proof. Scope is the one-odd-block exact E42 construction, not odd weird nonexistence.

Write V=q^a B, B=H² rough above 42, q>42 fresh, a odd and Δ=15B−13σ(B). The exact equation 13σ(V)−15V=7 implies positivity of Δ directly from
```
Δ q^a=13σ(B)σ(q^(a−1))−7>0 .
```
(This proves strict positivity without needing to rule out equality from a weaker index inequality.) Put L=σ(q^(a−1)), K=15B−Δq. By q^a=(q−1)L+1 the exact equation becomes
```
K L=Δ+7,             15H²=K(qL+1)−7q .
```
Thus K≥1 and L divides Δ+7. At a=1, the old explicit q=(13σ(B)−7)/Δ applies. For a≥3, necessarily Δ≥q²+q−6. The only q in [43,103) with q≡1 mod3 and (q/13)=1 are 43,61,79. First two fail the forced character 105 at output primes 11 and 31 dividing q+1; third would contribute a factor 5 to σ(V), impossible. So q≥103, whence Δ≥10706 for every repeated candidate, independent of the rank or size of H. In the singleton case Δ divides 15H²−7 and every odd prime dividing Δ avoids 3,5,7 and splits for character 105 (multiply the congruence by 15). This condition need not hold for repeated blocks.

At any fixed Δ, the repeated block is in a **finite exact inverse**: for each q and odd a≥3 with L|Δ+7, determine K and then the unique possible H from the square test. Verify its rough support, freshness and actual divisor sum. Unlike the fixed H inverse, the repeated branch can now be enumerated by deficiency without placing a bound on the rank of H in advance. At a=1, this reverse enumeration leaves q unbounded, so the repeated result says nothing about the singleton branch.

For 0<Δ≤10⁷, q≥103 gives a=3 if repeated, and q≤⌊√(10⁷+7)⌋. The director enumerated all q,a,K with 1≤K≤⌊(10⁷+7)/L⌋, including primes not required by the remaining local filters: 420 exponent/base pairs, 16,562 integer tuples, no arithmetic square even before checking σ(H²). Team Existence solved instead
```
H² ≡ −7q·15^(−1) (mod qL+1)
```
and checked the exact interval for H. If gcd(15,qL+1)>1 then there is no solution, since that prime divides neither 7 nor q. Among 51 coprime moduli there were 16 residue roots and no H anywhere in the corresponding exact intervals. Both replays are supplied. The finite bound follows from the unrestricted divisor identity; no assertion is made for Δ above it.
