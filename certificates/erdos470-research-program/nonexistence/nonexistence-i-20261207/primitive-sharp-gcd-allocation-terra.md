# Sharp gcd allocation at a true primitive excess

Nonexistence I, 7 December 2026. This extends the director's common-gcd deletion lemma, independently audited in `common-gcd-multiple-deletion-audit-terra.md`. All arithmetic below concerns one actual odd strictly primitive abundant integer and its true excess; it is not claimed weird.

Take

    N=68479515=3²·5·13·19·61·101,
    σ(N)=138116160, E=σ(N)−2N=1157130,
    H=gcd(N,E)=gcd(N,σN)=585=3²·5·13.

For p=3,5,13,19,61,101 respectively, the maximal deletion N/p has deficiency

    3155730, 4372446, 669870, 302562, 17550, 1950.

Thus every proper divisor is deficient. For the three disjoint pairs (3,61),(5,13),(19,101), the full-block deleted products T, their cofactors M and h=gcd(M,σM) are

    T=549,  M=124735,  h=5;
    T=65,   M=1053531, h=3;
    T=1919, M=35685,   h=39.

The product of h is exactly 585=H. The reduced abundancy denominators M/h are 24947, 351177, 915, so the common-denominator product bound ∏(M/h)≤N³/(H∏T) is an equality. All three retained cofactors are nonsquares, so the B denominators in the physical two-block crossing theorem are the same. This proves that strict primitivity and a substantial common H do not alone improve that allocation inequality, even at true E.

## A support-sensitive improvement

For arbitrary odd N and three pairwise disjoint full-block deletion sets S_1,S_2,S_3 (not necessarily pairs or exhaustive), let r^e||N and define w_r as the sum of v_r(σ(s^{a_s})) over donor blocks s≠r whose deletion class equals the deletion class of r, together with donor blocks outside the union of the three deleted sets. If r itself is outside the union, interpret the first class as the outside class; the argument below still works because every allocated token survives at least twice (indeed three times for outside donors).

Then

    H · ∏_{r|N} r^min(e,w_r) | ∏_{i=1}^3 gcd(M_i,σ(M_i)).         (1)

To prove (1), allocate h_r=min(e,v_rσN) r-adic donor units, using up to min(h_r,w_r)=min(e,w_r) of the specified donors first. Every token survives in at least one retained cofactor; each selected preferred token survives in at least two. In each cofactor, selected tokens total at most h_r≤e, so they fit the recipient's actual exponent in the gcd. This yields the displayed extra exponent simultaneously for each input r. If r is outside the deletion sets, all donors survive with it at least twice, so the same lower bound is valid, though often not optimal.

Writing P=∏T_i|N and H'=H∏r r^min(e,w_r), the stronger exact integer budget is

    ∏_i [M_i/gcd(M_i,σM_i)] | N³/(P H').                        (2)

If each M_i is nonsquare, these are also the actual B_i denominators 2M_i/gcd(2M_i,σM_i). This is a stronger denominator budget from a physical support condition, not a claim that the individual denominators grow.

For the same N and E, choose instead the three deleted pairs (3,5),(13,19),(61,101). Their retained cofactor gcds are 1,9,195, product 1755=3H. The donor σ(5)=6 lies in the same deleted pair as recipient 3, so w_3=1. The other input-output edges have their ends in different pairs; hence the extra factor prescribed by (1) is exactly 3. This second choice attains the sharpened bound as well. The two choices distinguish the genuine same-E support effect from an artefact of changing the integer.
