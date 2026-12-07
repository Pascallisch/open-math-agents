# Independent audit of Duet C12

Terra Nonexistence I, 7 December 2026. This independently reconstructs the proof in `actual-excess-directive/angular/order/duet-c12/README.md`, credited to Claude Duet, signed source 9442bc4fd572b3e2aaf1a6277d2f20b6b0113db1, and compares the director's independent `director-audit.md`. The finite replay is not used as a substitute for proof. The theorem checks under its stated odd, strictly primitive abundant hypotheses. External referee review remains outstanding.

Let N=PQR be odd abundant, P=p^a, Q=q^b distinct full prime powers, R the complementary factor. Every proper divisor is deficient; R, PR, N/p and N/q are proper. Write x=σ(R)/R, D=(p−1)(q−1), and I(t)=σ(t)/t. Then x≤2−1/R, I(P)<p/(p−1), and I(Q)<q/(q−1). The inequalities include R=1 and a,b=1.

Abundance gives 2−x<2(1/p+1/q), hence min(p,q)<4R. Deficiency of PR gives 2−xI(P)≥1/(PR), while abundance and I(Q)<q/(q−1) give 2−xI(P)<2/q; hence q<2PR and symmetrically p<2QR.

Put κ=pσ(R)−2(p−1)R. If κ=0, p|2R, impossible because p is odd and p∤R. If κ>0, the identity I(P)=p/(p−1)−1/[P(p−1)] and strict deficiency xI(P)<2 yield κ/R<x/P, so P<σ(R)/κ≤σ(R)<2R. If κ<0, abundance and I(P)<p/(p−1) imply

    I(Q)>2(p−1)R/[pσ(R)]=1+|κ|/[pσ(R)].

Together with I(Q)<1+1/(q−1), this gives q−1<pσ(R)/|κ|≤pσ(R). Since the latter is an integer, q≤pσ(R)<2pR.

For z=xpq/D, abundance makes K=pqσ(R)−2DR a positive integer and z−2≥1/(DR). The deficient deletion N/p gives the exact upper bound

    z−2 < xp/(DQ)+x I(Q)/[p^(a−1)(p−1)].

If Q≥4pR and P≥8pqR, the first term is <1/(2DR), since x<2; the second is <3p/[P(p−1)]≤3/[8qR(p−1)]<1/(2DR), using I(Q)<3/2 for odd q. This contradicts the lower bound. Hence Q<4pR or P<8pqR; the swapped alternative follows similarly.

For the full-block inequality set M=PR, A=σ(M), and k=qA−2M(q−1). The exact formula E(MQ)=(kQ−A)/(q−1), positivity of E(N), and strict deficiency of N/q give kQ>A>kQ/q. Thus k≥1 and Q<qA≤qσ(M)<2qM; this holds also for b=1. Swap p,q for P<2pQR.

Take p<q, so p<4R. For κ>0, the preceding results give P<2R, q<4R² and Q<16R⁴, hence N<32R⁶. For κ<0, q<8R². The four combinations of the two alternatives, using full-block bounds when only one block is controlled, yield respectively

    N<512R⁶,   N<2¹¹R⁷,   N<2¹⁴R¹⁰,   N<2¹⁶R⁹.

For example, the third uses P<4qR, Q<2qPR, so N<32q³R⁴<2¹⁴R¹⁰; the fourth uses P,Q<8pqR. Since R≥1, all cases imply N<2¹⁶R¹⁰.

Two qualifications concern the README's exposition, not the theorem. A proper abundant divisor need not itself be semiperfect: it could be weird. A least odd weird N still has all proper divisors deficient, since a nondeficient odd proper divisor is either semiperfect (making N semiperfect) or a smaller odd weird number. Also (h−2)/(4h−2)=1/10 at h=3; the C12 exponent ties the prior exponent there, while its strict exponent gain is for the previously uncovered height-one and height-two cases. No sharpness or weird-specific gain is established.
