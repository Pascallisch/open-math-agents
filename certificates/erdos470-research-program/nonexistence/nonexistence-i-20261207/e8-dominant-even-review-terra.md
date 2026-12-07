# Excess eight: dominant even block, Pell audit, and supplier constraints

7 December 2026. The director supplied the one-variable reduction and the two mod-5 exclusions; this is an independent reconstruction, with a small correction in the stated reason for one residue and further necessary supplier conditions. The output-neighbor identity is prior project work; Ljunggren's square-repunit theorem and its primary source are recorded in `literature/hyperperfect-excess-two.md`. No global E=8 exclusion or actual odd weird number is claimed. External review remains outstanding.

## Reduction and converse

Let odd N=p^aH have σ(N)=2N+8, a≥2 even, gcd(p,H)=1 and H≤p^a. Put F=σ(p^a), which is odd. The exact output-neighbor congruence gives F|H+4p. This quotient is a positive odd integer, and

    H+4p≤p^a+4p<3F.

Thus it equals one. For a≥4 the relation H=F−4p gives H>p^a; hence a=2 and

    H=p²−3p+1,       σ(H)=2(p−2)².                            (1)

The formal p=3,5,7 fail the exact σ equation, so p>7. Conversely, any odd prime p>7 satisfying (1) gives odd abundant N=p²H at actual E=8. Here 3∤N because H≡2 mod 3, and 7∤N because the discriminant 5 of H is a nonsquare mod 7. The only distinct positive odd partitions of 8 are 1+7 and 3+5; neither is available, so such N would be weird. No solution of (1) is asserted.

Because v₂σ(H)=1, H has Euler form q^b z² with q≡b≡1 mod 4. Hence H≡1 mod 4 and p≡3 mod 4. Also gcd(H,σ(H))=1, since H−(p−2)(p−1)=−1, and any odd prime r|H other than 5 satisfies (5/r)=1 by (2p−3)²≡5 mod r.

## Reconstructing the director's mod-5/Pell exclusions

If p≡1 mod 5, then 5∤H and every H-prime is ±1 mod 5 by quadratic reciprocity. This last fact matters: the product z is then ±1 mod 5, so z²≡1. As H≡−1 mod 5, the odd Euler exponent gives q≡−1 mod 5. Thus 5|σ(q^b)|σ(H), but 5∤2(p−2)², contradiction. Merely knowing H≡−1 mod 5 without the ±1 restriction would not suffice.

If p≡4 mod 5, (2p−3)²−5=4H gives 5||H. The Euler prime is 5, so H=5s², and v=(2p−3)/5 is a positive odd integer with

    5v²−4s²=1.                                                  (2)

For any odd solution v≥5, put (s',v')=(9s−10v,9v−8s). The equation implies s'>0, v'>0 and v'<v: respectively 5v²>81, 81v²>80v²−16, and s>v. The transform preserves (2), oddness and v mod 4. The case v=3 gives 4s²=44, impossible; v=1 gives s=1. Descent therefore yields v≡1 mod 4. Then p=(5v+3)/2 is even, contradicting the odd prime p. This verifies the director's exclusion.

With p>7 and p≡3 mod4, the two remaining mod-20 lanes are p≡3 or 7 mod20.

## Further exact 3- and 5-supplier synchronization

Since H≡2 mod3, q^b z²≡2 and b is odd, so q≡2 mod3. Hence 3|σ(q^b)|σ(H), forcing p≡2 mod3. Consequently

    p≡23 or 47 mod60;  q≡41 mod60 if p≡23,
    q≡29 mod60 if p≡47.                                        (3)

For both remaining lanes 5∤H, so every H-prime is ±1 mod5 and z≡±1 mod5. At p≡23 mod60, H≡1 mod5 and q≡1 mod5; 5∤σ(H), so every H-base r≡1 mod5 has 5∤(v_r(H)+1).

