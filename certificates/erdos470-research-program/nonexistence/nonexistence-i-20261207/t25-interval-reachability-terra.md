# Certified interval entry in the T25 carry graph

Nonexistence I, 7 December 2026. Thing 2's signed `actual-excess-directive/evidence/thing2-92e4a6ab9378-thing2-20261207T144415Z-ae-t25-excess-carry-matching.md` gives the exact actual-excess carry criterion. The interval propagation below is a sufficient certificate built from literal cofactor sums; interval and finite-carry antecedents are in `nonexistence/least-prime-axis.md`, `nonexistence/small-excess-axis-lock.md`, and `nonexistence/centered-terminal-carry-audit.md`. It does not assume the exponent bound forces the needed intervals and is not a solution of the odd weird problem.

Let N=Mp^a be strictly primitive abundant, p∤M, A=σ(M), d=2M−A>0, Y the sums of distinct divisors of M, and Y⁻ the sums of distinct proper divisors of M. All are actual physical divisors. Suppose we know integer intervals [l_i,u_i]⊂Y for i=1,…,a and [v,w]⊂Y⁻. Define

    L_0=U_0=0,
    L_i=ceil((L_(i−1)+l_i)/p),
    U_i=floor((U_(i−1)+u_i)/p).                                  (1)

If every L_i≤U_i and [L_a,U_a] intersects [d+v,d+w], then N is semiperfect. Indeed, by induction every integer in [L_(i−1),U_(i−1)] is reachable. Its Minkowski sum with the certified digit interval is every integer in [L_(i−1)+l_i,U_(i−1)+u_i]. Thus every multiple p·q in that range gives an actual transition to q, exactly the interval in (1). The intersecting terminal carry has the proper top digit required by Thing 2's result. This is a genuinely sufficient interval condition: it does not inspect the full carry graph and can be checked by rational endpoint arithmetic once literal subset-sum intervals are certified. It may fail when a representation exists.

A single-interval closed form is useful when Y contains [l,u] with u−l≥p−1. Put G_a=1+p+⋯+p^(a−1). The possible weighted lower digits ∑_{j=0}^{a−1}p^j c_j with c_j∈[l,u] fill the entire integer interval [lG_a,uG_a]: the width condition makes successive base-p translates touch. Therefore it suffices that

    [v,w] ∩ [ceil(lG_a/p^a)−d, floor(uG_a/p^a)−d] ≠ ∅.        (2)

Neither (1) nor (2) is asserted necessary. In particular a single repeated digit interval can fail while several intervals succeed.

## Controls at their actual integers

For the even weird number 70=2·35, a=1, A=48, d=22, E=4. Its actual full subset-sum set is

    Y(35)={0,1,5,6,7,8,12,13,35,36,40,41,42,43,47,48}.

The reachable carries after one layer are {0,3,4,6,18,20,21,24}; the accepting set d+Y⁻ is {22,23,27,28,29,30,34,35}. They are disjoint, so no sound interval certificate can give a false repair. For example [40,43]⊂Y propagates to [20,21], below every accepting state.

For 32445=3²·3605, 3605=5·7·103, the actual E is 6, A=4992 and d=2218. All maximal-deletion deficiencies are 1662,2162,1158,6, so it is strictly primitive abundant. Its sole distinct-divisor representation of E is 1+5, since the only proper divisors ≤6 are 1,3,5. The cofactor sums contain [5,8]={5,6,7,8}; by complement symmetry Y also contains [4984,4987]. Use

    [l_1,u_1]=[4984,4987],   [l_2,u_2]=[4992,4992],
    [v,w]=[0,0].

Equation (1) gives [L_1,U_1]={1662} and [L_2,U_2]={2218}={d}, certifying the unique true-excess representation. There is no accepted carry at depth 1 for this marked block; the two-step path is essential. The interval test is compatible with, but does not follow just from, a+1≤τ(M).
