# Exact E2 first-crossing multipliers without dominant blocks

7 December 2026. Independent Terra lead derivation in the director's E2 program; this reuses the earlier E2 deletion and dominant-block inventory, including `nondominant-even-geometry-terra.md`, `e2-repeated-block-parity-terra.md`, and `literature/published-search-frontiers.md`. No complete-unit-row hypothesis, finite rank sweep, or fresh computational scan is used. The elementary exact identities are closely related to previous block multiplier work; no global priority claim is made. Review pending.

Let N be odd with actual excess 2. Every proper divisor is deficient, so for *any* order of complete prime-power blocks, the first abundant prefix is N itself. For a selected q^a||N write H=N/q^a, F=σ(q^a), D=2H−σ(H)>0 and

    T=qσ(H)−2(q−1)H=2H−qD.

Correction: the original draft wrote 2H−(q−1)D; the identities below and their subsequent uses require the corrected expression above.

Then the same-E equation gives the exact positive integer multiplier

    σ(H)=Tq^a−2(q−1),      2H=TF−2q,
    D=T σ(q^(a−1))−2,      d(N/q)=T q^(a−1)−2,          (1)
    4|TF,                  T≡2H (mod q),   q∤T.           (2)

For (1), use (q−1)F=q^(a+1)−1 and σ(H)F=2Hq^a+2; (q−1)2+σ(H)=Tq^a. Since H and q are odd, 2H=TF−2q forces TF≡0 mod4; its reduction mod q gives the final two statements. They hold for every block simultaneously, regardless of whether H or the chosen block dominates.

* If a is even then F is odd, T is a multiple of 4 and H≥2F−q>2q^a. This recovers the stronger even-block nondominance from exact E2 rather than just H>q^a.
* If a is odd and H is nonsquare, T is even and H≥F−q. For a≥2 this exceeds q^a. At T=2, H=F−q, σ(H)=2(q^a−q+1), and D=2qσ(q^(a−2)); a is odd and at least 3 for a nontrivial H.
* If H=z² is square then T is odd and 4|F. Reducing 2H=TF−2q modulo q gives the restriction (2T/q)=1. Under the all-blocks-small hypothesis H>q^a, T=1 is impossible, so T≥3. For T=3, q≠3, H≡−q mod3 is a nonzero square, and (6/q)=1; hence q≡5 or 23 mod24. In the 5 mod24 lane, 4|F gives a≡3 mod4. This does not exclude T=3 when a≥3.

For a=1 and square H in the all-small branch, T=3 gives H=(q+3)/2≤q, with equality only at the already forbidden q=3; hence T≥5. At the first arithmetically possible value T=5,

    H=z²=(3q+5)/2,  D=3,  σ(H)=2H−3=3q+2,
    q=(2z²−5)/3,    q≡15 mod16,    3∤z.                (3)

The residues follow from odd z and integrality. Since q≠5, reduction mod5 also shows 5∤z and (q/5)=1. The square z=7 gives formal q=31 and H=49, but σ(49)=57 instead of 95; thus it is a control on the congruences and literal square shape, not an actual E2 solution. The deficiency-three square is not assumed impossible. Shnoudi's odd-deficiency output-character result and its exact scope are indexed in `literature/unitary-deficiency-characters.md`. The superficially related exclusion in `literature/two-row-independent-attack.md` concerns a different q²-extension window and does not settle (3).

The all-small branch remains open: in particular the admissible multiplier T can grow, and separate per-block congruences have not been synchronized into a contradiction. Neither the all-blocks-small condition nor (1) supplies complete or partial divisor rows.

The T=3 square layer has a sharper 2-adic constraint. Since z is odd, 2z²≡2 mod16 and so 3F≡2(q+1) mod16. In the q≡5 mod24 lane, q≡5 or 13 mod16 and this yields F≡4 mod16. The length-four geometric sum is 28≡12 mod16, while a length-2 remainder is 1+q≡2 mod4; therefore a+1≡12 mod16, i.e. a≡11 mod16. In the q≡23 mod24 lane, q≡7 or 15 mod16: for q≡7 mod16 the sum consists of pairs of 8, so F≡0 mod16 requires a≡3 mod4; for q≡15 mod16 every even-length geometric sum is already 0 mod16. These are necessary conditions only.

At T=2, σ(H)/2=q^a−q+1 is odd, so H=r^b z² with the unique Euler prime r≡b≡1 mod4. Because H=F−q≡1 mod q² and q∤H, the square factors can be canceled modulo q to give (r/q)=1; reciprocity then gives (q/r)=1. When a=3, H=q³+q²+1≡1 mod4 forces q≡3 mod4. Since odd z²≡1 mod8 and b≡1 mod4, H≡r mod8; also q³≡q mod8, so r≡q+2 mod8. Shared output primes and arbitrary other input primes remain allowed.
