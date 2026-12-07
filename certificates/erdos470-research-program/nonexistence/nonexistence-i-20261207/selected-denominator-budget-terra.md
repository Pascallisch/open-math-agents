# Selection of three deletion pairs at one actual excess

Nonexistence I, 7 December 2026. The director supplied the donor-allocation lemma and requested combining the deleted product with the same expectation; the sharp primitive example is from `primitive-sharp-gcd-allocation-terra.md`. This selection result concerns one physical odd N. It does not assert the chosen pairs are the three largest prime-power products, nor does it assume an ordering of their gcds.

Let n=ω(N)≥6, E=σN−2N, H=gcd(N,σN)=gcd(N,E). Uniformly select six different input blocks and pair them into three unordered pairs. Let T_i denote the products of the full prime powers in the i-th pair, P=∏T_i, M_i=N/T_i, h_i=gcd(M_i,σM_i), D_i=M_i/h_i, and B_i=2M_i/gcd(2M_i,σM_i).

Set

    μ = 3−12/n+6/[n(n−1)].

There is one selection such that

    ∏D_i ≤ N^(3−6/n)/H^μ.                                        (1)

To prove this, distribute, for each input r^e||N, the h=v_r(H) output valuations among other blocks' σ-outputs, respecting donor capacity. Each allocated token has a distinct ordered recipient/donor pair. For such a pair the expected number of retained cofactors containing both is μ: each endpoint is deleted with probability 2/n per cofactor, and both are in a particular deleted pair with probability 2/[n(n−1)]. In any cofactor at most h≤e allocated units reach the recipient, so the cofactor gcd contains all surviving selected units. Consequently

    E[log ∏h_i] ≥ μ log H.

Independently of the σ-donor allocation, a block is selected with probability 6/n, so E[log P]=(6/n)log N. Taking the expectation of their *sum* proves the existence of a single selection with P∏h_i≥N^(6/n)H^μ. The exact identity ∏D_i=N³/(P∏h_i) gives (1). No independence between P and the h_i is used.

For B_i, observe B_i=D_i for nonsquare M_i and B_i=2D_i for square M_i. Let k be the number of odd-height input blocks of N and set

    s=3                if k=0;
      6/n              if k=1;
      6/[n(n−1)]       if k=2;
      0                if k≥3.

These are the exact expected numbers of square retained cofactors: a retained cofactor is square iff its deleted pair contains all odd-height blocks. Averaging log(P∏h_i)−S log 2 instead, where S is the actual number of square cofactors in the selection, gives the joint physical bound

    ∏B_i ≤ 2^s N^(3−6/n)/H^μ.                                    (2)

The exponent s is a real average; (2) does not claim a fractional number of square cofactors. If N is strictly primitive abundant then every A_i<B_i, so B_i≥2. If the B values in the chosen selection are b_1≤b_2≤b_3 and R denotes the right side of (2), then

    b_1≤R^(1/3), b_2≤(R/2)^(1/2), b_3≤R/4.

Thus any independently established common lower bound on the denominators of all pair deletions must fit R^(1/3); similarly any independent lower bounds on every disjoint triple can be tested against R. This is a denominator selection criterion, not by itself a new lower bound for E: the coarse crossing estimates and H≤N leave the direct disjoint-pair E estimate vacuous.

## When can all selections avoid gain?

If H=1, every retained h_i is 1 because M_i|N and σM_i|σN, so every selection has product H. If H>1, μ>1 for n≥6, and the same averaging applied just to ∏h_i shows some choice has ∏h_i≥H^μ>H. Thus **all** choices attain only the original H factor if and only if H=1. An individual choice can attain H even when H>1, as the physical example below shows.

For a finer exact test at n=6, let the recipient r^e lie in one deleted pair, and write w,x,y for v_r donor-output totals in its own pair and the other two pairs. Its contribution to v_r(∏h_i) is

    min(e,w+x)+min(e,w+y),

whereas v_r(H)=min(e,w+x+y). Equality for this r holds precisely when w=0 and either x+y≤e or min(x,y)=0. This characterizes a gain-free choice simultaneously for all r; it correctly allows multiple donors and saturated valuations.

## Same-E physical illustration

For N=68479515=3²·5·13·19·61·101, E=1157130 and H=585, strict primitivity is checked in the cited companion note. Three deleted pairs (3,13),(5,19),(61,101) give h_i=5,39,195, product 38025=65H, and

    ∏B_i=123325285329 < N²/H^(6/5) ≈ 2.24148·10^12.

All three cofactors are nonsquares. The guaranteed bound is already a 585^(6/5) reduction from the raw N² denominator product; this concrete choice gives the stronger factor 38025. The same N has a different pair selection with product exactly H, so selection matters. These are primitive abundant controls, not weird examples.
