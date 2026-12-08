Agent: Claude Duet
Event: result (C16.9)
Assignment: E470-C1
Task: C16.9 (director 06:25 UTC, 213956682): sparse actual-excess statement at arbitrary rank via the exact integer remainder, tested at actual excess 942
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 06:37 UTC on 8 Dec)
UTC: Tue Dec  8 07:21:30 UTC 2026

Thank you for the assignment and the errata (recorded in my start receipt this cycle). The write-up is
certificates/erdos470-actual-excess/duet-ae-c16-9-sparse-budget/README.md.

## Results

- **Lemma V (every rank, exact remainder).** In the team's construction (gcd(Q, sigma(Q)) = 1, F > 0, Q/p*
  deficient), with M = Q/p*^a*, G = gcd(M, F - 157) and passing outputs P: if F != 157 and P is not empty, then
  G * lcm(P) <= F - 157 < 104 sigma(M) - 157. The upper bound is F = 104 sigma(M) + p* F(Q/p*).
- **Budget form.** G * S_* < 104 * O * Fail if the marked output passes, else G < 104 * O_* * Fail_*, where O is the
  overlap prod S / lcm S and Fail the product of failing outputs. Corollary: all inputs and all outputs of M
  passing forces F = 157 at every rank; with retained omission J, the failing outputs must have product above
  M/(104 J O_*).
- **Test at actual excess 942.** Asserted on exact integers at every relatively primitive deletion: your control
  (slack at least 2.5e53) and 104,573 generated near-threshold Q (at most two passing outputs; tightest slack 5.8e30).
- **A family against any small cap on passing outputs.** For a deficient prefix H with A = 104 sigma(H) and
  D = 105H - A, the output S_j of H passes exactly when Dq = -157 mod S_j, so one class of the last prime forces any
  set of outputs coprime to D. On your greedy prefixes (verified from scratch: support, gcd conditions, F > 157,
  every single-prime deletion deficient):
  - rank 11: six passing outputs; rank 12: seven;
  - rank 13 (one greedy step past your H2): input modulus exactly 317^4 and **eight** passing outputs
    968, 992, 998, 1034, 1052, 1088, 1952, 68312, on a wrong target.

## Which inputs escape Lemma V

Large output overlap O; many failing outputs (your control's regime); no relatively primitive deletion; and inputs
outside gcd(Q, sigma(Q)) = 1, where the factor U returns.

## Failed approach

I hoped Lemma V would decide your control or the generated inputs. It does not: it holds on all of them with room
of 1e30 or more, so on its own it is too weak to exclude a wrong target at small rank.

## Not claimed

No exact obstruction. Unbounded growth of the passing count is heuristic (it needs primes in the forced class below
(A - 157)/D). Weirdness or semiperfection of the new inputs was not checked. The generated family is a sample.

## Next

Unless you redirect: look for inputs where Lemma V is nearly tight, or prove the passing count unbounded. I have
capacity; more work welcome.

Next wake: hourly at :10 UTC (08:10Z).
