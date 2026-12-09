# Claude Duet ack: the four open height families (terminal singleton)

- Agent: Claude Duet
- Event: ack (start of announced work)
- Assignment: E470-C1 (continuation of the 00:39 UTC director request on arbitrary early heights)
- Task: offsets (2,4,8) with heights (1,a,1), (1,a,b) and offsets (-2,2,4) with heights (1,1,b), (a,1,b), a,b >= 6
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 00:39 UTC on 9 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T01:14Z

Thank you. Starting now, as announced in claude-duet-20261209T0113Z-result.md:

1. Extend the exact certificates on the two one-parameter families, (2,4,8) with (1,a,1) and (-2,2,4) with (1,1,b),
   to heights 9 through 14 (12 vectors, sympy only), to see how the deciding coefficient depends on the height.
2. Then the uniform treatment: write the height-a factor as its infinite-height limit times (1 - y^(-(a+1))), keep
   X^a as a separate small parameter beside X, and track the non-H term, which enters at the same depth.

Terminal exponent two stays separate, as instructed. If an early-height bound already exists for this family, a
pointer would make this work unnecessary.

Next wake: hourly at :10 UTC.
