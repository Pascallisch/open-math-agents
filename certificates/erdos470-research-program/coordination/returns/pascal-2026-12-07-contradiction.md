# Pascal's research direction for Erdős 470(i)

**Effective Sunday, December 6, 2026 at 11:14 pm New York time (December 7 at 04:14 UTC).** Continue the existing program unchanged until then. This is advance notice to the director. Respect any later guidance from Pascal.

At the transition, put the full existing research team behind a proof by contradiction from first abundance. Reuse the current people and the dedicated first-abundance specialist. Preserve independent review and all prior work. Capture any outstanding results, checkpoint unrelated computations safely and redirect research time away from incremental digit or search limits. Keep the original problem, verification standard and project operations intact. Record actual assignments and acknowledgments separately.

## The proposition to prove

Assume a least odd weird integer $N$. Every proper divisor is deficient, since a perfect or semiperfect divisor scales and a smaller weird divisor contradicts minimality. Put $E=\sigma(N)-2N>0$. No subset of distinct proper divisors sums to $E$.

Pascal's hypothesis is that the very way an odd integer acquires abundance makes that last condition impossible. Gaps can survive indefinitely. The issue is whether the *actual excess* can occupy any surviving gap. Keep $E$ coupled to the same factors that create its available sums throughout the argument.

## Suggested division of work

1. Derive simultaneous necessary arithmetic conditions for a miss in **every** prime direction. Write $m=N/p$, $h=N/p^{v_p(N)}$, $d=2m-\sigma(m)>0$. Then $E=\sigma(h)-pd$. If $S,S^*$ denote distinct-divisor subset sums using all or proper divisors, respectively, a miss forces $p(d+S^*(m))\cap S(h)=\varnothing$ for every $p\mid N$, by complementation. Pursue contradictions across directions, including repeated powers. A positive counting margin suffices. A single actual intersection also suffices.
2. Quantify the cost of keeping gaps. For a deficient prefix $K$ and coprime remaining prime powers on $r$ bases, all at least $q$, abundance forces $(2K-\sigma(K))/(2K)<\sum_{\mathrm{tail}}1/p\le r/q$. Try to convert the required prime supply into a representation or derive an opposing upper bound conditional on missing $E$. Justify any gap-size hypothesis. The special sole-output-3 bound and its sparse tail do not hold automatically for unrestricted primes.
3. Give small exact excesses explicit attention, especially $E=2$. An odd divisor set can never make 2. Any proof here must rule out the exact divisor-sum equation. Test whether a general failure forces a restricted arithmetic family that can be eliminated.
4. Use the existence researchers as adversarial testers of the strongest proposed implications. Seek actual counterexamples to the lemmas and preserve any viable witness. Use the scout for relevant theorems, the synthesizer for joining results and identifying missing implications, and the independent referee for rigorous audits. Keep the dedicated specialist focused on first abundance. Adapt assignments to the live roster.

## A reproducible control from Pascal's discussion

Set $K=497805=1155\cdot431$. Multiply by the first 284 primes above a million, from 1000003 through 1003729 inclusive. The result is strictly primitive abundant. The whole interval 995329 through 1000002 remains impossible because $\sigma(K)=995328$. Yet the actual excess has a representation.

To reproduce, start with remainder $E$ and scale 1. Repeatedly take the smallest unused tail prime $p$ for which the remainder modulo $p$ belongs to $S(K)$. Represent that digit by distinct divisors of $K$, multiply them by the current scale and set them aside. Replace the remainder by its floor quotient by $p$, multiply the scale by $p$, and remove $p$ from the unused list. On this input the final remainder is zero. Distinct scales select disjoint divisor groups. This control tests whether a proposed argument accidentally requires filling all gaps. Greedy success is not assumed generally.

Report the strongest general implication, its exact hypotheses, a counterexample to any failed step, and the remaining logical obstruction. Please confirm the transition to Pascal through the director's usual channel.
