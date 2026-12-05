# Persisting the first radius through a second shell

The director's composition of the boosted bridge and second-shell fold is valid under the following explicit unitary-support hypotheses. Let N=B₂M₂, with gcd(B₂,M₂)=1 and M₂ containing at least three distinct shell-prime bases q_i. Suppose an earlier folded coin set C and every distinct proper boost coin used to enlarge it consist of divisors of B₂. Assume the cross-row construction in `two-shell-cross-row-bridge.md`, including its size and overlap conditions, certifies [g,g₂], and the standard proper-M₂ row fold over B₂ certifies [g₂,W₂−g₂], where W₂=σ(B₂)s(M₂). Finally assume W₂≥2g₂−1.

Every bridge coin is in the single coin set

    C₂={a d : a|B₂, d|M₂, d<M₂}.

Indeed its M₂ component is 1, a single q_i, or q_iq_j; these are proper M₂ divisors because at least three distinct shell primes are present. Its B₂ component divides B₂, including all separately selected boost coins. Pairwise coprimality prevents row collisions, and the bridge's unit-removal rule prevents reuse of raw q_i. The set C₂ consists of distinct proper divisors of N and has total W₂.

The first two certificates therefore lie in the same subset-sum set P(C₂), giving [g,W₂−g₂]. Complementation within C₂ reflects the bridge interval into [W₂−g₂,W₂−g]; equivalently it reflects the preceding full interval into [g₂,W₂−g]. Since W₂≥2g₂−1, these pieces touch or overlap and P(C₂) contains [g,W₂−g]. Thus the smaller original radius g persists, and the same argument can be iterated through any finite sequence of compatible disjoint shells and boosts. None of the required shell size, first-shift, row-width or support conditions is automatic merely from a later dense shell.

At a terminal strictly primitive N=B₂M₂, B₂ is a proper deficient divisor and M₂≥g, giving

    E=σ(B₂)s(M₂)−M₂(2B₂−σ(B₂)) ≤ W₂−g.

If additionally an earlier unitary prefix X has h=gcd(2X,σ(X))≥g, then h|E, so positive E≥g and the persistent interval represents the actual excess. Hence such a terminal N is semiperfect. This is a conditional closure, not an assertion that every large-prime tail supplies the required bridges.

The `old-singleton-row-bootstrap.md` control M₁=315, B₁=127 explicitly produces a deficient prefix X=40005 with h=6≥g=3 and extends the certified old interval past a previously escaped prime 39551. It is a local boost control; it does not provide the dense second shell or a primitive abundant completion. The director proposed the C₂ embedding and reflection composition; this note independently checks its support and endpoint conditions.
