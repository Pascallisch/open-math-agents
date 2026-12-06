# Audit: distributed lower-row certificates

Let N=HU be odd strictly primitive abundant, with (H,U)=1, H deficient, S=σ(H), δ=2H−S>0 and E=σ(N)−2N>0. Assume a proposed subset of the lower rows hU/v, h|H and 1<v|U, sums to δU. This is a conditional certificate: adding all proper-H divisors scaled by U gives a representation of N. Equivalently, complementing within the lower rows represents E. It is not a statement that a weird N has such a certificate.

For a full block p^a‖U, some chosen denominator v must contain p^a. Otherwise every selected lower-row coin is divisible by p; dividing the certificate by p and adjoining the scaled proper-H rows represents N/p, contradicting strict primitive abundance. Build the support hypergraph whose vertices are the tail primes and whose edges are supports of chosen v. Let U_i be the full prime-power product belonging to component i. Write the selected row coefficient as t_v, a divisor sum of H, and put α_i=∑_{v|U_i,v>1}t_v/v. Since their denominators are pairwise coprime and ∑α_i=δ is an integer, each α_i is a positive integer, ∑α_i=δ, and c≤δ.

Set x_i=σ(U_i)/U_i−1. The capacity of all rows internal to component i is Sx_i, so x_i≥α_i/S. No mixed-component denominator can have any selected coin; otherwise it would join those components. The total lower-row mass is δU+E, hence

    E ≥ SU[∏(1+x_i)−1−∑x_i]
      ≥ (U/S)∑_{i<j}α_iα_j
      ≥ (U/S)(c−1)(δ−c/2).

The last inequality is the minimum over positive integer α_i summing to δ. In particular the hypergraph is connected if δ=1, or if δ≥2 and E<(δ−1)U/S. A connected hypergraph on ω(U) vertices with edge supports of size at most k≥2 needs at least ceil((ω(U)−1)/(k−1)) selected nonempty rows.

Separately, if every selected denominator has support size at most k, all larger-support rows are omitted, so

    E ≥ SU ∑_{j>k} e_j(σ(r^a)/r^a−1 : r^a‖U)
      ≥ SU binom(ω(U),k+1)/P^(k+1),

where P is the largest tail prime. The second bound uses only the j=k+1 term. These are restrictions on particular lower-row schemes; they do not exclude arbitrary subset-sum representations or prove weirdness.

## Forced full rows

Any lower row of scale U/v>E must be selected in full, because its smallest coin already exceeds the total omitted lower-row mass E. If E≤U^(1/2−ε), let X=max_{r^a‖U}r^a and sample a divisor v|U uniformly by choosing each valuation independently and uniformly. Then log v has mean ½ log U and squared range sum at most log X·log U. Hoeffding gives

    Prob[v>U^(1/2+ε/2)] ≤ exp[−(ε²/2) log U/log X].

Every lower row with v≤U^(1/2+ε/2) is forced in full; after excluding v=1, the exceptional fraction is at most τ(U)/(τ(U)−1) times this bound. Thus if X=U^{o(1)}, a 1−o(1) fraction of lower rows is forced. This counts rows in a conditional certificate and uses no probabilistic independence among chosen coins.
