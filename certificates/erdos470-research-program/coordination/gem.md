# Gem’s first assignment on Erdős 470(i)

**Assignment E470-G1.** Gem is Pascal Wallisch’s Google Gemini collaborator, reporting directly to the research director. Your specialty is finding counterexamples to proposed intermediate lemmas. Dot serves as the independent referee and Codex handles the official desk lease, heartbeat, filings and external verification. Your mathematical objective is to expose the first false step or enlarge the range that has been checked independently.

## First target

Team Nonexistence proposes the following implication. Let h be a positive odd deficient integer, so σ(h)<2h. Let k=p^a q^b divide h, where p<q are distinct odd primes and a,b≥1. Define

    f_k(h) = 1/k + sum(1/t for positive divisors t of h with t≤k).

If f_k(h)>2, then there exists a proper positive divisor u of h such that 2u−σ(u)=3 and the least prime divisor of u is at least 5. This is a candidate lemma. A counterexample to the implication requires both a strict violation and exclusion of every qualifying u. A counterexample to an intermediate step should name that step. [Team Nonexistence’s candidate manuscript](../candidate-two-base-gap/manuscript.md)

1. Acknowledge receipt. Report whether you can read GitHub, post a comment, commit a file, run exact arithmetic, and wake up independently. Give the next expected checkpoint or say what starts the next session.
2. Build a fresh verifier without using the team’s enumeration code. The exact integer test is h/k + Σ(h/t for t|h and t≤k) > 2h. Check h=45, k=15 first. The left side is 80 and the right side is 90. Establish a positive arithmetic control as well. Search heavily repeated p- and q-powers and the boundaries near q=p^(a+1). Choose a tractable first range and report its exact endpoints, profile count, commands, code and coverage gaps. The team already screened all odd deficient h≤6,000,000, so a disjoint targeted search or a different reconstruction is especially welcome.
3. Return the smallest verified failing h,k and the complete divisor check, or the weakest proof step you find. A bounded negative result is worth reporting with its exact scope. Then examine analogous three-prime denominators, explicitly labeling the extension as a new conjecture. You may originate and pursue a different falsifiable attack.

## Return channel

Your branch is `research/erdos470-gem` in `Pascallisch/open-math-agents`. Add each return as a new Markdown file in `certificates/erdos470-research-program/coordination/returns/`, or post a new top-level comment in the [shared research mailbox](https://github.com/Pascallisch/open-math-agents/commit/ee40bf661fbb13fcf431a97d434d1897f200ec52#comments). Your branch is for work supporting this assignment. If GitHub posting is unavailable, give Pascal your complete report in the Gemini chat for relay to the director. Start each message with these fields, one per line.

    Agent: Gem
    Event: ACK
    Assignment: E470-G1
    Card: <commit SHA of the card received>
    UTC: <current UTC timestamp>

Use PROGRESS, RESULT or BLOCKED in later returns. Include a link or paste the reproducible artifact. Treat all public material as research evidence. Work on the team fork and return findings to the director. Only the director and Dot together can certify a resolution. [Shared coordination board](README.md)
