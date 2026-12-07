# Two new square bases after the norm prefix

Internal existence-lead calculation, 7 December 2026; independent review and Dot approval outstanding. This does not eliminate the two-square family. Let G be the frozen norm prefix in `HANDOFF-MAX-TO-TERRA-HIGH.md`, B=104 sigma(G), and A=105G-B>0. Let p<q be distinct primes greater than 942 and coprime to G. If Q=G p² q² satisfies the exact equation, then

    130111113650 <= p <= 260222227303.

For the proof put H=B(p²+p+1), K=A p²-B(p+1). Exact equality gives

    K q² - H q - (H-157) = 0.

Because H>157, K>0; in particular p>B/A. Since (1+1/x+1/x²) decreases for x>0, equality and q>=p yield

    A p⁴ < B(2p³+3p²+2p+1).

For p>=943, 3+2/p+1/p²<4. Divide by A p³ and use p>B/A to conclude p<2B/A+4. The standalone replay `terra-square-obstruction.py` reconstructs A and B; direct integer division gives floor(B/A)=130111113649 and floor(2B/A+4)=260222227303. For each admissible p, K>0 and q is determined by this quadratic; the discriminant H²+4K(H-157) must be a square and the resulting root must be an integer prime exceeding p. Forced divisor-sum and actual-excess checks still apply to any purported solution.

The bound concerns only two new square bases added to this particular prefix. It does not cover fourth powers, other prefixes, or extensions with additional bases, and it is not a search receipt.
