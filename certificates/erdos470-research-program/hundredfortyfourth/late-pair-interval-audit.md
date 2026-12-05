# Two fresh coins after a stopped interval

Let Y be the subset sums of all divisors of an odd M≥3, and suppose [F,U]⊂Y with 1≤F≤U. Set W=U−F+1. Let q0 be the least of a nonempty set of distinct fresh odd primes in an arbitrary tail; assume q0>W. For any 0≤n≤3W+2, every eligible divisor involving a fresh prime is a bare prime, and at most two bare prime coins can be used: n<3q0, every old divisor except 1 is at least 3, and q0²≥3q0. Thus n is represented if and only if at least one of

    n∈Y,  n−q_i∈Y,  n−q_i−q_j∈Y (i<j)

holds, with negative arguments excluded. Fresh coins and old divisors are disjoint proper divisors of the complete product.

If n is unrepresented, no fresh prime lies in [n−U,n−F]. If two fresh primes exist, q0+q1>n−F: otherwise F≤n−q0−q1≤U, because 2q0≥2W+2 and n≤3W+2. In fact, for every eligible pair q_i+q_j≤n, its residual is a low hole in H_Y=[0,F−1]\Y. These low-hole conditions together with the single-prime conditions give an exact finite certificate, not merely a necessary one.

There is a short-window consequence. If q0<n−U, every later fresh prime below n−U lies in

    (n−F−q0, n−U),

an open interval containing q0−W integers. Every fresh prime in [n−U,n] must instead equal n−h for h∈H_Y. Hence the number of fresh bases ≤n is at most

    1 + ceil((q0−W)/2) + |H_Y|.

The first term allows q0 and the second overcounts the odd integers in the short interval. If q0≥n−U, the forbidden single-prime interval implies every fresh prime ≤n is n−h for some h∈H_Y, and there are at most |H_Y| of them. In either case primes above n remain unrestricted by this certificate, so these counts alone do not bound rank or tail reciprocal mass. The inequality n−U≤2q0 follows directly from n≤3W+2, F≥1 and q0≥W+1.

The exact-excess condition, abundance and any gcd constraints are additional hypotheses in an application; the statement itself is purely additive and makes no claim that a surviving target is an actual excess.
