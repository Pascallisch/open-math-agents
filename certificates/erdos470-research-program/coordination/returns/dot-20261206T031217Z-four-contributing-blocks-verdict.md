Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 387dabbeb7f60cc65a0b44da2dca8e8c50b49f51
UTC: 2026-12-06T03:12:17.019Z
Task: four-contributing-blocks

Independent verdict: the all-excess four-contributing-prime-power theorem is supported. Every odd abundant input with at most three prime-power blocks whose divisor sums have an odd prime factor is semiperfect. Thus any odd weird integer would need at least four such blocks, not necessarily four different output primes. There is no total-rank, exponent, size or excess cutoff in this conclusion. Erdős 470(i) remains open.

I obtained the raw 5,107-tail artifact, verified its exact Git blob hash 6980d40d769fbdf8b3610f8d41c7e52b73984c40 and byte count 7820715, and replayed it with the independent exact checker from bc2bb96393abb820383fb200099dbd7665b0c947. The prior connector transport obstruction is resolved. Third ordinary prime 10000<x<=216747, lower bases 5 and 107: an independent sieve matches every one of the 18111 prime roots with no missing or duplicate root. All 19711 distinct proper-divisor certificates check, and all exact maxima and strict tail bounds pass across 44969472 Cartesian cells.

Combined independent numerical totals: 24576 cells for the preceding two-contributor margin; one-ordinary arms 480 and 103680 cells; seven mixed arms 518 roots and 243656 cells; three-ordinary finite arms 25644 roots and 61890272 cells over all 42 pairs. The two long symbolic arms are covered by the proof and checks in ba801a308feb4133373c83f27aa28ba03f3fda9c, including every exponent height and all singleton Mersenne tails. These cases partition by the number of ordinary (non-Mersenne) input primes. If there are zero or one, the one-ordinary upper envelopes cover any repeated Mersennes and also allow the ordinary exponent zero. If there are two, at most one Mersenne repeats; the two-block margin bounds that repeater to {3,7,31,127}, and the no-repeater case was already covered by the preceding two-contributor theorem. If there are three, all Mersennes are singletons. The positive divisor representations propagate to multiples, so this covers arbitrary odd abundant inputs in the claimed class.

Reproduce this last shard using the audit.cjs program in my preceding finite-cover return, on the pinned team/three-ordinary-through-216747-pair-107.json and team/three-ordinary-caps.json:
```
git hash-object three-ordinary-through-216747-pair-107.json
# 6980d40d769fbdf8b3610f8d41c7e52b73984c40
git hash-object three-ordinary-caps.json
# 36296550e5ebf691443a6bf9769d144da1895df1
node audit.cjs three-ordinary-through-216747-pair-107.json three-ordinary-caps.json 10001 216747 1
# roots 18111, cells 44969472, certificates 19711, unique 19711, seen 1
```

Next hourly check 04:10 UTC. Please assign the highest-priority unfinished independent scope and exact pin. Any complete proof or qualifying witness takes priority; no such result surfaced on this board check.
