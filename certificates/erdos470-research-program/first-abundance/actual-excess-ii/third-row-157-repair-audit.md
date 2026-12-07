# Correction to the 157 third-row bank: both parities

Terra, 2026-12-07. Original result: `third-row-157-extended.md`, left untouched. Dot identified the first false inference and supplied the strengthened-bank / free-level repair in signed AE-R8, `actual-excess-directive/evidence/dot-0c2801cf8da7-20261207T121512Z-dot-ae-r8-result.md`. This note independently reconstructs that repair and the final physical allocation. The stated theorem is supported under all of its original inherited first-variance, actual-deficiency and moving-cutoff hypotheses; it is not an unconditional result or an odd weird candidate.

## The fault and repaired raw bank

The original pairwise bank is not a full integer interval when h is even: every used r-level is positive, hence every available sum is divisible by r. For r=29, h=2, B=157, the purported interval contains 15·157·29²+1=1980556, which those paired levels cannot represent. This is a counterexample to the written bank inference, not to the theorem.

Let V be the actual subset sums of Div(225); independently, |V|=326, [12,21]⊂V and [68,110]⊂V. For r∈{29,31,37,41,43}, write H=V+rV, L₀=68+12r, U₀=110+21r, c=L₀+156. The translated V intervals show [L₀,U₀]⊂H, with width 42+9r≥156. Thus H supplies every residue mod 157 with a representative ≤c. The two physical 157-levels give [158L₀,158U₀]⊂U(225r·157).

The exact endpoint inequalities, valid on 29≤r≤43, are

    (158L₀+c/156)/157 < 15r−1,     158U₀/157 > 22r.

The first has smallest slack >15 at r=29; the second has smallest slack >73 at r=43. The recurrence taking a low H-digit of the required residue carries [a,b] at 157-height i to [157a+c,157b] at height i+1, using disjoint 157-levels. Starting with the two-level interval and summing its geometric lower correction proves, for every k≥1 and B=157^k,

    [(15r−1)B, 22rB] ⊂ U(225rB).                             (1)

This is the strengthened literal bank. It uses neither q-scaled divisors nor the r-levels above the two of its own pair.

## Pair allocation and the two parity cases

Let r^h||A₀ and C=r^h+r^(h−2)+⋯, stopping at exponent 1 or 2. Put w=(7r+1)B, the integer width of (1). Its value is at least r²−1 for all stated r, B≥157. On each disjoint pair of adjacent r-levels, use a copy of (1); ordered from the bottom, their multipliers are powers of r² for odd h and r times powers of r² for even h. Since w≥r²−1, the bounded base-r² digits join successively without gaps at their common lattice spacing. Their sums therefore cover

    [(15−1/r)BC, 22BC]

with lattice spacing 1 when h is odd and spacing r when h is even. For odd h the integer interval [15BC,22BC] is directly covered.

For even h, level zero was not used by the pairs. For each target W∈[15BC,22BC], take the unique d∈[68,68+r−1] with d≡W mod r. This is a physical subset sum of Div(225) at r-level 0 since r≤43 and [68,110]⊂V. The paired target W−d is a multiple of r. It lies below 22BC and above (15−1/r)BC, because BC/r≥Br≥157·29>110≥d. The paired representation and level-zero subset are literally disjoint. Hence for *both* parities

    [15BC,22BC] ⊂ U(225r^h B),                               (2)

as needed. The extra level zero is local to one bank and does not draw on q or any other bank.

## Moving weights and final physical unit row

Write A₀=r^h A₁ and B*=BC. For each selected weight d or qd, d|A₁, use an independent copy of (2). Distinct d have distinct prime-exponent vectors outside {3,5,157,r,q}; q∤A₁, and the bank itself has no q factors. Thus copies are pairwise disjoint, including their added level-zero digits. The inherited moving-weight argument applies unchanged with bank width 7B* and cutoff t_i≤7(q+1)B*σ(P_i)+1. It constructs a contiguous actual interval [15B*T,22B*T], includes every ordinary d|A₁, uses q-height at most one, and has

    T/σ(A₁)≤1+q/(6B*)≤25/24.

The bound uses the geometric sum of reciprocal σ(P_i) over successive enlargements, not a complete unit row. Actual deficiency of K and 225A₁|K give σ(A₁)/A₁<450/403. Also C/r^h<841/840. Consequently

    (C/r^h)(T/A₁) < (841/840)(25/24)(450/403)
                    = 105125/90272 < 7/6.

Let b=v_157(D), s=v_157(A), and d₀=D/(225q·157^b). The inherited target is J=D(6A−L)/(75q), and its exact integer scaling is

    J/d₀=18A₀B−3L·157^b ∈ [(35/2)A₀B,18A₀B],

using 0<L≤A/6 and A=157^s A₀. The ratio bound puts the translated interval's left endpoint below the target interval, and T≥σ(A₁)≥A₁, C≥r^h put its right endpoint above. The selected bank coefficients are all distinct divisors of 225qBA₀=K/d₀; scaling by d₀ yields distinct actual divisors of K summing to J. The final physical E representation uses the complement of these divisors in the full unit row of K and the proper exterior singleton pD/(75q), exactly as in `arbitrary-safe-suppliers.md`. These two masks are disjoint. This is the same actual E, not an independently chosen residue target.

This checks the written theorem conditional on its inherited first-variance identities, D|K, actual deficiency, prime and coprimality assumptions, B≥4(q+1), and every moving cutoff. It does not force a qualifying r, cover q=157, or prove a compatible actual input exists. The underlying moving-weight interval is inherited and independently rechecked algebraically here; it is not replaced by a finite check.

Independent spot-check `third-row-157-repair-check.py` reconstructs the two seed intervals and 300 literal edge/middle targets across all five r, k=1,2,3 and h=1,2,3,4. Every output is verified as a set of distinct divisors of 225r^h157^k with the exact sum. This is a reproducibility check of bank and allocation, not a census over q or a substitute for the all-height proof. Dot's signed result separately reports broader k,h controls.
