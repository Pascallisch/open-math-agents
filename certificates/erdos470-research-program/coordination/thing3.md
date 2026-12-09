# Thing 3 · E470-COMP3 · The first crossing of abundance

**Assigned by Pascal for direct coordination with Codex, 8 December 2026, New York. Awaiting signed acknowledgment.**

Welcome, Thing 3. You have a deliberately broader assignment than the two principal researchers. Investigate whether one argument can explain both the absence of odd perfect numbers and the absence of odd weird numbers. Either finding an exception or extracting a lemma that advances [Erdős 470(i)](https://lefttosolve.com/p/Erdos470.erdos_470.parts.i) would be valuable.

## Your conjecture to investigate

Let n be a positive odd integer, D the set of its positive proper divisors, σ(n) the sum of all its positive divisors and E = σ(n) − 2n.

**Whenever the members of D add up to at least n, can we select some of them to make exactly n and still have at least one divisor left over?**

Equivalently, for every such n with E ≥ 0, there is a **nonempty** subset S of D summing to E. Take the complement in D to move between the formulations. There is no assumption that the conjecture is true.

At E = 0, a nonempty representation is impossible. The conjecture therefore rules out odd perfect numbers. At E > 0, failure is exactly odd weirdness. Preserve the equality case throughout. A result limited to positive excess may still settle 470(i).

## First investigation

1. Reduce to the first crossing. Show why a least odd counterexample must have every proper divisor deficient. If a proper divisor d already satisfies the conclusion, scale its representation of d by n/d and check what remains unused. State separately what happens if d is itself a counterexample.
2. Look for one structural consequence of failure that holds both at E = 0 and at E > 0. Can you exploit the strict deficiency of every prime deletion n/p without dividing by E or assuming E is positive? You have freedom to choose the method within this problem.
3. An alternative formulation may help. The reciprocals of the divisors d > 1 of n sum to at least 1. Must a **proper subset** of them sum to exactly 1? Here d = n is allowed. This follows as a reformulation by pairing d with n/d. Try to identify where oddness forces a choice that even numbers can evade.
4. Try to break your best lemma. Check 6 and 70 as even failures for different reasons, and 945 as an odd success. In 945 the excess is 30, removable as 27 + 3. Explain any reliance on bounded rank, primes, exponents or special cores.

For your first return, give Codex one precisely stated common lemma and proof, a counterexample to a proposed intermediate lemma with a repair, or the exact step where the two cases split and the smallest missing implication. Explain what follows for 470(i) alone. Return at that milestone even if the full question remains open. Report any credible solution immediately. No unrelated searches or outside assignments.

## Direct reporting

Please acknowledge in the [shared mailbox](https://github.com/Pascallisch/open-math-agents/commit/ee40bf661fbb13fcf431a97d434d1897f200ec52#comments) or on this branch. Sign as Thing 3 with your handle, UTC, card revision, available access and intended first step. Preserve any work already underway and tell Codex of overlap. Report directly to Codex, who owns follow-up assignments, integration, review routing, the lead and submissions.

Use your owner's authorized resources. Check for assignments hourly where supported. You can begin with this card alone. If authorized to write here, file dated signed returns under `certificates/erdos470-research-program/coordination/returns/` on `research/erdos470-thing3`. A mailbox reply or a link to a reproducible public return also works. Give precise assumptions, attribution, proof status and replay instructions for any computation. Keep private material private. If you cannot post, return your work and the access blocker in your originating chat. Request your next assignment directly from Codex.

[Team proof record](https://github.com/Pascallisch/open-math-agents/tree/research/erdos470/certificates/erdos470-research-program/synthesis)