At p≡47 mod60, H≡−1 mod5 and q≡−1 mod5. Exact 5-adic valuations give

    2v₅(p−2)=v₅(q+1)+v₅(b+1)
                  + Σ_{r≠q, r≡1 mod5}v₅(v_r(H)+1).           (4)

Every r≡−1 mod5 other than q has even exponent and contributes no factor 5. In particular, if q≢−1 mod25 and 5∤b+1, some DIFFERENT even-height H-block r≡1 mod5 must have 5|v_r(H)+1; its exponent is 4 mod10. This is a conditional supplier, not a claim that all 5-valuations come from distinct blocks.

On either lane, q≡2 mod3 and all other bases 2 mod3 occur to even height, so

    2v₃(p−2)=v₃(q+1)+v₃(b+1)
                  + Σ_{r≠q, r≡1 mod3}v₃(v_r(H)+1).           (5)

Both formulas follow from LTE and retain arbitrary rank and multiplicity. They do not rule out either lane.

## Square-output overlap; first remaining branch

The odd output product is a perfect square:

    σ(q^b)/2 · ∏_{r≠q}σ(r^{v_r(H)}) = (p−2)².                 (6)

No even H-block output can itself be square. Indeed Ljunggren's theorem on square repunits gives the only odd-base, even-height exception σ(3⁴)=11², while 3∤H. Thus every even block has some odd-valuation output prime, which must occur to odd valuation in a different block because the product (6) is square. A single output prime can be shared by several blocks; no matching or rank bound follows.

If b>1 the Euler odd part is nonsquare too. Put m=(b+1)/2, an odd integer at least 3. The coprime odd factors

    σ(q^b)/2 = [(q^m+1)/2] · σ(q^{m−1})

include the nonsquare repunit σ(q^{m−1}), again because q≠3. Consequently it also has an odd-valuation output supplied by another block. If b=1, (q+1)/2 can be square and this particular Euler conclusion is unavailable.

In fact H cannot consist of the Euler block alone. For b>1 this follows immediately from the nonsquare Euler odd part. For b=1, H=q and σ(H)=H+1; comparing with (1) gives (p−2)(p−3)=0, contrary to p>7. Therefore H has at least two bases. This conclusion does not use a complete normalized core and remains far weaker than an exclusion of the two lanes.

## Honest arithmetic controls

The actual prime p=23 in the first lane gives H=461 prime and σ(H)=462, rather than the required 882; N=p²H is deficient with signed excess −232252. In the second lane p=47 gives H=2069 prime and σ(H)=2070 instead of 4050; the signed excess is −4468852. Both 461 and 2069 are prime. These are genuine p,H arithmetic controls of the residue lanes, not E=8 examples or proof of weirdness.

## Two prime-block controls for the surviving lanes

The valuation budgets alone cannot remove either lane. These are actual prime-input/block controls with infinite surrounding prime progressions, but neither imposes the full σ(H) equation or guarantees the complementary H is square.

* In the p≡47 mod60 lane, q=449 is prime and σ(q)/2=225=3²5². Choose prime p≡107 mod900 and p congruent to a simple root 167 or 285 of p²−3p+1 modulo 449, perturbed modulo 449² to ensure 449||H. CRT and Dirichlet provide infinitely many such p. Then v₃(p−2)=v₅(p−2)=1, so the q¹ block supplies the entire 3²5² valuation of the required (p−2)². This illustrates the square-Euler-output b=1 boundary in (6).
* In the p≡23 mod60 lane, q=881 is prime and σ(q)/2=441=3²7². Choose prime p≡23 mod8820 and p congruent to a simple root 328 or 556 of p²−3p+1 modulo 881, perturbed modulo 881² to ensure 881||H. Again CRT and Dirichlet apply. Here v₃(p−2)=v₇(p−2)=1 and 5∤p−2, so q¹ supplies the entire 3²7² target valuation while introducing no 5.

The root progressions are coprime to their moduli; the exact H factor, not an auxiliary independent integer, is being constrained. Nevertheless all other blocks of H and the exact product equality remain open, so neither control is an actual E=8 input.
