# Cofiniteness of three ternary rays for a finite list of first coefficients

4 December 2026. This is a separate result prepared for independent audit. Team Nonexistence first proved the \(1,5,b\) theorem by variance of a two-digit set and the \(1,7,b\) case by a one-digit repair. The director and I independently checked the \(1,5,b\) case. I derived the component and moment criterion below to handle other first coefficients. The three-ray proof can be replayed by integer arithmetic and linear equations; it needs no numerical assumption about the third coefficient.

**Theorem.** Take any odd \(3\)-free \(5\le a\le67\), and any positive odd \(3\)-free integer \(b\) distinct from \(1,a\). Every sufficiently large integer \(n\) in the band \(3^{t-1}<n\le3^t\) is a sum of distinct coins \(r3^i\) with \(r=1,a,b\) and \(0\le i<t\). For fixed \(a\) a cutoff of size \(O_a(b^{K_a})\) suffices with effectively computable \(K_a\). For any \(3^v\Vert N\) with \({\rm lcm}(a,b)\mid N/3^v\), each excess \(E=\sigma(N)-2N\) between that cutoff and \(3^{v+1}\) makes \(N\) semiperfect. The numerical restriction concerns only the smaller selected fixed coefficient. The graph criterion also applies to independently tested other coefficients.

## Carries and the obstruction

Write \(C_j=\{\sum_{0\le i<j}\epsilon_i3^i:\epsilon_i=0,1\}\) and \(C\subset\mathbb Z_3\) for the compact set with the same infinitely many ternary digits. The deterministic mask machine for \(1,a\) starts at \(\{0\}\). For digit \(d=0,1,2\), least significant first, use
\[
 T_d(S)=\{(c+u-d)/3:c\in S,\ u\in\{0,1,a,a+1\},\ 3\mid c+u-d\}.
\]
For \(0\le x<3^t\), membership in \(C_t+aC_t\) is equivalent to terminal carry 0 being possible. All carries are bounded between 0 and \(\lfloor(a+1)/2\rfloor\); the transition follows from ordinary column addition. A mask is **permanent** if it and every state reachable from it contain 0. Its complement, called **unsafe**, is the reverse reachability closure of the masks missing 0. All graph calculations below use only states accessible from the initial mask.

It suffices to show that for some \(j=j(a,b)\), each residue \(n\bmod3^j\) admits \(x\in C_j\) such that the \(j\) low digits of \(n-bx\) lead to a permanent state. Suppose no \(j\) works. Bad target residues form a prefix-closed ternary tree, because any correction leading to permanence can be extended by zero coefficients. By compactness there is some \(n\in\mathbb Z_3\) for which **every** point of \(n-bC\) follows unsafe states forever. At any correction prefix of length \(l\), fix the integer \(x_0\in C_l\) used so far and let \(r\) be the ordinary residue of \(n-bx_0\bmod3^l\). The remaining higher input digits as all subsequent corrections vary are exactly the translated set
\[
 (n-bx_0-r)/3^l-bC.
\]
In particular there are two different possible next labels at every node, since \(3\nmid b\). Distinct input labels count separately even if their destination mask happens to coincide.

## Reducing an infinite correction tree to a component with two choices

First divide the unsafe induced graph into strongly connected components. Among the components visited by the correction tree, choose one which reaches no other visited component in the condensation ordering. Pass to a prefix visiting it. The *entire* subsequent correction tree stays there, since any exit reaches a strictly downstream visited component. Within this component discard all states with fewer than two internal digit labels. The full subtree misses every deleted state because its two choices must stay. Split the remaining graph into its strongly connected components, take a downstreammost visited one and repeat. Each nontrivial split or deletion decreases the number of states, and empty components cannot contain the subtree. Thus some correction prefix starts a complete infinite binary subtree in a surviving strongly connected induced graph with at least two internal labels per state. This argument justifies precisely the recursion in the [certificate](ternary-three-cylinders.py).

The certificate checks for every listed \(a\) that all such surviving components have **exactly two** internal digit labels at every state. In one such graph, starting at the prefix state \(s\), the internal length-\(j\) words number exactly \(2^j\) for each \(j\). The translated correction set modulo \(3^j\) also has precisely \(2^j\) elements, and they were all forced inside. The two sets agree at every depth. Uniform finite-level measures agree as well.

## The second moment in the 3-adic integers

