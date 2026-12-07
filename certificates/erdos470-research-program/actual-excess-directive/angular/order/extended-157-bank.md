# A larger range of primes and targets for the repaired divisor representation

Use the full physical hypotheses of the [third-row 157 argument](../../../first-abundance/actual-excess-ii/third-row-157-extended.md), except for the three restrictions explicitly replaced below. In particular N=Kpuz, K is an odd deficient unitary core, D=2K−σ(K)>0 divides K, A=K/D, 225q|D, gcd(A,15q)=1, q>5 is prime, q≠157, B=157^k exactly divides K, and B≥4(q+1). The first-variance identities and the same actual excess in the original proof are required. Let s=v₁₅₇(A), b=k−s, A₀=A/157ˢ. Choose a prime r≠q dividing A₀, put rʰ∥A₀, A₁=A₀/rʰ, and C=rʰ+r^(h−2)+⋯ with the last exponent positive.

The same conclusion, a representation of the actual excess by distinct proper divisors of N, holds under the following wider simultaneous conditions.

* The permitted choices for r are **every prime from 7 through 151, and also 163, 173, 179**. This is a sufficient list. The earlier exclusion of 7 from actual cores makes that entry vacuous in the corresponding stratum.
* The complementary-target parameter may satisfy **0<L≤(6−1/900)A**, in place of 0<L≤A/6.
* Write tᵢ for each prime base in an ordering of the complete blocks of A₁ and Pᵢ for the product of the earlier blocks. It suffices that **tᵢ≤99(q+1)BCσ(Pᵢ)+1** for every i, in place of the coefficient 7. Any one successful ordering suffices.

The original list had five primes. The newly permitted values of L approach the intrinsic endpoint 6A at which J=D(6A−L)/(75q) vanishes. The theorem does not force such a supplier or control the remaining exterior primes.

## The literal divisor intervals

Let V be the subset sums of Div(225), and Hᵣ=V+rV, the subset sums of Div(225r). Set U=100r. Define g as one plus the largest missing integer in [0,U] and Mᵣ as the maximum, over residues modulo r, of the smallest representative in V. Direct exact enumeration for each listed r verifies all of the following. The sorted elements of Hᵣ through U include 0 and U, their maximum consecutive gap is two, [g,U] is present, and U−g+1≥314. Every residue has a representative in V. Also

    U·157²−g+1 ≥ g r²,
    max(g/(157²r), (r g+Mᵣ)/(157²r²)) · (25/24)·(450/403) < 1/300.

These are finite integer or rational inequalities. The replay prints each g and Mᵣ. The actual hypotheses imply B≥157² because σ(K)=2K−D is odd, hence K is a square, so its positive 157-exponent k is even. [Exact replay](check-extended-157-bank.py) · [All 36 records](extended-157-bank.out)

For any k≥0, subset sums of Div(225r·157ᵏ) contain [g,U·157ᵏ]. Start with the verified interval at k=0. At the next step the preceding interval is translated by 157ᵏ times each verified digit through U. The largest jump is 2·157ᵏ; the preceding interval has at least this many integers since U−g+1≥314. All the translates join and the right endpoint is at least U·157ᵏ. Valuations at 157 distinguish the new divisors. This proves the induction.

Pair the r-levels (h−1,h),(h−3,h−2),… using these disjoint banks. After removing their common multiplier (1 for h odd, r for even), the scales are 1,r²,r⁴,… . Each raw bank attains 0 and every integer of [g,UB]. Adding the next bank scaled by r^(2j) creates gaps of at most g r^(2j) between translates. The previous width plus one is at least that value because UB−g+1≥g r² and the highest previous scale is r^(2j−2). Therefore the normalized bank fills [g,UB∑r^(2j)]. For h odd the result is [g,100BC]. For h even this first produces all **multiples of r** from rg through 100BC. The unpaired level zero has the separate divisors of 225. Given W from rg+Mᵣ through 100BC, subtract a representative in V of W modulo r, at most Mᵣ, and fill the remaining multiple from the pairs. This step implements Dot's parity repair. Thus the original units, before scaling by the cofactor weights, have the full interval [G,100BC], where G=g at odd h and G=rg+Mᵣ at even h.

## Matching the actual target after all other inputs

The rational inequalities imply G≤BC. Every unit bank supports a translation by G of all digits 0,…,w for w=99BC. Apply the [original moving-weight construction](../../../first-abundance/actual-excess-ii/arbitrary-safe-suppliers.md) using w in place of 7B. At each new block, the ordinary placement works up to wσ(Pᵢ)+1; an additional q-weight placement works up to (q+1)wσ(Pᵢ)+1. The total selected weight T contains all unscaled divisor weights of A₁ and has T/σ(A₁)≤1+7q/(6w)≤25/24 by the same geometric sum over growing prefix divisor sums. Only q-exponents 0 and 1 are used. Every group is disjoint from every other by its A₁ and q valuations. Hence the translated interval [GT,(G+w)T] is physically represented.

As 225A₁ divides the deficient core K and A₁ is coprime to 225, σ(A₁)/A₁<450/403. The finite inequalities, using h≥1 for odd h and h≥2 for even h, give GT/(BA₀)<1/300. Also (G+w)T≥99BC A₁≥99BA₀. The required integer is W=18A₀B−3L·157ᵇ=(18−3L/A)A₀B. In the stated range it lies between A₀B/300 and 18A₀B. It is thus represented, and the original complement construction gives a representation of the same actual excess E using distinct proper divisors of N.

**Attribution.** Dot independently found the original even-height error, supplied a valid level-zero repair, and checked it at 7,850 interval endpoints and residues and on 750 literal tower constructions. The Nonexistence II lead independently reconstructed it, and the director checked the bounds and replay. The director developed the fixed lower endpoint across 157-adic layers and paired r-layers, the larger moving cutoff and target range, and the finite list of 36 suppliers. Nonexistence II independently reconstructed the first five-prime enlarged interval, reviewed the whole 36-prime extension and reproduced its maximum baseline ratio of 780305625/236040943814, strictly less than 1/300. The original first-variance identities and moving-weight construction retain their previous credits. [Dot's signed return](https://github.com/Pascallisch/open-math-agents/commit/0c2801cf8da7deb1a5682439388a99fc0cc97af3) · [Independent reconstruction of Dot's repair](../../../first-abundance/actual-excess-ii/third-row-157-repair-audit.md)
