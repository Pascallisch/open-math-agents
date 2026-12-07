# Deficiency 18, square–singleton: a double-row lift

Terra Nonexistence I, 7 December 2026. This conditionally excludes heights (a,b)=(2,1) with d=18 and E≥954 in the fixed-H physical setting, independently reviewed by the director, with external referee review outstanding. It adapts Nonexistence II's `first-abundance/actual-excess-ii/square-singleton-d30-wide-row.md` using the complementary-row idea in `singleton-d18-wide-row-terra.md`. The director's near-pair theorem covers the complementary close branch. No physical prefix is asserted to exist.

Assume H|P, P odd, S=σ(P)=2P−18, g=954, M=P−18−g, and the proper divisors of P represent [g,M]. Let fresh primes q<r make N=Pq²r abundant, N/q and N/r deficient, with true excess E≥g. The wide-branch saturation calculation in the companion singleton proof gives

    q<P/7,    r<Pq/18<q²/2,    r>P/2.

The last comparison follows from q>P/9. The singleton d=18 argument covers [g,qS] by physical unit, q and r rows. This representation applies here because all its divisors remain proper in Pq²r; its derivation uses only these wide arithmetic bounds, not the singleton excess.

## The lift and the 951q² step

Write W₀=M−g+1. Two physical bands, using only unit and q rows, are

    A=[qg+g, qM+M],    B=[q(P+g)+g, q(S−g)+M].

In each, combine an arbitrary unit-row proper-center subset with an independent q-row subset from [g,M] or [P+g,S−g] respectively. The latter is supplied by complementing a proper-center subset in all P-divisors; even qP is proper in N. Since W₀>q, each band is continuous and has W=(q+1)(M−g)+1 integer points. Their separation is at most Cq with C=2g+18=1926.

Let c₁,…,c₁₃ be 1,3,5,7,9,15,21,35,45,63,105,315,317, in that order. Their sum is 941 and each is at most 6 plus the previous sum. W>6q² because M−g>P·6/7 and q<P/7. Adding these q²cᵢ coins separately to A and to B thus creates the connected intervals

    A'=[A_left,A_right+941q²],
    B'=[B_left,B_right+941q²].

They overlap since 941q²>Cq; their union starts at A_left and ends at B_right+941q². All q²cᵢ have exterior valuations (2,0), so neither A nor B originally used them. The further coin 951q² is also unused in both constructions. It may be added to their union without a gap because

    951q² ≤ (B_right+941q²)−A_left+1,

which follows already from 10q²≤W+q(P+18), and hence from q<P/7 and the fixed-H bound M−g>P·6/7. (Here B_right−A_right=q(P+18).) Thus physical sums cover an interval from A_left through B_right+1892q². This avoids the false assertion W>10q², which does not follow at d=18.

## Whole q² rows and fresh qr rows

The low lifted interval meets X=A+q²[g,M], since 1892>g. This X is continuous because W>q². Similarly Y=A+q²[P+g,S−g] is continuous. Both use full q²-P rows independent of A, so even q²P is proper because r is absent. They are *alternative* constructions to the preceding q²-coin lift, and need not reserve those q² coins. Their gap is at most Cq², and each has W₂=W+q²(M−g) integer points.

Use qr times the 15 fixed H-divisors with coefficients c₁,…,c₁₃,951,1951, total 3843, all at most 1951. They have valuations (1,1), disjoint from the unit, q and q² rows used in X and Y, and are proper because they omit one q. If qr>Cq², adjoining qr to each interval bridges X to Y and extends Y through q²S: W₂>q²P/2>qr because r<Pq/18, while M−g>P/2. If qr≤Cq², the fixed-H inequality M−g>1951C implies W₂>1951Cq²≥1951qr; adjoining the 15 qr-coins preserves connectedness, and their total shift 3843qr exceeds both Cq² and gq² because r>q and 3843>C,g. Thus X, Y and their translates cover through q²S. The earlier [g,qS] joins the lift since A_left=qg+g<qS. Distinct intervals and translates are alternative subset representations; within each representation the involved divisor rows have distinct exterior valuations.

Finally N/q=Pqr is deficient, so the same true excess obeys

    E(N)=q E(N/q)+σ(Pr)<S(r+1)<q²S,

using r<q²/2 and q≥3. Since E≥g, it is represented by distinct proper divisors, and complementary proper divisors represent N. Thus N is semiperfect, excluding weirdness in this conditional cell.

The separate finite replay `check-square-singleton-d18-wide-row-terra.py` checks the fixed-H coin and size inputs, not the inherited center, near theorem, interval arguments or existence of a prefix.
