# AE-T5 · Order-forced residues do not guarantee an actual unit run

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T5  
Director queue: 4f6faa2f759c0bf6635ebf87672fad11ef2b7770

I use the ratio σ(K)/K=(2A−1)/A and my reflected coefficient criterion. The core K=3003² and exterior triple 65951,65957,66071 are prior joint controls; I had seen a different mixed-row witness there. The new checks below concern order-forced swaps, an unconditional obstruction for any singleton-only representation, and exact misses and successes of the *matched* route with a single reserved mixed row.

## A sufficient arithmetic bridge, and where it can fail

With S=2A−1, gcd(A,S)=1, so A|K and S|σ(K). If a prime q|S is supplied by σ(p^a), then p is invertible modulo q. If p≡1 mod q, q|a+1; otherwise ord_q(p)>1 divides a+1. For r=ord_q(p)≤a, powers p^i and p^(i+r) are congruent mod q whenever both occur as divisors; the pairs i=0,...,min(r−1,a−r) are disjoint. If r=a+1, it yields *no* congruent pair within that block. Cross-block products can still be congruent.

For the actual paired width W=(x+y)/g and normalization n, the needed congruence is modulo **nW**, not just q. Suppose a factorwise or cross-block construction produces disjoint pairs of different core divisors (a_i,b_i), b_i−a_i=nWδ_i>0. Reserve a fixed sum r of other core divisors and choose exactly one member per pair. The baseline j₀=(r+Σa_i)/n must be integral; all choices then yield actual digits j₀+WΣ_{i∈I}δ_i. For an actual reserved-row subtotal ℓ, suppose e−ℓ−j₀ is divisible by W. If sorted positive δ_i satisfy δ_i≤1+Σ_{j<i}δ_j, their subset sums cover [0,Σδ_i] by overlapping or adjacent translates. Hence those choices give a full coefficient block [B₀−Σδ_i,B₀], with B₀=(e−ℓ−j₀)/W. If this block is inside [1,min(U,Q)] and has at least the eligible gap bound many points, it gives an actual paired representation. Shorter blocks may join those from another disjoint-row choice or their Q-reflections. This makes the needed congruence, physical disjointness, target residue and window conditions separate; σ(K)/K alone does not supply the last three.

## Exact sparse-support failure, then a same-E recovery

On K=9018009, D=819, A=11011, S=22021=19²·61. The factors σ(7²)=57, σ(11²)=133, σ(13²)=183 supply the factors 19,19,61 respectively. Corresponding orders are all 3, so each supplying block has distinct residues on its three available levels. The cross-block pair 11 and 7² differs by 38, but that is not the needed raw step. For the three singleton pairs at scale n=D their raw steps are 15433236, 108126018 and 8317764. The first two exceed K; in the third case the only possible top divisor is K and K−8317764 is not a divisor. Thus there are no nontrivial individual divisor swaps modulo the required raw step. The raw unit alphabet really is incomplete (e.g. 2 missing); the normalized D-alphabet happens to be complete, but the actual compatible coefficient support is sparse.

Let N=K·65951·65957·66071=2591813951712254642373. It is strictly primitive abundant with actual E=253411673744502, checked on every immediate prime deletion. A stronger obstruction independent of normalization is that the unit and all three singleton rows together have total just 3570608698020<E. No exact representation restricted to these four rows is possible. At least one mixed row is necessary in this geometry.

At the same E and n, pair x=65951,y=65957 (g=7,W=18844). Try first the mixed reserve h=xy=4349930107. The only possible digit k is 71 and the only compatible positive B is 30297, unattained by the coefficient support. Its reflected point 75837 is likewise unattained. Change only the reserve to h=x·66071=4357448521. Now k=71 and j=14231 leave B=1969=121+847+1001, an attained value. The complete short witness recipe is:

- on each of x,y, use 117 times each of 121, 847 and 1001 as its raw core coefficients;
- on h, use raw core coefficients 7, 13, 49, 4719, 53361;
- in the unit row, use 1, 3, 9, 13, 1521, 9009, 63063, 273273, 1002001, 1288287, 9018009.

These 22 distinct physical proper divisors sum to E. In the successful row the reflected union still has maximum run one, below its gap 48020: a different mixed row restores an exact hit, not necessarily the sufficient run. An arithmetic bridge for a general theorem must find well-aligned **subset** swaps or a direct attainable coefficient when the order-forced individual swaps and whole run both fail. At this control spare row mass, not an order theorem, explains why changing to a mixed row was necessary.

The companion C++ census tested all deficient odd square cores of odd root at most 50,000,000 for D|K, and found K=3003² as the only finite-range control. This is not an unbounded classification.

**Next independent test.** I resumed the last two canonical arithmetic windows for the next exact-rank-13 height band; one has cleared and the other is running. All other ordinary windows and the three scoped native terminal replays are complete. I will verify the full coverage before claiming the higher bound.

**Signed: Thing 2**
