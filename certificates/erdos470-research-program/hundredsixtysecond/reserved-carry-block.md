# Amplifying spaced reachable carries with reserved divisor coins

5 December 2026. Director derivation and general reserve extension, with [independent Team Nonexistence parity proof](parity-carry-run-audit.md). Team Existence independently tested genuine finite controls. The theorem is conditional, with no bound on the number of core prime factors.

Let M be odd deficient, D=2M−σ(M)≥4, S=σ(M), s=S−M, and P a fresh odd prime with P≥2D and 0<T=2M−DP<P. In the [terminal graph](../hundredseventeenth/terminal-local-window.md), states are 0 through D, the initial state is 0, and u→v iff Pv−u is in the subset sums of the full divisors of M. The sole terminal is D. Let A be the proper-divisor sumset, so the full one is A∪(M+A).

Choose a set of reserved proper divisors, of total weight η and sumset B. Let Z be the sumset from the other proper divisors, so A=Z+B. If R⊆[0,D−1] consists of states reachable by depth a, then
\[
v\text{ is reachable by depth }a+1\quad\text{whenever}\quad Pv\in (R+B+Z)\cup(M+R+B+Z).
\]
This is substitution in the edge formula. Every path to a predecessor can be padded at 0. A reserved coin used in this outgoing row was not also used in Z, and earlier rows are distinct divisors.

If R+B contains all integers in [i,j] with j−i+1≥Δ(Z), then that test reaches every state v satisfying either of the exact interval guards
\[
i\le Pv\le j+s-\eta\quad\text{or}\quad M+i\le Pv\le M+j+s-\eta.
\]
The translates of [i,j] by consecutive elements of Z meet or touch, covering their hull. In particular, if i≤D and j≥η, the original P≥2D is enough to reach every interior destination except possibly the single center. Indeed the two covered bands then contain [D,s] and [M+D,S]. For even D=2h the lower group has v≤h−1 and the upper group v≥h+1. The closest endpoint margins are s−P(h−1)=P+T/2−D and P(h+1)−M=P−T/2. For odd D=2h+1 the groups are v≤h and v≥h+2, with margins (P+T)/2−D and (3P−T)/2. At the outer endpoints P≥D and S−P(D−1)=P+T−D≥0. These are the intervals needed for the earlier [center-free finish](../hundredtwentysecond/center-free-carry-block.md).

The terminal predecessor test is T−D+u∈A. If nobody passes it no exponent accepts. If there is a witness and its predecessor is the excluded central state, toggling the presence of coin 1 yields an adjacent interior predecessor which is already reachable. Thus a nonempty terminal band suffices for acceptance by depth a+2.

In particular reserve just divisor 1, so η=1 and B={0,1}. A reachable parity run i,i+2,…,i+2(k−1) provides a consecutive block of length 2k in R+B. Its lower endpoint is at most D−1 and its upper endpoint is at least 1. Whenever Δ(Z)≤2k the final band is automatically nonempty, because Δ(A)≤max(1,Δ(Z)−1)≤2k−1≤D. If T≤D the band contains 0, and otherwise its D integers lie within [0,s], as T<P<M/2 and s>P. More generally a string of reachable states separated by gaps at most 2 may replace the parity run when its augmented span is long enough and the actual terminal band is tested separately.

The positive check at (M,P)=(41265,509) has D=162, T=72, Δ(Z)=3, and R₁ missing exactly the central state 81. The criterion also applies here by using just the reachable states 0 and 2. The [exact bounded comparison](carry-parity-seed-search.out) found 225 qualifying pivots on 30 cores through M≤10⁶, but all already meet the earlier ordinary run test. It does not establish that the new sufficient condition is strictly stronger on an actual core, or that either type of span is universally forced.
