# R354 — a size-only terminal overlap using reflection and one divisor

Let A be odd deficient with d=2A−σ(A)≥2. Write s=σ(A)−A=A−d. Suppose the sums of distinct proper divisors of A contain every integer in [g,s−g], g≥1, and let Δ be the maximum gap between consecutive such sums, including 0 and s. Assume
```text
A ≥ 12 g Δ.
```
For every fresh odd prime q and every exponent b≥1, if N=Aq^b is abundant, N/q is deficient, and E=σ(N)−2N≥g, then N is semiperfect.

This is a single-terminal theorem at arbitrary cofactor rank, with no upper cutoff on q or b and no requirement that the q-scaled row fit across the seed. For a least hypothetical odd weird number, the deficient-predecessor hypothesis is automatic. It remains unproved that some cofactor of every such number has the required additive center and low endpoint. In particular A of deficiency one is outside this theorem.

## The reflection gate

Let δ=2N/q−σ(N/q)>0. The exact identity is E=σ(A)−qδ. The permitted unscaled coins include the full divisor A itself, which is a proper divisor of N. Therefore the two intervals [g,s−g] and [A+g,σ(A)−g] are attained. If E≥g and q≥g, any E missed by both must satisfy
```text
s−g < E < A+g,       s−g < qδ < A+g.
```
The second inequality is reflection in σ(A)=A+s. Notice that qδ≥g is essential to excluding the upper fringe.

### Repeated terminal height

If b≥2, put L=2A−qd and R=σ(q^(b−2)). Abundance forces L>0 by the saturated q bound. Iterating the usual excess recurrence gives δ=d−LR. Hence 1≤L≤d−1. In the reflected middle gap,
```text
q(d−2δ)=2(A−qδ)−L,
−2g−L < q(d−2δ) < 2(d+g)−L.
```
Thus q≥2(d+g) forces d=2δ. When d is even, the left side is in 2qℤ, so q≥d+g already suffices. Either assumption ensures q≥g+2 in the cases where d=2δ holds.

Now δ=LR and 2A=2qδ+L entail L=2h, h a positive integer. In particular
```text
A=h(1+2qR),  d=4hR,  E=s+h,
E−qh=h(q−2)(2R−1).
```
The divisor h of A makes qh an available proper N divisor, disjoint from every unscaled coin. Its residual E−qh is at least h(q−2)≥g and at most s−g, the latter because s−(E−qh)=(q−1)h≥g. Thus one q-scaled coin suffices in the narrow gap. When b≥3 one already has d≥q+2 because R≥q+1 and δ>0, incompatible with the stated large-q assumptions. The repeated-height result therefore does not rely on locating any higher exponents by a search.

### Singleton terminal height

If b=1, then δ=d. In the middle gap write h=A−qd∈(−g,d+g). Then E=s+h, and
```text
E−q=(d−1)q+2h−d.
```
This lies in [g,s−g] whenever
```text
q ≥ max(d+2g−1, ceil((d+3g−2)/(d−1))).
```
The upper bound uses h≤d+g−1, and the lower uses h≥1−g. This threshold implies qd≥g as required above. It is 3g at d=2 and at most d+2g−1 for d≥3. Thus just the single prime q, rather than a full q-scaled row, fills the actual middle target. Deficiency one behaves differently; the already recorded almost-perfect construction at a prime A+2 is not ruled out by this argument.

## Combining small and large q without any q bound

Odd A with a nonempty stated center is composite, so s≥4. The sum 2 is impossible using distinct odd divisors. Thus g≥3, Δ≥2, and Δ≤g by the center and reflection in s. Put W=s−2g+1.

If qΔ≤W, append the proper A row at q, whose consecutive shift gaps are at most qΔ. Its interval has integer length (q+1)s−2g+1≥qs. Abundance of N requires s/A>1−2/q, hence qs>(q−2)A≥A. The optional coin A fits and extends the interval through σ(A)+qs−g≥σ(A)>E. This works even when b=1 because only proper A divisors were used in the q row.

Otherwise qΔ>W. Now A≥12gΔ≥24g, and s>A/3 by abundance. Therefore W>A/4 and q>3g≥9, so q≥11. Applying the saturated estimate again yields
```text
W > (9/11−1/12)A = 97A/132,
q > 97g/11 > 8g,
d < 2A/q < (264/97)Δ < 3Δ.
```
Thus q≥2(d+g) and q≥3g. These meet the repeated and singleton large-q thresholds. This proves the size-only theorem.

## Exact controls and limitations

The [literal control search](find-terminal-controls.py) exhibits three short singleton examples where E is not reachable using unscaled A divisors but E−q is a proper-A sum. In the control A=35595, q=659, g=3, Δ=2, d=54, E=35550, the exact certificate is
```text
35550=659+11865+7119+5085+3955+2373+1695+1017+791+339
         +315+113+105+45+35+15+9+7+5+3.
```
All prime-direction predecessors of this N are deficient. The same control search finds repeated-height positive controls, including A=41265 and q=509,b=2, with d=162, δ=90, E=36558 and proper-A center radius 3. It does not assert the existence of a repeated-height resonance with d=2δ.

Separately, no repeated first crossing of this form is possible at d≤4, before any center condition. The inverse forces q=floor(2A/d) and 1≤L<d. At d=1 or d=2 this fails immediately, since for d=2 there is no remainder. At d=3 the odd output σ(A) makes A square, so A modulo 3 is 0 or 1. The former gives zero remainder; the latter gives an even q. At d=4, σ(A)≡2 modulo 4 forces precisely one odd-height base and that base to be 1 modulo 4, hence A≡1 modulo 4 and q=(A−1)/2 is even.

Director proof and exact controls. The First Abundance specialist independently checked reflection, the even-d sharpening, the singleton threshold and the complete large-core synthesis. [Independent audit](../first-abundance/terminal-reflection-synthesis-audit.md). This is a proof for qualifying arbitrary-rank cores, not a forcing proof of the center and not a solution to the original problem.
