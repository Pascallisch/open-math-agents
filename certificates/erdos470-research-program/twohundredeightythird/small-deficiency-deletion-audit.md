# Audit: small deficiencies after complete-block deletion

Let odd abundant N=Hp^a with p∤H and H deficient. Put δ=2H−σ(H)>0, E=σ(N)−2N>0, F=2H−pδ, and t=σ(p^{a−1}). The exact identities are

    Ft=δ+E,       H=(pδ+F)/2,       p^a=(p−1)t+1.

In particular F>0. For δ≤D and a≥2, put K=D+E. Then 4≤p+1≤t≤K and p≤t−1, so

    N≤(t−1)²[D(t−1)+K/t]/2
     ≤(K−1)²[D(K−1)+1]/2.

The middle expression is increasing for t≥1. Thus in an unbounded fixed-E,D family, a full-block deletion with positive deficiency ≤D must eventually delete a singleton.

For a singleton, exact rearrangement gives

    δ=(2H−E)/(p+1),
    δ≤D  iff  Dp(p+1)+Ep≥2N.

This is the corrected inequality; it does not alter the underlying exact identity.

Now suppose two distinct singleton full-block deletions have positive deficiencies δ_p,δ_q≤D. Write N=Apq with p,q∤A, S=σ(A), d=2A−S. The deficiency of either deletion already makes A deficient, since A is a proper divisor of Ap and Aq. Then

    δ_p=dq−S,       δ_q=dp−S,
    δ_pδ_q=2AS−dE.

Using S≥A and d≤2A gives

    A≤[E+√(E²+2D²)]/2.

In fact d≤A gives the sharper A≤[E+√(E²+8D²)]/4. Also p,q≤2A+D, so N has an explicit bounded cube envelope. Consequently at sufficiently large N, at most one complete-block deletion can have positive deficiency ≤D, and any such deletion is a singleton. Strict primitivity guarantees that all proper complete-block deletions are deficient; without it, the conclusion must be read only for deletions whose deficiencies are positive. Odd weirdness alone should not be used to infer that every proper divisor is deficient unless leastness or an equivalent assumption is included.
