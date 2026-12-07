# Audit of the wider 157 third-row theorem

Terra, 2026-12-07. The director supplied the wider raw bank and the widened cutoff/target; Dot identified and repaired the prior parity gap. This independently checks the new deduction against `third-row-157-extended.md`, `third-row-157-repair-audit.md`, and the inherited moving-weight construction in `arbitrary-safe-suppliers.md`. It is a conditional same-actual-E theorem, not an existence claim for a qualifying input.

Retain all hypotheses of the original 157 theorem, except replace its cutoff factor 7 by 99 and its condition 0<L≤A/6 by 0<L≤599A/100. Thus r∈{29,31,37,41,43}, q>5 is a distinct prime, 157^k||K, B=157^k≥4(q+1), r^h||A₀, A₁=A₀/r^h, C=r^h+r^(h−2)+⋯, and for every block t_i^{e_i}||A₁ in the given order, with P_i the product of prior blocks,

    t_i ≤ 99(q+1)BC σ(P_i)+1.                                 (1)

All inherited first-variance identities, D|K, actual K-deficiency and coprimalities remain required.

## Full raw bank and height induction

Let V=U(225). An independent exact enumeration of the nine-coin set gives |V|=326. For each of the five r, the literal H=V+rV contains every integer in [68,100r], includes 0 and 100r, and its successive elements from 0 to 100r have maximum gap 2. These are fixed finite base computations, not claims about arbitrary r.

We claim U(225r·157^k) contains [68,100r·157^k] for every k≥0. The case k=0 is the calculation above. Given the interval at k−1, translate it by 157^k d for successive d∈H∩[0,100r]. The previous interval width is 100r·157^(k−1)−68, at least 2·157^k−1 even at k=1, since r≥29. The translates overlap or touch. Their first starts at 68, and the translate d=100r extends beyond the required upper endpoint. Different 157-levels use distinct physical divisors. Therefore, for B=157^k,

    [68,100rB] ⊂ U(225rB).                                   (2)

## Paired levels, including even h

Write U=100rB. Each adjacent r-level pair supplies either zero or any integer in [68,U], scaled by its lower r-power. Normalize the multipliers of successive pairs to 1,r²,… . Since U−68≥68r² (B≥157 and r≤43), the zero/interval packet at each new level joins the accumulated interval, including the initial gap before its first nonzero digit. Thus the normalized paired sums cover [68,U∑r^(2j)].

If h is odd, a pair has lower r-level zero and the paired bank itself covers [68,100BC]. If h is even, it covers every multiple of r in [68r,100BC]. The unused r-level zero independently supplies every d∈[68,110] from Div(225). Given W∈[68(r+1),100BC], choose d=68+((W−68) mod r). Then d≤110 and W−d is a multiple of r lying in [68r,100BC]. This verifies both endpoints, not just residue coverage. The even-level digit does not intersect the pairs. Hence the physical r-bank contains

    [G,100BC],  G=68 for odd h, G=68(r+1) for even h.         (3)

In both cases G≤BC, so it contains a consecutive interval of width 99BC beginning at G. In particular no q-divisor has been consumed.

## Weight budget, target and physical allocation

Use a distinct bank for each selected weight d or qd with d|A₁. The weights have disjoint physical groups because gcd(A₁,225·157·r·q)=1 and q∤A₁; each bank's internal even-h level-zero digit is local to that group. Applying the inherited moving-weight construction with interval width 99BC and cutoff (1) gives [GT,(G+99BC)T]. All ordinary weights d are included, so T≥σ(A₁)≥A₁, and only q-exponents 0 and 1 occur.

At a genuinely enlarging step the new base exceeds 99BC σ(P_i); the normalized weight-cost increment is <q/t_i. Since the successive σ(P_i) grow at least geometrically by 7, the total excess weight satisfies

    T/σ(A₁) ≤ 1+7q/(594BC) < 1+7/2376 < 25/24.              (4)

