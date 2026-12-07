# A direct prime-exponent bound on the actual excess-942 construction

The director's construction-side consequence of the [all-prime comparison](exceptional-three-envelope.md), 7 December 2026. Suppose all prime factors of Q are at least 317 and 104σ(Q)=105Q+157, as on the team's candidate family. Let p^a be an exact prime power in Q, M=Q/p^a, and D=τ(M). Then

    p^a < z₂(p)^D,   z₂(p)=ceil((104p·318²)^{1/4}).

In particular a+1≤D. This is a restriction on Q itself. Applying exponent balance to 315Q would instead give the weaker a+1≤12D for this marked block. The equation alone with the prime floor suffices regardless of the true number of primes or heights. For p≥20000 we also have

    p^a < z₃(p)^D,   z₃(p)=ceil((104p·318³)^{1/8}).

As p→∞ the latter bounds a/D by 1/8+O(1/log p). It does not produce a Q or prove the equation impossible.

A single prime base cannot suffice: I(Q)<317/316<105/104 for any power of a prime ≥317. For each p^a the exact equality gives

    p[105(Q/p)−104σ(Q/p)] = 104σ(M)−157 > 0.

Every proper divisor of Q thus has index below 105/104. Set α=104p, β=105(p−1). Abundance at that threshold implies the saturated p-block and M cross. Equality at any divisor R of M is impossible, since p does not divide 105R. If R is the first crossing in actual slope order, the deficiency at p^{a−1}R gives

    p^a < α σ(R)/(α σ(R)−βR) ≤ α σ(R).

Take h=2 or 3 and L=317. The [mixed-height reference argument](exceptional-three-envelope.md) applies with arbitrary integer z≥2 in place of 3^τ(F). Assuming p^a≥z^D excludes every cheap prefix ασ(J)<z^τ(J) by the same integer reset and suffix product comparison. But all remaining bases are at least L and the reference satisfies

    α·318^h ≤ z^{2^h},    318≤z^{2^{h−1}},
    (317/316)^h·(z^{2^h}−1)/(z^{2^h}−3) < β/α.

The first holds by the chosen ceiling. For the other two, z increases and β/α increases with p, so check only the starting value. At h=2,p=317 one has z=241 and the strictly positive margin in the last inequality is 7925546707965/86761083507013838. At h=3,p=20000 one has z=54 and margin 610350092885178433573/14829437674140874797792000. Thus the actual crossing contradicts the assumed domination. For h=2, z₂(p)≤p for every p≥317 because 104·318²≤317³. This proves the integer exponent assertion. The h=3 start is a convenient valid threshold and does not claim optimality.

## Independent improvements for the actual permitted support

Terra Nonexistence I and Terra Existence checked the deletion and the endpoint estimates independently. Their three-block argument also works for p≥11018 (the first possible prime thereafter is 11027). The optional prime 631 need not occur. For p=317 all other primes are at least 631.

For p≥10000 the director's distinct-prime comparison with six reference blocks gives z=ceil((104p·948⁶)^(1/64)) and p^a<z^D on the program support: apart from 317 and optional 631, all bases are above 942. Cap each of the first six actual bases at 947 while preserving its actual height. The reference index there is at most (317/316)(631/630)(947/946)^4. The virtual costs are bounded by 948 to the sum of heights. Beyond the sixth block use the original reference construction. Terra Existence verified the two integer cost inequalities and the strict remaining index margin at the worst endpoint p=10000 in terra-e942-sparse-six-envelope.md. This improves the usable exponent bound even on marked bases where the uniform constant-logarithm estimate is less restrictive. The general [marked prime-power theorem](prime-power-size-by-complement.md) provides a stronger asymptotic rate.

