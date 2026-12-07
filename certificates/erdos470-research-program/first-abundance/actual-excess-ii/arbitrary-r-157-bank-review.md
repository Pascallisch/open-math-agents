# Review: an arbitrary-r 157 bank at large 157-height

Terra, 2026-12-07. The director supplied the quantitative target B≥157r², the reserved-row widening and the two-band even-height correction. The base-157 consecutive-representative and gap-two seed observations below were reconstructed independently. This is a producer-side review of a conditional theorem; Dot's independent final audit is still needed. It assumes the first-variance and actual-core hypotheses of `third-row-157-extended.md`, including r≠q, q≠157, D|K, actual deficiency, the moving cutoff, and proper physical masks. No actual qualifying core is claimed.

First, an unrestricted height-free bank cannot hold. Put B=157^k and S=σ(225B)=403(157B−1)/156. Every subset sum of Div(225rB) is x+r y with 0≤x,y≤S. If r>S+1, no such sum is congruent to S+1 mod r, so there is no interval of r consecutive integers. In particular the earlier width proportional to rB forces r≤S+1: a scale condition on B is necessary, not an artifact of the proof.

The following supplies a sufficient scale for every prime r≥151 with gcd(r,225·157)=1 and B≥157r². Small r≤151 are already covered by the audited finite table; in particular the present proof also covers the previously unlisted r=167. On the actual odd core, D|K implies σ(K)=2K−D odd, hence K is a square and k≥2, but the present argument imposes the additional lower bound B≥157r².

## A non-enumerative gap-two seed

Let V=U(225), and P_j=U(225·157^j), B_j=157^j, S_j=403(157B_j−1)/156. Exact arithmetic on the nine original divisors gives |V|=326; the members of V in [0,178] include both endpoints, have successive gaps at most 2, and the starts of their consecutive pairs begin at 0, end at 177 and have gaps at most 3. Also V has 155 residues mod 157, and 95 residues have representatives a,a+157 both in V.

For all j≥0, P_j has successive gaps at most 2 in [0,178B_j] and its symmetric band [S_j−178B_j,S_j], with all four endpoints attained. Induct from V, using subset-sum complementation for the upper band. Given two consecutive top digits d,d+1∈V, translate the two prior bands by dB_(j+1) and (d+1)B_(j+1). In units B_j their endpoint intervals are translates of [0,178], [157,335], [S_j/B_j−178,S_j/B_j], and [S_j/B_j−21,S_j/B_j+157]. Because 403≤S_j/B_j<406, these four hulls overlap and each carries a gap-two subset. Their union is a gap-two hull of length at least 560B_j. Successive pair starts are at most 3·157B_j apart; these hulls overlap. The first begins at 0 and the last reaches past 178B_(j+1). This proves the low band, and complementation proves the high band.

## An arbitrary-r consecutive physical bank

Set H=V+rV. For each residue mod 157, H contains two representatives differing by exactly 157 and both at most c=403(1+r). Indeed the residue set from the 95 paired V residues plus r times the 155 V residues covers all 157 classes by the pigeonhole principle; r is invertible mod 157. For any integer n in [c+157,178B], choose its H pair d,d+157. Both quotients (n−d)/157 and (n−d−157)/157 lie in [0,178B/157] and are consecutive. The gap-two seed P_(k−1) contains at least one, yielding

    [g,178B] ⊂ U(225rB),    g=c+157=403r+560.               (1)

This use consumes ordinary 157-levels ≥1 and r-level zero only. The r-scaled levels ≥1 are still untouched. They contain r·157 P_(k−1), whose available multipliers up to 178B/157 have gaps at most 2. Under B≥157r², the width 178B−g exceeds 314r−1, so adjoining these shifts joins all translates. Thus the same physical bank supplies

    [g,100rB] ⊂ U(225rB),                                   (2)

since the top translate reaches 178(r+1)B. All shift and seed coins are disjoint.

## Even r-height without a finite residue table

Let m≥0 be minimal with 178·157^m≥r. P_m has no adjacent misses in [0,r−1] and contains 0, so its residues there form a set S of size at least (r+1)/2. The independent high block 157^(m+1)P_m has residue set of the same size, because gcd(r,157)=1. For every residue mod r these two sets meet after translation, so P_m+157^(m+1)P_m supplies a representative at most

    M=(r−1)(1+157^(m+1)).                                    (3)

The two P_m copies occupy levels 0,…,m and m+1,…,2m+1 of the single unused 225·157^k r-level, so are physically disjoint. For m≥1, minimality yields 157^m<157r/178, hence 157^(2m+1)<157³r²/178²<157r²≤B and 2m+1≤k. For m=0 this last inequality is immediate from B≥157r². Thus (3) is a genuine level-zero subset of the bank for every required r, including 151≤r≤178.

