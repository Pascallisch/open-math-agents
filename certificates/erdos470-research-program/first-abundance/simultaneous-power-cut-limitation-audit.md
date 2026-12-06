# Audit: simultaneous target cutoffs

Let N be odd strictly primitive abundant, and select k distinct prime bases p_i. Write Q_i=p_i^{a_i}||N, b_i=p_i^{j_i} with 1≤j_i≤a_i, H=N/∏Q_i, d_i=2(N/p_i)−σ(N/p_i)>0, and s_i=leastPrime(N/b_i). Assume the actual target satisfies E<b_i s_i for every selected cut. Since H is coprime to all selected Q_i, the prime-layer identity gives

    σ(N/Q_i)=E+p_i d_i < b_i s_i+p_i d_i.

Dividing each inequality by Q_i and multiplying yields exactly

    ∏[(b_i/Q_i)s_i+d_i/p_i^{a_i−1}]
       > σ(H)^k ∏Q_i^{k−2} ∏I(Q_i)^{k−1}.              (1)

This is valid even if H=1, provided the least-prime factors s_i are defined; the next conclusion needs H>1.

For k=2 and H>1, let t=leastPrime(H). Since H divides N/b_i, s_i≤t; also b_i/Q_i≤1. The product on the right of (1) is strictly larger than σ(H)². Thus one bracket exceeds σ(H), giving

    max_i d_i/p_i^{a_i−1}>σ(H)−t.

In fact the argument gives the stronger lower bound

    max_i d_i/p_i^{a_i−1}>σ(H)√[I(Q_1)I(Q_2)]−t.

Now replace either actual eligibility inequality by the coarse sufficient cutoff

    b_i s_i+p_i>σ(N/Q_i).

Its normalized left side is at most t+1≤σ(H), since H>1. If this coarse cutoff held for both i, multiplying the two strict inequalities would imply a product at most σ(H)² and simultaneously greater than σ(H)²I(Q_1)I(Q_2), impossible. This conclusion is about the coarse forcing condition only; actual simultaneous cutoffs can and do occur when the deficiencies are larger.

Every odd abundant N has at least three distinct prime bases, since the saturated index for any two is at most (3/2)(5/4)=15/8<2. Hence for every pair of prime bases in an odd strictly primitive abundant N, H=N/(Q_1Q_2)>1. Consequently **at most one prime base can satisfy the coarse cutoff**, even if the cut heights j are chosen separately. In particular, when j_i=a_i, the still coarser dominant-block inequality Q_i s_i≥2(N/Q_i) cannot force two prime bases simultaneously. This does not preclude two or more actual target cutoffs: for N=351351,E=18, the independently checked cuts (3,2),(7,1),(11,1),(13,1) all satisfy their actual thresholds.
