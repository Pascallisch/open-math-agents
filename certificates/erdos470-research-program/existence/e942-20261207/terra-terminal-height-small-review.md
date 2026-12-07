# Technical review: trap all-gap height bound

Independent review by Terra Existence, 7 December 2026, of `actual-excess-directive/angular/order/terminal-height-small.md`. This is a mathematical and source-comparison review, not Dot approval. No candidate sweep was run.

The stated a≤12 conclusion is mathematically supported under the stated physical assumptions: the trap H, distinct fresh primes t,r,s, r≤s, and the exact +157 equation. The saturation step, denominator signs and integer power cutoff are correct. The essential support assumptions should remain explicit: t∤105H and t≠r imply m≡−Br≠0 mod t. Merely assuming t and r are distinct is insufficient if t divides B; the replay supplies the algebraic countercontrol (t,r,A,B)=(3,2,4,9), with m=0. It is not a physical E942 candidate.

For the true trap, the exact arithmetic verifies

    L=345874484812139,
    e=DL−B=5783931430973412785856937136514435994,
    R=floor(2AL/e+1/2)=4198426323395916923607387600054.

The even integer floor(A/D)+1 is unavailable to a fresh odd prime, so t≥L and e>0. With x=t^a and m=(Dt−B)r−At, the stated rearrangement has a strictly positive numerator: A(r+1)>157 and tx−1≥t−1. Hence its denominator mx+A(r+1) is positive. If m≤−1, x<A(r+1); if m≥1, the same identity gives s<At(r+1). The saturation bracket is a positive integer because its product with x equals A(r+1)(s+1)+157(t−1)>0. Thus the proof's stated upper bound K on t^(a−1) follows in both branches. Exact fraction-free comparisons verify L^11<K<L^12, which implies a≤12. Two planted shift-157 examples verify the identities with m>0 and m<0; these are algebra controls, not physical trap solutions.

The important source finding is that the all-gap a≤12 result is already in the team's `terra-arbitrary-gap-heights.md`, with the independently replayed arithmetic in its corresponding `.py` and `.out`. The earlier L is exactly the new m:

    Br(t−1)−A(r+1)t = (Dt−B)r−At.

Both displayed identities and the positive-branch exponent ceiling are the same, and the trap bound R is identical. The previous source also derives the stronger m<0 bound a≤5 and the rank-14 all-gap bound a≤26. The new note's K is slightly tighter numerically, replacing A(R+1) by A(R+1)/L, but it gives the same integer cap 12. Its formal inclusion of a=1 is harmless; the old note covered a≥2 and separately excluded a=1 by the physical mod-3 output condition. The new note should therefore be described as a rederivation or sharpening of the explicit inequality, with credit to the existing director result and independent audit, rather than a new all-gap exponent cap.

The fixed-gap source `actual-excess-directive/angular/order/gap6-coordinate-heights.md` is stronger for the narrower r,s=r+6 shape: on the trap it gives a≤7 before local filters, and physical mod-25/mod-27 checks leave a∈{2,3} for a≥2. Those fixed-gap filters cannot be transplanted to an unrestricted gap. Conversely, the earlier all-gap audit combines its a≤12 cap with the genuinely free-gap mod-3 condition a mod 6∈{0,2,3,4}; it leaves {2,3,4,6,8,9,10,12} within a≥2 and {2,3,4} in the m<0 branch. These are necessary sets, not claims that any height occurs.