The top-down pair construction applied to (2), with zero allowed, has normalized digit width 100rB−g. It is greater than g r² under B≥157r² and r≥151, so the gap between zero and g at each new level is also bridged. For odd h it supplies [g,100BC]. For even h it supplies all multiples of r in [rg,100BC]; choose the unused level-zero representative d≤M in the target residue. Every target in [rg+M,100BC] then has a paired remainder in [rg,100BC]. The pair banks and residue-correction bank use disjoint r-levels.

Put G=g in the odd case and G=rg+M in the even case. Minimality of m gives 157^(m+1)<139r for m≥1, and this weaker estimate is also true for m=0, r≥151. Hence M<139r²+r, and using B≥157r² gives the uniform even-height estimate

    G/(B r^h) ≤ (542+561/r)/(157r²),  h even.                (4)

For odd h the corresponding estimate is smaller. At r=151, multiplying (4) by (25/24)(450/403) is <1/300; it decreases with r. Thus G<BC and the bank contains an interval [G,G+99BC]. The ordinary d/qd moving-weight construction retains T/σ(A₁)≤25/24 under the original B≥4(q+1) and the widened cutoff t_i≤99(q+1)BC σ(P_i)+1. Actual deficiency gives σ(A₁)/A₁<450/403. Hence GT/(BA₀)<1/300.

The scaled true complementary target remains W=18A₀B−3L157^b. Under 0<L≤(6−1/900)A, W≥(1/300)A₀B; its upper bound is 18A₀B, whereas the selected bank reaches at least 99A₀B. The physical divisor groups are disjoint exactly as in `third-row-157-wide-audit.md`, and the inherited unit complement and exterior singleton produce the same actual E. This is a sufficient theorem with a quadratic scale condition on B, not a removal of the scale condition or a proof that its first-variance hypotheses are realizable.

`arbitrary-r-gap2-base-check.py` independently verifies the finite V properties and checks representative arithmetic for six explicit r, including 167. Its samples do not establish the arbitrary-r theorem; the radix induction, disjoint two-band construction and inequalities above are the proof to audit.

## Director's simpler linear-height transfer

The director subsequently supplied a stronger transfer that avoids the paired r-tower and even-height residue correction entirely. It passes this independent check and supersedes the preceding sufficient quadratic condition. Keep the gap-two seed and raw bank proof above. Suppose r≥7, gcd(r,225·157)=1, and

    B=157^k ≥ max(157²,5r,4(q+1)).                             (5)

The square-core hypotheses ensure the first term of the maximum. Let g=403r+560. For r≥7 and B≥5r,

    178B−g ≥ 314r−1.

Thus the disjoint unused high r-level shifts extend the base seed [g,178B] to at least [g,178(r+1)B], and in particular

    [g,150Br] ⊂ U(225rB).                                    (6)

Induct on h. Assume [g,150Br^(h−1)] lies in U(225r^(h−1)B). The new, previously unused top level is r^h·P_k. The gap-two seed provides its digits in [0,178B], including both endpoints, with gaps at most 2. For h≥2, B≥5r and r≥7 ensure

    150Br^(h−1)−g ≥ 2r^h−1.

Hence translating the old interval by these top-level digits joins every translate; the top one reaches beyond 150Br^h. This proves

    [g,150Br^h] ⊂ U(225r^hB)   for every h≥1.               (7)

All levels are physical and disjoint. In contrast to the quadratic proof, this induction works identically at both parities and needs no residue representatives modulo r.

For C=r^h+r^(h−2)+⋯ we have C/r^h<r²/(r²−1)≤49/48. Also g/(Br^h)≤(403+560/7)/B≤483/24649. Thus (7) contains [g,g+99BC]. The inherited moving-weight argument applies under t_i≤99(q+1)BCσ(P_i)+1, with T/σ(A₁)≤25/24 and σ(A₁)/A₁<450/403. Its normalized baseline is bounded by

    gT/(BA₀) < (483/B)(25/24)(450/403).

At B≥157² this is <3/100, giving actual-target coverage for 0<L≤599A/100. At B≥200000 it is <1/300, giving the sharper 0<L≤(6−1/900)A. The upper endpoint is ample because the selected bank has width 99BC and T≥A₁; the inherited exact scaling and physical complement are unchanged. This statement is conditional on all original first-variance identities, true deficiency, coprimalities, r≠q and the moving cutoffs.

The obstruction at the beginning of this note requires B≳r/405.6 for any whole interval of length r; (5) gives a sufficient bound B≥5r. They have the same linear order, but their constants differ and no sharp threshold is asserted. The independent `arbitrary-r-linear-check.py` rechecks the finite gap-two base, inequalities at several r, both target budget constants and several h. The proof above is symbolic for all allowed r,h,k. Dot's independent audit of the strengthened conclusion remains outstanding.