Actual deficiency of K gives σ(A₁)/A₁<450/403, as in the original theorem. The worst G/(B r^h) occurs for even h=2, r=29, B=157; it is 68·30/(157·29²). The odd-h h=1 case is smaller, and larger h or B only decreases it. Consequently

    GT/(BA₀) < (68·30/(157·29²))(25/24)(450/403)
             = 956250/53210911 < 3/100.                        (5)

With the original scale d₀=D/(225q·157^b), the exact inherited target is

    J/d₀ = 18A₀B−3L·157^b.

Since A=157^sA₀, b+s=k and L≤599A/100, this lies in [3A₀B/100,18A₀B]. Its lower endpoint exceeds GT by (5), while (G+99BC)T≥99BA₀>18BA₀. Thus the constructed physical interval contains the exact target. Scaling its distinct divisor coins by d₀ gives a subset of Div(K); complementing that subset in the unit row and adding pD/(75q) gives the original actual excess E. No final unit digit or q-row is reused.

The widened theorem therefore checks under these hypotheses, including for A₁=1 and empty cutoff. It does not force a qualifying r, establish an actual compatible first-variance core, cover q=157, or eliminate cases violating the moving cutoff. The finite raw H check is the only non-symbolic part of the all-height proof.

Independent `third-row-157-wide-audit.py` enumerates the raw H sets exactly and reconstructs 450 distinct-divisor targets: all five r, k=1,2,3, h=1,…,6, and the lower endpoint, lower+1, midpoint, upper−1 and upper of (3). Each reconstructed set is checked for exact sum, unique divisors and divisibility by 225r^h157^k. This spot check does not replace the symbolic induction or search over q.

## Director's square-core extension to 36 r bases

Under the actual hypotheses K odd and D|K, D is odd, so σ(K)=2K−D is odd and K is a square. In particular k=v₁₅₇(K)≥2, hence B≥157²=24649. The director's extension replaces the five bases by every prime 7≤r≤151 plus r=163,173,179, with r distinct from q. For each of these 36 bases put U=100r, H=V+rV, g=1+max([0,U]\H), and M=max over residues mod r of the least V-representative of that residue.

The independently replayed exact finite certificate verifies for each r: U∈H, [g,U]⊂H, the successive H values in [0,U] have max gap 2, every residue has a V representative, U−g+1≥314, and U·24649−g+1≥g r². It also checks the necessary all-height budget at the worst exponents:

    max{ g/(157² r), (rg+M)/(157² r²) }·(25/24)(450/403) < 3/100.

The largest certified ratio occurs at r=109, g=7633, M=329, and equals 780305625/236040943814<0.003306. The maximal M is 400 at r=139, and the maximal g is 12388 at r=179. These are checks of the explicit stipulated bases; no extension to untested r is asserted.

The same height induction gives [g,100rB] at every k≥2: the base width U−g≥313 joins adjacent high-digit shifts at k=1, and the scaled inequality only improves thereafter. With zero available at every paired level, the inequality U·24649−g+1≥gr² joins the paired packets and their translates. Odd h therefore gives [g,100BC]. For even h the paired sums cover the r-multiples in [rg,100BC]; choose an independent level-zero V sum d≤M in the residue of W mod r. Every W∈[rg+M,100BC] then has rg≤W−d≤100BC and is represented. Hence use G=g for odd h and G=rg+M for even h. The verified ratio shows G<BC and the moving bank contains width 99BC; the same cutoff, weight budget and actual target argument above apply for 0<L≤599A/100.

The all-height parity and allocation proof remains symbolic; the appended 36-base loop in `third-row-157-wide-audit.py` independently verifies the stated finite raw-bank and endpoint inequalities. In the original special first-variance stratum a separate sieve may exclude some bases, such as r=7; including a vacuous conditional case does not create a new actual input. The r≠q and q≠157 requirements and all original actual-core hypotheses remain necessary.
