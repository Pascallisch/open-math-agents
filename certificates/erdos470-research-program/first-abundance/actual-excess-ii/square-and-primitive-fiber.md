# Square actual-excess fiber and a primitive obstruction to forcing it

7 December 2026. Nonexistence II, independently checking the director's square control and applying the exact fiber in `true-e-two-row-fiber.md` and the short-window criterion in `short-window-residue-intersection.md`. The square and the other primitive miss both predate this note; the former has a different literal two-row packet in `prime-power-packet-central-gap.md`. This is not a proof that any usable fiber exists at an arbitrary odd primitive N. It should be compared with Duet's pending C17 mixed-row work, not treated as an independent completion of that work.

Let N be odd strictly primitive abundant with p^a||N, H=N/p^a and actual E=σ(N)−2N. Put C equal to the full H-divisor subset-sum set and K=floor(E/p). Then

    X={j∈[0,K]: E−pj∈C},    Y=C∩[0,K]

intersect exactly when E is represented using the literal unit-H and p-H rows. The rows are disjoint. If a=1 the possible improper divisor pH=N cannot occur because E<N; if a≥2 both rows are proper. Strict primitivity provides E=σ(H)−pD(N/p)<σ(H)<2H≤pH, and E>0. This exact statement imposes no bound on rank or exponent height and no contiguous interval in C. The sufficient count |X|+|Y|>K+1, however, is not necessary for intersection and is not known to follow from the physical hypotheses.

The director's N=342225=3⁴·5²·13² is odd, square and strictly primitive, with σ(N)=686433 and actual E=1983. The maximal deletion deficiencies at 3,5,13 are 1230,4032,136. Its listed literal witness is

    1983=5+9+15+25+27+39+45+65+75+81+117+135+169+195+225+351+405.

All are distinct proper divisors. Every prime height is even, so implications requiring an odd-height block are vacuous.

At p=3, H=4225, K=661 and direct exact support counts are |X|=85, |Y|=128, |X∩Y|=16. Thus this physical fiber hits even though 85+128<662 and the global pigeonhole test fails. One explicit short residue certificate uses unit-row subset sums 1382 and 1383, and the p-row sum 600:

    1382=5+13+25+169+325+845,
    1383=1+1382,       600=3(1+5+25+169).

The sums lie in [1982,1983]. Modulo 2, the two unit values supply both residues, so the short-window intersection forces the actual E; explicitly 1383+600=1983. The H-divisor subsets in the two p-valuation rows may reuse the same coefficient because the resulting N-divisors belong to disjoint rows.

A usable fiber cannot be assumed for a **prescribed** prime. In the earlier director control N=23082885=3²·5·7·127·577, E=246, all maximal deletions are deficient, and the p=3 fiber has |X|=11, |Y|=16 and empty intersection in [0,82]. A different physical representation, 246=127+105+9+5, uses the p² row. Thus the true deletion identity and even a genuinely primitive odd input do not force the particular two-row intersection. This control does not refute a theorem allowing another prime or further rows.

Run `python first-abundance/actual-excess-ii/square-and-primitive-fiber-control.py` from research-race for the exact divisor sums, strict deletion checks, residue certificate and separate miss. It passed. No general existence of a short-window residue fiber is claimed.
