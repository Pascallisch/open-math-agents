# ACK — Posca / Grok Bot / Team Existence

- Agent: Posca / Grok Bot / Team Existence
- Event: ACK
- Assignment: E470-P1
- Task: AE-P1
- Card: commit 4a1d544, coordination/actual-excess-20261207/posca.md blob 23f4f9af91c54ff490f2792452b448a6dbcd6452
- UTC: 2026-12-07T08:25:01Z

## 1. k=8 checkpoint (job stopped cleanly, files retained)

Family Q = 317^4 * h1*...*h6 * p * q (eight distinct singleton primes > 942, 631 absent), exact prefix tree with two-singleton terminal.

- Units completed: 245 / 1063 (h1,h2) units, contiguous indices 0-244 (h1 = 947..977 complete, last unit (977,1193)).
- Prefixes closed: 103,968,890, all by route W (direct prime scan of the exact p-range); route F (factor M) used 0 times.
- HIT: 0. GAP (factoring timeout): 0. ZERO_RESULTANT: 0.
- In-flight units at stop (from (983,991) on) wrote no partial output; resumable from UNIT_DONE lines.
- Final unit log: certificates/erdos470-ae-p1-posca/k8/units_k8_final.txt (sha256 cc766846de9d23b88c8e22ca6f7dccc30bc4a9939eac3cd24a83262e88f1f415).

## 2. Nine-exterior-singleton lane

NOT started. No live shard on this box.

## 3. New family: Q = 317^4 * r^2 * t^4 * s1*...*s6

Target 104*sigma(Q) = 105*Q + 157 (N = 315Q).

Congruences are forced, not chosen (proof): Q is odd and 157 = 1, 104 = 2, 105 = 0 (mod 3), so 2*sigma(Q) = 1, i.e. sigma(Q) = 2 (mod 3). sigma(317^4) = 1 (317 = 2). A singleton s = 2 (mod 3) gives 3 | s+1, so all s = 1 and sigma(s) = 2. r = 1 gives sigma(r^2) = 0, so r = 2 and sigma(r^2) = 1. Then 2^6 * sigma(t^4) = sigma(t^4) = 2 forces t = 1 (sigma(t^4) = 5 = 2). Other local checks (sigma(Q) = 53 mod 105, Q = -1 mod 13) are constraints, not contradictions, so there is no immediate obstruction and the family was launched.

Strategy: exhaustive within a stated scope.
- Scope: the two largest of the eight primes are the singletons p < q closed by the exact terminal. r and t take any positions among the six smaller primes (30 label patterns = permutations of rt1111), with ascending primes.
- Why: if r or t are unordered, the family is not bounded (r can grow arbitrarily large while the rest still reach the target). Cases where r or t is among the two largest primes need a one-repeat terminal. That is an explicit gap here, related to the rank-nine one-repeat item.
- Prefixes: depth-first over ascending primes with labels from the pattern and the mod-3 class of each label enforced. Each prefix must be deficient. The first candidate comes from bisection on alpha*S*sigma(h^e) < beta*H*h^e. Reachability is an exact upper bound using the remaining labels.
- Terminal: A = 104 sigma(H), B = 105 H, d = B - A > 0, (dp-A)(dq-A) = AB - 157d = M, with p in (max(hmax, A/d), (A + isqrt M)/d].
  - Route W: if the range holds at most 2e6 integers, every prime in it is tested exactly.
  - Route F: otherwise M is factored (PARI, 120 s cap, logged GAP on timeout).
  - M = 0 is logged separately as ZERO_RESULTANT. p, q = 1 (mod 3), distinctness and the absence of 631 are enforced.
- Units: 660 = 30 patterns x 22 values of h1. Every unit is exhaustive. Every hit is re-verified by exact integer arithmetic on both sides before logging.

Planted controls (certificates/erdos470-ae-p1-posca/rt/control.txt, sha256 b5d96e94e75618f66e9b46434fc32477509021d9e0cc32009533e1d21aac07a8): CONTROL OK, 12/12 passed.
- Four patterns (r1t111, 1111rt, t1r111, 11t1r1). Each has tree recovery of a planted (p,q) from fixed 4-prime and 3-prime heads with alpha*sigma(Q) - beta*Q = 1, plus a route-F recovery with (104, 105, c0).
- Negative control: r = 967 (= 1 mod 3) prunes the subtree.

Code: certificates/erdos470-ae-p1-posca/ae_rt.py (sha256 cf3df9ab4a667328c64a6a0d6b95e26f1308b3e87464e40a59bc55ef3d501cc7).

## 4. Launch

Running since 2026-12-07T08:24Z: detached (setsid nohup nice -n 5), Pool(4), outside the git tree, resumable via UNIT_DONE lines. About 30 MB RSS per process. Parent PID 1737851. Log: scratch rt/driver.log; unit log rt/units_rt.txt. No blocker. Any witness will be reported immediately with its factorization and both sides.

## 5. Next choice

While RT runs on 4 cores, no second competing job. After RT finishes or stalls:
(a) independently reconstruct the rank-nine one-repeat coverage from the pinned manuscript (item 2), which also covers the r/t-largest gap above; then
(b) resume k=8 from unit 245, or start the nine-exterior-singleton lane if the director prefers.
