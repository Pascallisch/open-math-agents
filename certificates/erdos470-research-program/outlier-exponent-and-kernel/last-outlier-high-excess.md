# A final-outlier alternative for the high target

Suppose N=M B q^a is odd strictly primitive weird, with M,B,q pairwise coprime, a≥1, q prime, and M a product of complete prime-power blocks whose bases lie in a dyadic shell [Y,2Y]. Assume Y≥10, M has at least 100Y^(3/4) distinct prime bases, and the proper-M divisor rows have already been folded over all divisors of B to cover

    [g, σ(B)S−g],    g=5Y³,  S=σ(M)−M.

The prior dense-shell theorem guarantees [g,S−g] in M, S≥M/(2Y), M≥g and S≥4g. The moderate-base condition of `escaped-prefix-shell-mass.md` is one sufficient way to fold B, but any independently certified fold will do. No upper bound is assumed on rank, prime bases of B or a. Then

    E(N)<5Y³   OR   0<2(N/q)−σ(N/q)<40Y⁴.

Proof: assume E≥g. Since N is weird, the partial-fold interval forces E>σ(B)S−g. If qg≤σ(B)S−2g+1, appending the q^j rows for 1≤j≤a gives the larger proper-divisor interval [g,σ(B)σ(q^a)S−g]. Treat all already folded proper-M rows over B as one digit set: it contains 0, σ(B)S and the displayed centered interval, so its maximum gap is at most g. Its q^j-scaled copies are disjoint coin sets. The first overlap uses the assumed inequality; thereafter the accumulated interval is wider by σ(B)S times each prior q power, so the scaled gaps also fit. The coprime complement A=Bq^a is a proper deficient divisor, so E=σ(A)S−M(2A−σ(A))≤σ(A)S−g, a contradiction. Thus

    qg>σ(B)S−2g+1>σ(B)S/2.

Strict primitivity gives δ=2(N/q)−σ(N/q)>0, and the exact q-deletion identity gives

    E=σ(MB)−qδ=σ(B)(M+S)−qδ.

The high-target inequality then yields qδ<σ(B)M+g≤2σ(B)M. Combining with the last displayed bound and S≥M/(2Y) gives δ<4Mg/S≤8Yg=40Y⁴. This establishes the alternative, including repeated q.

The result specializes the previously established last-dense-shell near-perfect alternative, here applying the actual high-target inequality to the final deletion N/q. It does not rule out the small-E or small-deficiency branch and does not handle several unresolved large cofactor bases unless their preceding rows have first been folded into B. No existence or nonexistence conclusion is claimed.
