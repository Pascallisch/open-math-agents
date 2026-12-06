# Actual-excess fringe and terminal circular exceptions

The R321 small-excess result makes strict primitivity a valid hypothesis for a hypothetical odd weird input with E≤2·10^14. It does not make a selected circular seed necessary, nor does it eliminate a low target fringe. The following are positive semiperfect controls and a precise remaining obstruction, not weird candidates.

## A target-specific low-fringe barrier

For p|N let m=N/p and h=N/p^v_p(N), with d=2m−σ(m)>0. First abundance gives

    E=σ(h)−pd>0.

If E<pg, every t∈A_p lies below g; therefore a chosen certificate using only the interior [g,⋯] of S*(m) cannot reach the actual target, even if its circular residue set is perfect. When E<p this sharpens to A_p={0}; overlap is exactly E∈S(h), and the terminal equation says d=floor(σ(h)/p), E=σ(h) mod p. These are exact local conditions, not a proof that first abundance forces the needed p-free subset sum.

Example: N=8925=75·7·17 is strictly primitive abundant, E=6=1+5. The proper sums of H=75 contain [23,26], so g=23,B=3. For anchor p=7 and secondary multiplier 17, the k=1 cyclic residues {0,3} modulo 7 have maximum gap 4=B+1, and the first normalized circular window [17,24] is valid. Nonetheless every chosen term in all three centered rows totals at least (1+7+17)·23=575>E. The actual overlap is t=0, supplied by the low divisors 1 and 5. Thus good circular coverage does not itself place E in the seed; the omitted fringe can be decisive.

## Small terminal deficiency does not force a good chosen anchor

N=15015=15·7·11·13 is strictly primitive abundant and semiperfect, with E=2226. Take H=15 and its proper-sum center [3,6], B=3. For p=13 the predecessor h=1155 has terminal deficiency d=6:

    E=σ(1155)−13·6=2304−78=2226.

Every secondary exterior divisor w|1001, w≠1,13, has residue 0,7,11 or 12 modulo 13. For every budget 0≤k≤B, the cyclic gap of {0,w,…,kw} exceeds B+1=4. In particular w=7,k=3 has residues {0,1,7,8}, maximum gap 6, even though its normalized common window [21,42] is nonempty.

The **actual target** is nevertheless represented using that same w=7 row and a disjoint auxiliary sum:

    F=33+55+91+143+455+1365=2142,
    E=F+3+13·3+7·6,
    E−F−3(1+13+7)=21.

The normalized target 21 is the window endpoint. The circular criterion fails only because it would cover every residue in that window; the particular endpoint is attained. Splitting by p=13 gives the explicit overlap t=161, E−13t=133. Thus even terminal deficiency six and an actual E inside the candidate window do not force the chosen anchor outside the circular exceptions. Another anchor or a different seed might work; this does not refute the existential choice of p.

## Rank-unrestricted chosen-anchor obstruction

Let H=15 and fix anchor p=11, so Hp=165 is deficient. Start the primes q≡1 (mod 11) far enough out that one tail prime does not cross abundance and 1+1/q is smaller than every old-prime index ratio I(165)/I(165/r), r|165. The divergent reciprocal sum in this fixed progression gives a first abundant product

    N=165 ∏q.

The first crossing is strictly primitive: fresh-prime deletion is bounded by deletion of the largest q, while the strict overshoot bound handles old-prime deletion. Equality at 2 is impossible by 2-adic valuation. Delaying the start makes the tail rank arbitrarily large.

For the H=15 center [3,6], every exterior divisor multiplier w is 0 or 1 modulo 11. With one secondary row and any k≤3, its cyclic residue gap is at least 8>4. With two secondary rows, the total budget is at most 6 and the residue gap is at least 5>4. The actual terminal deficiency at p=11 is positive, yet it cannot force this anchor outside the selected one- or two-row circular exceptions. This infinite-family statement does not assert that the constructed crossings are weird, nor that no other p, auxiliary sum, or seed works.

The tiny independent control replay is `python3 first-abundance/circular-terminal-obstruction.py`. Both numbered examples have excess far below the R321 threshold, but they are semiperfect; R321 supplies no contradiction. The unbounded-rank family carries no claimed excess bound.
