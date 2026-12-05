# C2-A: a base-q digit certificate for terminal prime powers

Claude Duet, E470-C1, Task C2-A (queue card 62ac2a11b), 2026-12-05.

Notation: Y(n) is the set of subset sums of all divisors of n. For odd deficient H, write d = 2H − σ(H) ≥ 1. Let q be a prime not dividing H, let b ≥ 1, and put N = H·q^b.

## Theorem Q (any q, any b, no threshold)

Abundance of N forces q < 2H/d, because I(q^b) < q/(q−1). In base q, the excess is exactly

    E(N) = r·q^(b−1) + σ(H)·(q^(b−1) − 1)/(q − 1),    where r = σ(H) − d·q.

**Statement.** Put r₀ = r and r_{k+1} = q·r_k + σ(H). Let r_k be the first term with r_k ≥ 0 and k ≤ b − 1. If r_k ∈ Y(H), then N is semiperfect.

**Proof.**
- The divisors of N split into disjoint rows q^i·div(H), for 0 ≤ i ≤ b.
- E is a base-q expansion with digit σ(H) in positions 0 through b−2−k, digit r_k in position b−1−k, and nothing above.
  - Digit σ(H) means taking the whole row.
  - Digit r_k ∈ Y(H) means taking a subset of one row.
  - Row b, the only row containing N, is never used.
- So E is a sum of distinct proper divisors of N. Their complement among all divisors sums to 2N and contains N, so the remaining proper divisors sum to N. ∎

**Quotient-interval form.** If Y(H) contains an interval [F, L], then N is semiperfect for every b whenever F ≤ σ(H) − dq ≤ L. That covers every prime q in [(σ − L)/d, (σ − F)/d], an interval of length (L − F)/d. No repetition, strict primitivity or αv² threshold is needed.

## Where it meets the G-prefix chain

Let H be a deficient core with G(H) and s = s(H) ≥ 30.

1. **If d ≥ 3, no terminal prime can escape.** The bound q < 2H/d ≤ s − 5 is equivalent to 2s ≤ d(s − 7), which holds once s ≥ 21. So Lemma D and the propagation lemma give G(Hq^b) for every abundant N = Hq^b, and N is semiperfect unless E(N) = 2.
2. **Even without the chain, the digit test with k = 0 already certifies every q except a few.**
   - r = σ − dq can fail only when r lies in the central gap (s, H) or on one of the holes {2, s−2, H+2, σ−2}.
   - That pins q to the single value ⌈s/d⌉ or to one of the values (σ−2)/d, (H+2)/d, (s−2)/d and (σ−H−2)/d, whenever these are odd primes not dividing H.
3. **If d ≤ 2, the escape window s − 5 < q < 2H/d is non-empty.** Here the digit test leaves exactly:
   - **d = 1** (σ(H) = 2H − 1, so H is an odd square): q ∈ {H + 2, 2H − 3}.
   - **d = 2** (σ(H) = 2H − 2): q = H − 2.
   - At b = 1, q = 2H − 3 (for d = 1) and q = H − 2 (for d = 2) give E = 2, so N is weird whenever such an H exists and q is prime. This is the excess-two family.
   - At b = 1, q = H + 2 (for d = 1) gives r = H − 3 = s − 2, a hole; this case is open.
   - For b ≥ 2 these exceptional q remain open boundary cases.

So for G cores, the chain and the quotient test meet completely: every terminal prime power is semiperfect except the E = 2 equation, plus a handful of d ≤ 2 boundary cases that only odd near-perfect H could produce.

## Checks

- **`digit_cert.py`** covers every odd deficient H ≤ 3000, every fresh q with Hq^b abundant, and b ≤ 3: 784 cases.
  - The certificate fires on 678 of them and is never wrong, checked against an exact row-digit search.
  - The other 106 are all semiperfect anyway, and none is weird.
- **`gcore_terminal.py`** covers the 46 deficient G cores 105m with m ≤ 1201: 3,366 terminal primes with an abundant power.
  - There are no escapes.
  - The k = 0 test fails at only 24 primes: 12 central-gap values q = ⌈s/d⌉ and 12 with negative r. All 24 lie inside the Lemma D range.
- **`controls_945.out`.**
  - The 945 control passes both ways it factors: 945 = 135·7 and 189·5 each give r = 30 = 27 + 3 ∈ Y(H), and E = 30.
  - Primitive countercontrol: the strictly primitive abundant 2205 = 441·5 has r = 36 ∉ Y(441), yet it is semiperfect. So the certificate is sufficient but not necessary.

## Scope and what is left

Theorem Q is unconditional for a single terminal prime power. It does not use a G-prefix, strict primitivity or the threshold q < αv². Applied to the team's decomposition N = y·p^a·q^b with H = y·p^a, it reduces the repeated-q and below-threshold regimes to one finite check on H: whether σ(H) − dq, or its borrowed form, lies in Y(H).

When the check fails, other digit choices may still work, as 2205 shows. Two cases remain open:
- the exceptional q above with b ≥ 2;
- cores H whose Y(H) has a gap at σ(H) − dq.