At a state \(s\), give the two internal labelled edges \((d,v)\) equal weight \(1/2\). The conditional law of output digits has the recurrence \(X_s=d+3X_v\). Interpret its moments as limits in \(\mathbb Z_3\) of the ordinary uniform averages on length-\(j\) prefixes. These exist since \(2\) is a 3-adic unit and extending words preserves the prefix average modulo \(3^j\). If \(\mu_s\) and \(h_s\) denote its first and raw second moments then
\[
 2\mu_s=\sum_{(d,v)}(d+3\mu_v),\qquad
 2h_s=\sum_{(d,v)}(d^2+6d\mu_v+9h_v).
\]
Writing \(A\) for the labelled adjacency matrix, both \(2I-3A\) and \(2I-9A\) reduce to \(2I\bmod3\). Exact rational solutions exist uniquely, with denominators prime to 3, and coincide with the 3-adic moments.

The binary Cantor digits are independent uniform \(0,1\) at every finite depth, with variance \(1/4\). Consequently their limiting 3-adic variance is \(\tfrac14\sum_{i\ge0}9^i=-1/32\). Translation cancels in centered variance, so an obstructing slope must satisfy
\[
 b^2=-32(h_s-\mu_s^2).
\]
The sign here is essential. For \(a=13\) the components of sizes 6 and 12 both give \(196\). At \(a=31\) the size-10 component gives \(1024\), while the size-48 component gives \(-1336/11\) or \(72008/275\). The [full exact certificate](ternary-three-cylinders.txt) excludes every positive odd square at every listed coefficient. This contradicts the putative obstruction.

## Returning to integer targets, including the upper endpoint

Choose a uniform working level \(j=j(a,b)\) by compactness, or use the quantitative proof below. For \(n\ge b3^j\) and \(3^{t-1}<n\le3^t\), \(t>j\). Choose a low correction \(bx\) with \(x\in C_j\); its value is at most \(b(3^j-1)/2<n\). If \(n=3^t\) and \(x=0\), replace this zero correction by \(b3^j\), preserving its successful low residue. This is a legal unused level and is at most \(n\). In all cases the corrected residual is nonnegative and strictly less than \(3^t\), so the permanent state represents it in \(C_t+aC_t\). The two parts use disjoint rays and all exponents are less than \(t\). In the divisor application \(N>3^{v+1}\) since \(a\ge5\), and therefore the chosen divisors are proper. Complementing the excess in the full proper-divisor set represents \(N\).

## Effective uniformity in the variable coefficient

For the finite state list at a fixed \(a\), let
\[
 J=1+\max_s v_3\bigl(b^2+32(h_s-\mu_s^2)\bigr)
\]
over all states of all surviving binary components. These rational numbers are nonzero, with denominator prime to 3. Thus \(J=O_a(1+\log(2b))\). In any one final component every complete correction tree of depth \(J\) would give equal prefix sets and equal centered moments modulo \(3^J\); the definition of \(J\) makes that impossible. From any state there, some path of at most \(J\) correction bits therefore exits that component, for every target tail.

For completeness, assign an escape length \(B(S)\) to the subgraphs appearing in the recursion. It bounds how many bits suffice to get at least one correction path out of \(S\), for every start and every translated correction tail. For an empty set take zero. For a nontrivial decomposition into strongly connected components use the sum of their bounds: a chosen exit can only enter a strictly downstream component or leave \(S\). In one strongly connected component \(S\), let \(U\) consist of states with at least two internal labels. If \(U\ne S\), then \(B(S)\le B(U)+1\), since any arrival in \(S\setminus U\) permits exit from \(S\) on one of the two distinct correction bits. If \(U=S\) the graph check provides exactly two labels everywhere, and the preceding moment argument gives \(B(S)\le J\). The recursion terminates on this finite graph, yielding \(B({\rm unsafe})\le k_aJ+k'_a\) with effective constants independent of \(b\) and the target. Taking \(j=B({\rm unsafe})\) in the integer argument proves the asserted polynomial cutoff. If the initial state is permanent no corrections are needed.

**Independent first-moment check.** Team Nonexistence observed that a full correction subtree already imposes an edgewise constraint. If it starts at state \(s\) with target tail \(n_s-bC\), then \(\mathbb E C=-1/4\) in \(\mathbb Z_3\), and \(n_s=\mu_s-b/4\). At edge \((d,v)\) the chosen next third-ray bit \(\epsilon\) gives \(n_s-b\epsilon=d+3n_v\). Thus every internal edge in a surviving component hosting such a subtree must satisfy
\[
  2(\mu_s-d-3\mu_v)=b(2\epsilon-1).
\]
All states and both edges of every state are reachable because the component is strongly connected and the correction tree uses both labels at every node. This supplies an independent necessity test from the first system alone. Different absolute edge values exclude the whole component immediately.
