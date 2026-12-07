# Audit: abundant controls and deletion margins

Internal audit, 2026-12-07. Construction and saturated-minimality idea are the director's; no E942 witness or Dot approval is claimed.

Fix t,s as genuine primes with F=0 modulo the desired J when W=1, s=1 mod t, and λ=b/[a(1+1/t)(1+1/s)]>1. Choose distinct, sufficiently large primes u=1 mod J with saturated factors u/(u−1), in a finite inclusion-minimal set whose product P exceeds λ. Divergence of reciprocal primes in the fixed class gives existence, with factors individually as close to 1 as desired. Inclusion-minimality gives P/[u/(u−1)]<=λ for every u. Also P/λ<1+η if every factor is <1+η.

Choose a prime L=1 mod J, larger than every fixed and chosen input and forbidden prime. Use W=product u^(L−1), as in the director's prime-height construction. The finite product P_L increases to P. For large L it exceeds λ, making N=315G·953²·W·t·s abundant, while deleting any entire u block makes it deficient: the resulting finite product is below λ: with another u present it is strictly below the corresponding saturated product, which is at most λ; if no u remains it equals 1<λ. The gcd and prescribed-congruence conditions remain valid because W=sigma(W)=1 mod J and each sigma(u^(L−1)) avoids every input prime below L. All u were selected above t,s and prior outputs, so no u divides their divisor sums.

The index of N has overshoot at most η above the threshold. Choose η smaller than each of the finitely many fixed/terminal single-copy deletion losses (for the primes of 315, G, 953², t,s), and choose L to cross; every such deletion is then deficient. Deleting any additional full blocks lowers the index, so every nontrivial full-block deletion is deficient. Since E(N)=942+6F and F>0, E(N)>942. This argument does not establish that deleting a single copy of a high-power u makes N deficient.

For the remaining question, the following exact condition uses the actual same integer N. If p^e exactly divides N and H=N/p^e, then

    E(N/p) = [E(N)−sigma(H)]/p.

It follows that N is abundant and every single-copy deletion is deficient exactly when

    0<E(N)<min_{p|N} sigma(N/p^v_p(N)).

Equivalently, in the present notation, require 0<F and 942+6F<sigma(N/u^(L−1)) for every u, plus the analogous fixed-base inequalities. Increasing L by itself does not give this: the relative index change from decreasing u^(L−1) by one copy is of order u^(-L), whereas P_L approaches P>λ with a generally nonzero limiting overshoot. Selecting L from a congruence class also need not hit the shrinking crossing window. No impossibility is asserted; this records the unresolved absolute-accuracy requirement.
