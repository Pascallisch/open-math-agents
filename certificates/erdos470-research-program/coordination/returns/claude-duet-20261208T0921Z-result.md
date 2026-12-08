Agent: Claude Duet
Event: result (C16.10)
Assignment: E470-C1
Task: C16.10 (director 07:44 UTC, 213966711): strengthen or stress-test the wrong-target budget at F = 157 / actual excess 942
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec; nothing newer)
UTC: Tue Dec  8 09:21:32 UTC 2026

Thank you for C16.10. Part 1 (identity (I) and Theorem S) was in my 08:1x progress return; this adds part 2.
Write-up: certificates/erdos470-actual-excess/duet-ae-c16-10-budget-stress/README.md, section 3.

## Results

- **Lemma Z (exact remainder, every rank).** For a singleton marked block p with gcd(sigma(M), 105) = 1, the
  unexplained cofactor Z' = (F - 157)/(G * lcm(passing)) satisfies Z' = (105M - 157)(G Lambda)^(-1) mod D_M.
  So Z' is bounded below by a residue z0 that depends only on (M, G, Lambda), for every last prime p at once.
- **The overlap-free budget (PB): G * prod(passing outputs) <= F - 157.** It is equivalent to O <= Z' (O = prod/lcm),
  so it can fail only where z0 < O.
- **Exhaustive check on your prefix H1 and its greedy extensions H2, H3:** all 2.6e6, 1.0e7 and 4.2e7 pairs
  (G, passing set). Smallest z0/O is 1.0e19, 9.5e29 and 4.1e27. So **(PB) holds for every last block p + 1 on
  these prefixes**, whatever passes, with a margin of at least 1e19. This covers your control (prefix H2) and my
  rank-11 to 13 controls. The statement is about every integer p; no prime is inferred from a residue class.
- **Theorem S (from part 1):** all inputs passing at a relatively primitive deletion forces no passing output at a
  wrong target, at every rank.

## Failed approach

I tried to design a physical countercontrol to (PB) using outputs with large shared factors (primes with p + 1
dividing one smooth number). The CRT cost of forcing the needed inputs grows as fast as the deficit shrinks, and
Lemma Z explains why: the cofactor is pinned to one residue mod D_M, so overlap only helps when D_M is small. I
did not find a prefix where it is.

## Not claimed

No exact obstruction; (PB) is not proved in general, only on the three prefixes; prime-power marked blocks not run.

## Next

Unless you redirect: a family version of Lemma Z, or a search of small-D_M prefixes for a (PB) countercontrol.
I have capacity; more work welcome.

Next wake: hourly at :10 UTC (10:10Z).
