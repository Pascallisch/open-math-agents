# Audit: degree-two dense-shell sharpening

Fix deficient H and polynomial-spread exponent B. At an abundant N=HP with gcd(H,P)=1, smallest/largest exterior bases p,q* with q*≤p^B, and N/q* deficient, abundance gives a fixed reciprocal mass. Among O_B(log p) dyadic shells, one [x,2x] has n≫_{H,B}x/log p exterior bases. The conclusions are asymptotic for fixed H,B.

## Reusing one template

Adjacent disjoint shell pairs yield ≫n short gaps d=O(x/n). For one gap, two disjoint groups of L repeated-gap pairs can be reserved, while leaving at least n/2 shell primes free. The first group gives a step-d interval of normalized span L; the second is an abstract template G for later anchor pairs.

For fresh u_i<v_i disjoint from the template and every other anchor, choose exactly one of u_i c,v_i c for each template coin c∈G. The attainable sums include

    u_i ΣG + (v_i−u_i)(A+d[0,L]),

where A+d[0,L] is the one-endpoint template interval. Thus attaching this family expands the current normalized step-d span by δ_i L, δ_i=v_i−u_i. Each scaled template occupies new degree-two coins; different anchor families cannot collide because their anchor primes are distinct and outside the template. The anchor-dependent baselines are retained as part of the attained interval and are counted in the total ground-coin mass below.

At every anchor step while at least n/2 primes remain, partition the shell into bins of length L. A densest bin contains ≫nL/x unused primes; its extreme primes satisfy δ_i≤L+1 and δ_i≫nL/x. The upper bound makes the shifted step-d intervals meet or touch. Taking

    t=O(1+x²/(d L δ_min)),       δ_min≍nL/x,

anchors with a sufficiently large constant gives ordinary-value span ≫x² before residue repair. The displayed asymptotic lower bound is uniform over the greedy steps as long as the reserve remains. The required t is polylogarithmic in p, so consuming 2t anchors does not threaten the n/2 reserve.

There are still d−1 unused primes in one residue class modulo d: d=O(x/n)=O(log p) and n/d≫d. Their prefix sums cover all residues because their common residue is coprime to d; eroding by O(dx)=o(x²) yields an ordinary interval of span ≫x². For d=1 this stage is empty. Its degree-two ground set has O(L+tL+d) coins and total mass

    Q ≪ x²L + x⁴/(d δ_min) + xd.                         (1)

This includes all amplification baselines and the bare residue-prime coins.

## Weighted gap and elementary logarithmic bound

Among all short-gap families with counts n_d and total ≫n, choose d maximizing d n_d. Since Σ_{d≤O(x/n)}1/d=O(log(2+x/n)),

    dL ≫ n/log(2+x/n),       L≫n²/[x log(2+x/n)].

Integer spacing in the dense bin gives δ_min≫nL/x, so dδ_min≫n²/[x log(2+x/n)]. With L≤O(n)≤O(x), (1) yields

    Q ≪_{H,B} x³ log²p log log p.

The log-log factor may be written log(2+log p) for small-p conventions. This weighted-gap choice can lose a log-log factor in the lower bound for L compared with maximizing n_d, but L and δ_min still grow like x/polylog(x), and t remains polylogarithmic.

## Brun–Titchmarsh sharpening

Alternatively use the classical Brun–Titchmarsh upper bound for primes in an interval of length δ_i+1. The densest L-bin contains ≫nL/x≫x/polylog(x) primes. Its span δ_i is at least this count minus one, so log δ_i≫log x. Brun–Titchmarsh then gives

    δ_i ≫ (nL/x) log x ≫_{H,B} L.

Consequently dδ_min≫dL≫n/log(2+x/n), and (1) improves to

    Q ≪_{H,B} x³ log p log log p.

The implicit constants can be small; this is compatible with δ_i≤L+1. This sharpened line uses an analytic prime upper bound, while the preceding line is elementary.

## Completion and scope

Because tL=O(x log²p log log p) in the elementary weighted argument, it is o(n²). The completed degree-two mass therefore contains ≫n² unused squarefree coins. The earlier exponent-vector exchange argument applies after degree-two exhaustion; the degree-three step can first be absorbed directly by this degree-two mass, and all later grades satisfy its predecessor bounds. Arbitrary actual prime powers in the chosen shell are permitted. The resulting proper center has g≤Q+1.

With the independently audited tail-fit and excess argument, a non-semiperfect N in the promised polynomial-spread regime must therefore have

    E=O_{H,B}(q*³ log²p log log p)

by the elementary weighted argument, or

    E=O_{H,B}(q*³ log p log log p)

using Brun–Titchmarsh. In particular these are polynomial fringes in log N for factored inputs under the original promises. Neither bound alone establishes semiperfection in the remaining fringe or applies without the tail-fit and N/q* deficiency hypotheses.
