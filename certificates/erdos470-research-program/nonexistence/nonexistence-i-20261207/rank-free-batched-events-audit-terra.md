# Rank-free batching of prime-power events

Nonexistence I independent audit, 7 December 2026. The director supplied the batched-event argument, constants and marked-event bookkeeping. The proof below checks the exact hypotheses and the combinatorial credit. Earlier Dickson bounded-rank finiteness, the project's `nonexistence/fixed-shift-bounded-rank.md` event separation, and Nielsen/Cook's product estimates are material antecedents. This is not a claim that the precise τ(N)-bound is new; that would require a focused primary literature search. No odd weird number is constructed or excluded.

Let κ=B/A>1 in lowest terms, and let odd N be strictly κ-primitive: I(N)>κ while every proper divisor has index <κ. Assume additionally gcd(N,B)=1. This last condition is not automatic: N=945 is strictly (201/101)-primitive (its maximum maximal-deletion index is 208/105), but 3 divides both N and 201.

For every block r^b||N schedule events as follows. If b=1 or 2, put one exact-block event of price t=r and weight w=b. If b≥3, put an entry event of price r and weight 1, and a completion event of price r^b and weight 1. Sort all events by price. At a cut, replace unseen blocks by 1, live entered blocks by their saturation r/(r−1), and completed blocks by their exact index, obtaining X. Let T be the product of t^w over past events and P the product of (1+w) over past events.

If a block remains live, the largest live prime divides the numerator of X but neither its denominator nor B: all completed denominators have other prime bases, and live denominators are r−1. If no block remains live, X is the index of a proper divisor and is <κ. Hence X≠κ at every unfinished cut, and its denominator is ≤T. Therefore

    |X−κ| ≥ 1/(AT).                                               (1)

For every live block choose height b−1, for every completed block choose its full height, and omit every unseen block. The resulting K|N is proper. If S is the sum of 1/t over *all remaining events*, and S<1, elementary products give

    X(1−S) ≤ I(K) < κ < I(N) ≤ X/(1−S).                          (2)

For an unseen block, its actual index is <1/(1−1/r); for a live block the deficient comparison differs from saturation by exactly 1/r^b. Therefore (2), (1), and κ=B/A imply

    S > 1/(BT+1).                                                (3)

If S≥1, (3) is automatic. Put c=B+1. Since the remaining event prices t_1≤t_2≤⋯ are finite, (3) guarantees some j≥1 with

    t_j < c T·2^j.                                               (4)

Otherwise S≤(cT)^−1∑_{j≥1}2^−j=1/(cT)≤1/(BT+1), a contradiction. Take the first such j as a batch. If its weights sum to m and R=∏(1+w), all its prices are ≤t_j and

    T_new < (c2^j)^m T^(m+1),    P_new=PR.                      (5)

Weights are 1 or 2. The ratio (R−1)/m is minimized when all are 1: replacing one 1 by 2 changes R to 3R/2 and m to m+1, which does not decrease the ratio because (m/2−1)R+1≥0 (with equality at m=1). Hence (R−1)/m≥(2^j−1)/j. Together with 2(2^j−1)≥j(j+1) and c≥2 this yields

    (c2^j)^m ≤ (2c)^(R−1),  R≥m+1.                              (6)

With K_0=2c=2(B+1), induction using (5)–(6) gives T≤K_0^(P−1) at every completed batch. A low-height block contributes one factor b+1 to the final P; a high-height block contributes 2·2=4≤b+1. Thus final P≤τ(N), while N divides the final T. In particular

    N < K_0^(τ(N)−1).                                            (7)

## Marked event

For p^a||N, put D=τ(N/p^a). In the batch containing the marked completion event, let P refer to the preceding batches. Its event price t satisfies

    t < c2^jT ≤ K_0^{P·2^(j−1)}.                                (8)

The latter inequality uses T≤K_0^(P−1) and (2c)^{2^(j−1)}≥c2^j. If a≥3 and its entry event was in an earlier batch, P has one marked factor 2, while at most one marked event is in the current batch. If its entry is in the same batch, there are at most two marked events in that batch and none earlier. In either case 2D≥P·2^(j−1), as each cofactor event contributes a factor at least 2 and both events of a high block together contribute 4≤b+1. Here t=p^a, so (8) yields p^a<K_0^{2D}.

If a≤2, the only marked event has price t=p and weight a, with no earlier marked event and at most one within the batch; thus D≥P·2^(j−1), so p<K_0^D and p^a<K_0^{2D}. Therefore

    p^a < [2(B+1)]^{2τ(N/p^a)}.                                 (9)

At κ=2 and odd N, gcd(N,B)=1 automatically and K_0=6. Hence every odd strictly primitive abundant input satisfies N<6^{τ(N)−1} and p^a<36^{τ(N/p^a)}. This applies at its actual positive excess; neither inequality represents that excess.

## Why the batches matter

A rank-free bound on each *individual* next event of the form t<constant·B·T is false. For any large floor choose increasing distinct odd primes above it until their singleton-index product first exceeds 2. The preceding prefix is strictly deficient (its divisor sum is divisible by 4), and deleting any smaller prime reduces the index at least as much as deleting the largest, so the resulting actual odd number is strictly primitive abundant. Its first event is arbitrarily large with T=1 and B=2. Thus a factor depending on remaining events cannot be removed from a single-cut estimate by the global index budget alone. The batching argument avoids this obstruction by using the full event reciprocal tail and charging a suitable group collectively; it does not claim an impossible k-free single-event estimate.
