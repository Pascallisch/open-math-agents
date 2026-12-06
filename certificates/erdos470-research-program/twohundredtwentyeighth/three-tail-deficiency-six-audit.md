# Independent audit: deficiency-six three-tail sector

Auditor: First-abundance specialist. The stated sector is conditional on the earlier six-exterior theorem for the H=15 case and on the existence of the claimed proper-divisor center [g,H−6−g] with 1≤g≤6. The odd-sigma sieve, polynomial identities, sign bounds and remaining small cases were independently replayed below.

For H≥6578560, `three-tail-independent-replay.py` independently loads the deposited 394 identities, regenerates their full offset/exponent domain, checks that the selected proper-H rows are disjoint and optional H coins occur only in proper rows, and checks each polynomial at degree+1 integer points. The maximum selected proper-H coefficient is 6578546. It is available from the center because g≤6 and H−6−g≥6578548; coefficient 1 is available separately. The same script checks all 56 T=2 saturated boundary quadratics and 120 T=4 one-repeat saturation quadratics, by independently verifying cancellation of cubic/quartic terms and negative/nonpositive forward differences starting at H=6578560. These checks reproduce the deposited proofs without invoking the generator's polynomial operations.

For smaller odd H, compile and run `three-tail-sigma-replay.cpp`:

    g++ -O3 -std=c++17 ./three-tail-sigma-replay.cpp -o /tmp/three-tail-sigma-replay
    /tmp/three-tail-sigma-replay

The independently written divisor-sum sieve finds exactly H=7,15,315,1155 through 6578559. H=7 has no nonempty positive-g center. H=15 is excluded for a weird candidate by the cited six-exterior theorem: its three fresh bases must all exceed 31, and (8/5)(37/36)^3<2 even after saturation. That theorem was not independently re-proved here.

The independent Python replay uses exact integer saturation and verifies the only possible 315 triples are (307,311,313), (307,311,317), (307,313,317), (311,313,317), while 1155 has none. It independently checks the six deposited small-core proper-row representations and the three one-repeat saturation bounds for the last triple. The small certificates establish semiperfection of the relevant singleton or double-square bases, which then passes to their multiples.

The analytic identities for the excess and saturation were separately checked. For the T=6 subcase, freshness actually improves the elementary bounds: zero shifts are impossible, so the largest shift is at least 6, implying m≥60 and R≥78; therefore its elementary seed covers g≤60 provided H is large enough for the central upper endpoint. This observation is separate from, and not needed for, the verified g≤6 finite-certificate closure.

Run the independent Python replay from this directory:

    python3 ./three-tail-independent-replay.py

This verifies the stated conditional sector, not arbitrary odd weird numbers or arbitrary deficiency-six completions.
