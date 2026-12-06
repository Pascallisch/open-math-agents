# Audit: prime-progression interval and fixed-degree amplification

Fix even M and an odd deficient H. The following arguments verify the stated asymptotic interval construction and amplifier. They use the prime number theorem in the fixed progression 1 modulo M and Siegel–Walfisz uniformly for moduli O_M(log x); no effective finite starting point is asserted. Their output is an interval of proper-divisor subset sums, not a claim that the actual excess lies in it.

## First-crossing placement and prime-sum interval

Take all exterior primes p≡1 (mod M) starting at x. For any fixed C, their reciprocal mass in [x,Cx] is O_{M,C}(1/log x). Since I(H)<2, for sufficiently large x the entire block lies in a deficient prefix. Continue through later primes in the progression to the first crossing; the previous strict-primitivity argument applies when x is sufficiently large. Thus every prime selected below divides the eventual first-crossing N.

In [x,5x/4], pair consecutive progression primes disjointly. There are ≫_M x/log x pairs, and their total gaps are O(x); after discarding long gaps, ≫_M x/log x pairs have gap Md with 1≤d≤D=C_M log x. Since Σ_{d≤D}1/d≪log log x, some common d has

    d n_d ≫_M x/(log x log log x).

Selecting the lower member of each of its n_d disjoint pairs, and optionally swapping any chosen pairs, changes the sum by exactly Md t for every 0≤t≤n_d.

Choose r modulo d with gcd(r,d)=gcd(1+Mr,d)=1. For any prime ℓ|d dividing M, avoid r=0 modulo ℓ. If ℓ does not divide M, it is odd because M is even; avoid the two residues 0 and −M⁻¹ modulo ℓ. The Chinese remainder theorem combines these choices. For d=1 the following residue-completion stage is empty.

Take d−1 disjoint length-L windows in [3x/2,7x/4], L=x/log⁶x. In each, choose a progression prime p≡1 (mod Md) in the first half and q≡1+Mr (mod Md) in the second. Siegel–Walfisz supplies both uniformly: Md=O_M(log x), while the half-window length ≍x/log⁶x dominates the uniform error. Each switch adds a positive multiple of M whose quotient modulo d is r. Prefix switches 0,…,d−1 attain all residues modulo d. Their maximum total cost is at most (d−1)L. Intersecting the d arithmetic progressions from the first pair family therefore yields a common M-lattice interval whose endpoints lose at most (d−1)L and whose span before this erosion is M d n_d.

Now choose M−1 pairwise disjoint triples {c_i,a_i,b_i} in further disjoint prime slots, with a_i,b_i near 2x, c_i near 4x, 0<a_i+b_i−c_i<L, and all three ≡1 (mod M). For example, using slots of width L/10 near 2x+10iL and 2x+(10i+1)L makes the possible c_i intervals [a_i+b_i−0.9L,a_i+b_i−0.8L] disjoint across i. The fixed-modulus prime theorem supplies a c_i in each. Starting with c_i, the switch to {a_i,b_i} increases the sum by a number congruent to 1 modulo M. Prefix switches give every residue modulo M with total cost <(M−1)L. Intersecting the translated lattice intervals leaves an ordinary interval of span at least

    M d n_d − (d−1)L − (M−1)L,

which is ≫_M x/(log x log log x). The pair, residue-switch and triple slots lie in disjoint parts of [x,5x], so no bare prime is reused. Endpoint conventions permit adjacency; the estimate is asymptotic and remains valid after integer rounding.

## Amplifier and row independence

Let I be an attained integer interval of subset sums from a finite set C of distinct divisor coins, and let p<q be fresh primes not dividing any member of C. For each S⊂C, choose qc for c∈S and pc for c∉S. These are distinct actual divisor coins, and their sum is

    p Σ_{c∈C} c + (q−p) Σ_{c∈S}c.

Thus an arithmetic interval of step Δ=q−p and span Δ·span(I) is attained. If an independent ground set supplies an ordinary interval J of span at least Δ−1, its translates join, producing an ordinary interval of span Δ·span(I)+span(J). This uses exactly one of pc,qc for every c, and does not reuse any coin in J.

For each of finitely many fixed stages, choose p,q in a fresh fixed-dilation block so that x/log²x≤q−p≤3x/log²x. Uniform progression-prime estimates provide primes in appropriately separated subwindows of length comparable to x/log²x. In another disjoint fixed-dilation block construct a bare-prime reservoir J by the first part; its span ≫_M x/(log x log log x) is eventually at least Δ−1. At the next stage use ground set pC∪qC∪C_J. The stage primes and reservoir primes are fresh relative to all factors already in C, so products remain distinct and squarefree. Their exterior degree grows by at most one; reservoir coins have degree one. Because H>1, every such exterior product is a proper divisor of N.

For fixed k, k−1 repetitions therefore give a proper-divisor subset-sum interval of span

    ≫_{M,k} x^k/(log^{2k−1}x log log x),

using exterior-product degree at most k. All stage blocks can be placed inside [x,C_k x] for fixed C_k, whose total reciprocal prime mass is still O_{M,k}(1/log x), so the entire construction precedes the eventual first abundance. Offsets may be very large, and neither this interval nor its amplifications is known to contain E.
