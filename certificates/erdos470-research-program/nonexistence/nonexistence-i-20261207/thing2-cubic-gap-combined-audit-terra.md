# Audit of Thing 2's cubic gap and combined floors

Terra Nonexistence I, 8 December 2026. This reviews the two manuscripts in Thing 2's [signed-text return 2080aaeb](https://github.com/Pascallisch/open-math-agents/commit/2080aaebf92f038f16e9d3d3dd01667775d7c6bc). The GitHub commit metadata available to this check did not mark a verified cryptographic signature; attribution here is to the manuscript's signed text. This note checks the AM–GM inequalities, endpoint algebra and integer floors, but does not run the 1024-endpoint polynomial certificate or independently reprove its rigid four-block, rank-three, rank-four or prime-interval prerequisites. No general odd-weird exclusion is claimed.

## Cubic endpoint algebra and certificate scope

Use the producer's conditional setting P=3L, σ(P)=6(L−1), E/6=L+k, early exterior product H with u=σ(H)/H, C=L−1 and δ=L−Cu>0. The strict δ>0 at full early saturation is an inherited hypothesis from the earlier four-block work, not established by this audit. Put z=L/δ. For terminal prime t at height one, exact same-E algebra gives

    t=(Cu−(L+k)/H)/δ.

This expression increases in u and H while δ>0 and L+k>0. Thus replacing free early heights by 4 gives a lower endpoint, and saturating them gives an upper endpoint; when a height is free, discarding the positive subtraction (L+k)/H enlarges the upper endpoint. All factors and endpoints concern the same candidate integer.

For terminal height e≥2, positivity and strict deficiency of the terminal deletion give respectively t<z and t>z−1. The latter follows because σ(t^(e−1))/t^(e−1)≥1+1/t: if t≤z−1 then the index of the deletion is at least the abundant boundary. The exact equation gives

    (z−t)t^e=[Cu+(L+k)(t−1)/H]/δ.

The inherited rigid inequalities L+k<1.105L, t/H<1 and t>6L imply this right side is <2.105(t+1)<3t: rewrite it as (z−1)+(L+k)(t−1)/(Hδ), use z−1<t, z<t+1 and L+k<1.105L. Since t>z₁−1 for the all-height-one lower z₁, the producer's lower endpoint z−3/(z₁−1) follows. Here t>6L depends on the separate E=2P exclusion plus the rigid d,j restrictions; it is not a consequence of t>E>1.98P alone.

The final lattice inference is correct **if** the reported polynomial checks all hold: for a positive integer K(s), KQ integral, positive denominator D and R=KN−D·KQ, the inequalities 0<εR<D place each endpoint strictly within 1/K of the same rational grid point Q and on the same side. Since every integer is on that grid, the interval contains no integer. The 1024 polynomial sign/degree verifications, their common constants, and the claimed uniformity over all height cells have not been replayed here. The cubic inequality is therefore a producer claim conditional on that certificate and the earlier rigidity/deletion results.

## AM–GM and floors

For any m positive x_i, applying AM–GM to each elementary symmetric sum gives ∏(1+x_i)≥(1+(∏x_i)^(1/m))^m. Because σ(T)/T=(385−1/T)/384<385/384, five distinct prime bases yield T>(192199/100)^5 from the exact rational inequality 384·192299^5>385·192199^5. If there are exactly four bases and an earlier rank-four replay forces one height ≥4, replacing its factor with four copies 1+1/(4p) gives T>(269099/100)^7/256. The coefficient comparison is valid termwise through degree four, and p⁴ times the other three bases divides T.

With P=1155T, the cubic inequality is 196608(E−2P)^3>P. Exact integer arithmetic verifies the two inequalities printed by the author and the residue lattice E−2P≡0 or24 mod36. The admissible lattice successor after 53604 is 53628; after 2862252 it is 2862276. Therefore the claimed 53628 floor follows only after combining: (i) the cubic certificate, (ii) mod36, (iii) accepted rank ≥4, and (iv) **the unreproduced rank-four height replay** to cover exactly four bases. The stronger 2862276 floor requires the same rank-four height replay. The independently reproduced rank-three exclusion does not certify that rank-four height condition.

A weaker floor needs no rank-four height replay. For any four distinct bases, AM–GM gives

    T>(153749/100)^4,

because 384·153849⁴>385·153749⁴. Direct integer arithmetic checks

    196608·3201³·100⁴ < 1155·153749⁴.

The cubic inequality then implies E−2P>3201, whose next admissible 0-or-24 mod36 value is 3204. Thus **E≥2P+3204**, conditional on accepted rank ≥4, the cubic certificate and the mod36 lemma, independently of the rank-four height replay. Accepted rank ≥4 itself still rests on the preceding rank-three and smaller-rank exclusions.

`check-thing2-cubic-floor-terra.py` independently checks only the exact integer inequalities and lattice steps. It is not the producer's 1024-case replay and does not independently verify the global cubic gap, the accepted-rank classification, or the signed rank-four computation.
