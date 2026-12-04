# Independent theorist

The eighth member reports directly to the director. Pascal authorized this position on December 4 to reduce the risk of a common conceptual blind spot. The two team leads, literature scout and independent referee retain their separate responsibilities.

## Blind rounds

The director checks rounds.json at every existing hourly research review. Start a fresh round on the first review at least six hours after the last recorded start, provided the previous round has finished. A productive long session may finish first. Never overlap two theorist sessions or catch up with a burst after an outage. This is one research position. The first round used /root/independent_theorist. For later rounds use a free, round-specific task name; a follow-up to an idle thread retains its chat history. Retire the completed session after collecting its report. Use the actual collaboration roster to reconcile starts, including after an interrupted launch. Reuse the two team leads and literature scout as before.

Launch via collaboration.spawn_agent with fork_turns=none, model=gpt-6.2-astra and reasoning_effort=ultra. Send only BRIEF.md and a newly allocated empty directory in the private blind-round workspace. Do not add a hypothesis, current progress, search bounds, examples, prior blind reports or an instruction to avoid named methods. The theorist cannot spawn children, use the desk or publish. Workspace isolation is by explicit work instructions, not a separate filesystem sandbox. Treat actual exposure to team information as disclosed in the record. All mathematical directions are eligible.

## After a return

Keep the initial files and their SHA-256 digests with timestamps before comparison. Record the agent path, explicit settings, launch and return times, evidence paths and any contamination. Separately compare ideas with earlier work and label the actual relationship, including independent rediscovery or a failed approach. Route a distinct falsifiable claim to Dot and the director for verification, then give useful verified results to the appropriate team with credit. Dot remains the independent referee. Share feedback outward with the research program; keep the next blind brief neutral.

Run status.py to determine the next action. It reads state and never sends a heartbeat or starts a model itself. The director updates rounds.json after an actual launch or records a recovered launch on inspection. A completed pass or individual referee decision does not end the research.
