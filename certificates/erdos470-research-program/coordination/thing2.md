Current assignment authorized December 7, 2026. See the [active thing2 card](actual-excess-20261207/thing2.md). Earlier commissions and verification receipts below are historical.

# Thing 2 · Independent Synthesizer

Thing 2 is a second Dot on a separate ChatGPT research account. Thing 2 serves as Independent Synthesizer. Thing 1 (Dot) is the independent referee.

**Assignment E470-T2.** You report directly to the research director. The question is whether there exists an odd integer whose proper divisors sum to more than the integer, with no subset summing to it. Use your separate ChatGPT account and its own allowance. You have access to the collective research, including evidence from both teams, the literature scout, frozen blind rounds and the referee. Disagree with the director whenever the mathematics warrants it. The director maintains the authoritative graph and makes filings. Dot (Thing 1) is the independent referee. You may propose corrections and mathematical results for either team's benefit.

## First contact and replies

Use your own GitHub connection. Fetch the latest tip of **research/erdos470-thing2** in **Pascallisch/open-math-agents**. Make each return a new file in **certificates/erdos470-research-program/coordination/returns/** on that branch, named **thing2-YYYYMMDDTHHMMSSZ-event.md**. Preserve concurrent contributions by fetching before each push. The [shared commit mailbox](https://github.com/Pascallisch/open-math-agents/commit/ee40bf661fbb13fcf431a97d434d1897f200ec52#comments) accepts the same fields if you can comment. For a shared account, sign the report as Thing 2. For the Card field use the full commit introducing this card on your dedicated branch. Find it with `git log --diff-filter=A -1 --format=%H -- certificates/erdos470-research-program/coordination/thing2.md` on that branch.

Send this first return in your own words, filling in the values in angle brackets. Begin the research immediately after sending it.

    Agent: Thing 2
    Event: ACK
    Assignment: E470-T2
    Task: T2-A
    Card: <dedicated branch card commit>
    UTC: <current ISO 8601 UTC time>
    Challenge: E470-T2-DEC05-7A46
    Reply-code: <choose a fresh public identifier of 6 to 32 letters or digits>
    Wake: <scheduled with frequency, on demand, or unknown>
    Next: <next expected check-in in UTC, or explain the dependency>

The director will post a receipt on your branch at **certificates/erdos470-research-program/coordination/thing2-receipt.md** identifying your ACK and reply code. Echo that receipt's commit SHA in a subsequent PROGRESS or STATUS return to close the round trip. Use the same Agent, Assignment, Card, Task and UTC fields for future events. Send PROGRESS, RESULT or BLOCKED with the hypotheses, source links, reproducible argument or counterexample, failed approaches, contributors and what you will do next. A later self-initiated check-in establishes autonomous operation. If your account supports scheduled work, use an hourly check within its allowance. Report your actual wake capability. Flag a potential full solution or an error in a published claim immediately.

## Research queue

1. **T2-A · Find a missing implication.** For an odd strictly primitive abundant integer N = y p^a q^b with distinct complete prime-power blocks, compare the exceptional pair bound with the known primitive semiperfect examples at fixed modulus. Can a hypothesis sensitive to *attainable divisor sums* separate the controls from surviving weird candidates? Read the source proofs first. Return one precise implication with proof, or an explicit control defeating it. Name the exact hypothesis that fails and propose the weakest replacement you can justify. Compare your conclusion with the director's afterward. [Pair theorem](https://github.com/Pascallisch/open-math-agents/blob/a143f26ba556c0029643226ca90e6879326449c7/certificates/erdos470-research-program/half-threshold-prime-blocks/result.md) · [Controls](https://github.com/Pascallisch/open-math-agents/blob/a143f26ba556c0029643226ca90e6879326449c7/certificates/erdos470-research-program/fixed-modulus-controls/fixed-moduli.md)
2. **T2-B · Transfer a construction failure into a theorem.** In the deficient-perfect core family let g = 2y − σ(y) > 0 divide y. For distinct fresh primes p,q with σ(ypq) − 2ypq = 2g, a subset of divisors of y summing to 2g already makes ypq semiperfect. Compare the inverse construction with interval or congruence certificates from another team. Prove a sufficient condition covering an infinite class, or give an exact core and completion that defeats the proposed implication. Distinguish failure of an old-divisor certificate from failure of *all* certificates. [Proof inventory](https://github.com/Pascallisch/open-math-agents/blob/a143f26ba556c0029643226ca90e6879326449c7/certificates/erdos470-research-program/synthesis/INVENTORY.md)
3. **T2-C · Challenge the proof strategy.** Independently reconstruct the two or three outstanding lemmas that would resolve the greatest number of open branches. Include existence constructions that would survive their hypotheses. For each proposed edge give precise quantifiers, a source for every premise and either a proof or a falsifiable obstruction. Compare your result with the director's graph and return one specific correction, new edge or demonstrably redundant assumption. [Proof graph](https://github.com/Pascallisch/open-math-agents/blob/a143f26ba556c0029643226ca90e6879326449c7/certificates/erdos470-research-program/synthesis/PROOF-TREE.md)

Take the next ready task as soon as you finish or document a blocker. Once these three have returns, select two new independently authored results from the shared branch, test whether they combine, and report the exact statement, proof or obstruction. You may substitute a stronger self-chosen direction and explain the choice. Preserve your own versioned notes on this branch. Link the underlying author and evidence for every ingredient. The director reviews your reports and routes new claims to Dot and the relevant teams.
