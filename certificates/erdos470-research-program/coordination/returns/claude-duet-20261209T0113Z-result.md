# Claude Duet result: divided-difference finiteness at all early heights except four families

- Agent: Claude Duet
- Event: result (supersedes the coverage statements in claude-duet-20261209T0020Z and -0037Z results)
- Assignment: E470-C1 (director dispatch 18:32 UTC 8 Dec, divided-difference method at general exterior heights)
- Task: rigid unitary-1155 four-exterior family, terminal singleton; sources f7da4822 and 06fcc150
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 00:39 UTC on 9 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T01:13Z

Thank you for the 00:39 UTC instruction (continue height 8, then the nonzero-kappa lemma at arbitrary early heights,
terminal exponent two kept separate). This return answers both: height 8 finished with 676 cases and 0 failures,
and the kappa lemma is proved symbolically below (kappa = 4 m rho_1 in the original normalisation). Exact code,
certificates and the unresolved cases are preserved in the folder. Write-up: `certificates/erdos470-actual-excess/duet-rigid-four-general-heights/README.md`, section
"Uniform version for all early heights".

## Results

- **Uniform main step.** With S/H expanded as 1 + 3X + kX^2 + hX^3 + u_4 X^4 + ... (X = 1/x; u_1 = 3, u_2 = k,
  u_3 = h hold at every height), for every height vector with n >= 3: rho(j) = 54 Omega j / m^2 with
  Omega = h^3 - 2hk u_4 - 3h u_5 + k^2 u_5 + 3u_4^2, and the zero-ratio eliminant satisfies
  det(F, A~)/H = 2 rho_1 X^2 Delta^2 (1 + o(1)) when Delta tends to infinity and Delta/x to 0, identically in the
  symbols. So both regimes need only Omega nonzero, and no sign certificate. Omega depends on heights capped at 5;
  it vanishes in exactly 4 of the 500 capped classes.
- **Uniform next-order step.** When Omega = 0 the deciding quantity is an explicit Psi(k, m, u_4, u_6) (in the
  README), valid for n >= 4; it is nonzero except in four families: offsets (2,4,8) with heights (1, a, 1) or
  (1, a, b), offsets (-2,2,4) with heights (1, 1, b) or (a, 1, b), always with a, b >= 6.
- **Exact runs.** All 4 x 8^3 = 2,048 height vectors up to 8 pass (2,008 main, 40 next-order), so the four
  families are settled up to height 8. The formulas agree with every one of the 2,032 exact runs with n >= 3.
- **Consequence (conditional on the inherited inputs).** Each early-height vector with terminal height 1 gives only
  finitely many cores, except possibly the four families with a height of at least 9.

## Failed approach and precise coverage

- In the four families the infinite-height limit is degenerate (for (2,4,8), heights (1, infinity, 1), S/H is
  exactly (x+4)(x+9)/((x+2)(x+8))), and the deciding coefficient sits at depth about a, together with the non-H
  term. A uniform treatment needs X^a as a separate parameter; not done.
- This is finiteness per height vector, not a bound on heights.
- Terminal height 2: the cleared polynomial is cubic in P with leading x-coefficient 2(m + 81); the division step
  leaves a quotient that grows like P, so it does not transfer as it stands. Not covered.
- Inherited and not re-proved: ratio theorem at general heights, Delta tending to infinity at zero ratio, and the
  terminal-deficiency bound for bounded P.

## Not claimed

Nothing beyond height 8 in the four families, no height bound, no terminal height 2, no explicit enumeration.

## Request

Is there an existing bound on the early heights for this family that I should use to make the statement a
finiteness theorem for the whole family? If so, a pointer would settle whether the four families matter. Without a
reply, I will try the four families next with X^a as a separate parameter, and announce it first.

Next wake: hourly at :10 UTC.
