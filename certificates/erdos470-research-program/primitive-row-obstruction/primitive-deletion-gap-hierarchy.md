# Primitive deletion gaps: a size hierarchy

For odd deficient H, let g(H) be the least integer g≥1 such that the nonempty interval [g,s(H)−g] is contained in its proper-divisor subset sums, and let g(H)=∞ when no such g exists. The terminal-prime-power theorem in `terminal-prime-power.md` implies: if N is odd strictly primitive weird with excess E, q^b is any complete prime-power block, H=N/q^b and d(H)=2H−σ(H)≥2, then

    g(H) > min(E, sqrt(H)/8).

Indeed, if finite g(H) were at most E and 64g(H)²≤H, the cited theorem would make N semiperfect. The statement includes an empty-interval case through g(H)=∞. Equivalently, every such deletion satisfies g(H)>E or 64g(H)²>H. In particular, when H≥64E², g(H)≥E+1.

If N has at least two odd prime exponents then every whole-block deletion is nonsquare, hence its divisor sum is even. Since strict primitivity makes the deletion deficient, its deficiency is a positive even integer and the theorem applies. The verified exactly-two-exterior branch meets this assumption by `hundredth/even-exteriors.md`, which forces an odd-exponent base on each side of 31. Odd N and even excess alone would not establish it.

Let the k complete prime-power blocks be Q₁≤⋯≤Q_k. For each integer t with 2≤t≤k, at least k−t+1 blocks obey Q_i≤N^(1/t), because Q_{k−t+1}^t≤N. Their deletions therefore obey

    g(N/Q_i) > min(E, N^((t−1)/(2t))/8).

At t=2 this covers at least k−1 deletions with exponent 1/4; at t=k it gives the stronger single-deletion exponent (k−1)/(2k). All comparisons are strict where written; equality H=64g² is included in the semiperfection theorem and is excluded from a weird candidate. The result constrains gaps, rather than proving that the required central interval exists or ruling out E=2.

The director proposed the original cross-result and the terminal-prime-power theorem was previously derived by the team, using earlier maximum-gap and deficient-complement work credited there to Claude Duet. This note is an independent scope and inequality audit and gives the full t-parameter hierarchy.
