# Reciprocal mass controls every cross-degree transition

Let B=∏_{i=1}^m q_i^{a_i} with distinct primes and positive exponents, and list all T=Σa_i prime occurrences in increasing order x1≤⋯≤xT. Set u_j=∏_{i≤j}x_i, u0=1, and let M_j be the sum of all degree-j divisors of B. For every 2≤j≤T,

    M_{j−1} ≥ u_j Σ_{q|B} 1/q.                              (1)

For each q dividing u_j, select the degree-(j−1) divisor u_j/q. For each q not dividing u_j, select u_{j−2}q; this is a valid divisor of B and is at least u_j/q because q≥x_j≥x_{j−1}. Both collections have distinct elements, and the second contains a prime base absent from every element of the first. Summing proves (1), including capacities larger than one. At j=T there is the exact identity M_{T−1}=BΣ1/q.

In the notation of wide-span-row-mass.md, if Δ≥1 and

    (σ(C)−1) Σ_{q|B}1/q ≥ Δ,                              (2)

then (1) implies all its cross-degree inequalities, and its top inequality follows by equality. Conditions on adjacent base ratios, old-row mass and the initial symmetric band are still needed. In particular (2) alone does not create the center, resolve low holes, or eliminate reuse of the initially reserved bare coins.

If N=CB is abundant and C is deficient, put S=σ(C), D=2C−S>0 and q1=min_{q|B}q. Since I(B)>2C/S and log I(B)≤Σ1/(q−1)≤q1/(q1−1) Σ1/q, one has

    Σ1/q > (1−1/q1) log(2C/S).

Thus (2) is automatic when (S−1)(1−1/q1)log(2C/S)≥Δ. A simple, generally nonoptimal sufficient core geometry is Δ≤D−1, S≥2D²−1, q1≥2D: use log(1+D/S)≥D/(S+D), and (2D−1)(S−1)≥2(D−1)(S+D). For C=585, S=1092, D=78, Δ=2 and q1≥439, the sharper logarithmic lower bound is about 75.10>2, even though S<2D²−1. These conclusions depend on actual abundance, and do not give a global odd-weird exclusion.

The symmetric initial cardinality band remains essential for claiming the final radius F+L; exact arithmetic on reciprocal mass alone makes no statement about omitted low excesses.

## Interleaved full rows and exact old-gap sizes

Let D_all be the maximum gap in the subset-sum set of all divisors of C, and D_* that of all nonunit divisors. If the current integer interval has endpoint span W, a new disjoint row whose subset sums have maximum gap d and are scaled by v joins provided W+1≥dv; once joined it increases span by v times the row's total coin value. For the degree-one nonunit rows this total is S−1, and for later complete old-divisor rows it is S. Hence a sorted scale list can be folded successively if its ratios are at most 1+(S−1)/D_* or 1+S/D_all respectively. Degree-j scales obey the maximum adjacent-base ratio by the adjacent-transfer graph. The first degree must start with W0+1≥D_*q1 and the old full coin must fit; the initial cardinality band must be symmetric. Once each lower degree is fully folded, (S−1)Σ1/q≥max(D_all,Δ) supplies every interior transition and the final proper-only top row via (1).

For deficient C, writing D=C−s and Δ for proper-sum gap, the exact full-divisor gap is D_all=max(D,Δ), since full sums are A∪(C+A). If Δ0 denotes the gap after deleting the proper coin 1 (with Δ0=0 for a singleton set), then D_*=max(D+1,Δ0) and Δ0≤Δ+1. Thus D_*≤max(D,Δ)+1, but neither D_all=Δ nor D_*≤Δ+1 holds in general. Example C=9 has A={0,1,3,4}, Δ=2, D=5, D_all=5, and nonunit sums {0,3,9,12} with D_*=6. If width instead denotes the number of integer points, the joining condition is width≥dv; mixing these conventions loses one at an endpoint.
