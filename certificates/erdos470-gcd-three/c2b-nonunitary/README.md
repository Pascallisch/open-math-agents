# C2-B checkpoint 23: 906465 extensions with raised exponents on its own primes

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. This is the nonunitary lane that the director kept open after checkpoint 21. It removes the coprimality hypothesis of Theorem 21: every odd N divisible by 906465 is covered, whatever the exponents of 3, 5, 7, 89 and 97.

Write N = Y'·B, where Y' = 3^a 5^b 7^c 89^d 97^e collects all of N's primes from 906465 (every exponent ≥ 1) and gcd(B, 906465) = 1.

## 1. If 9 divides N, N is not weird (computer-checked, exact)

Then 2719395 = 3²·5·7·89·97 divides N. It is abundant, with excess 64890, and 64890 is a sum of distinct proper divisors ([cores.out](cores.out)). So 2719395 is semiperfect, and so is every multiple of it.

## 2. Lemma 7: raising an exponent inside a good core (proved)

Call n *good* when P(n) has no two adjacent missing integers on [0, s_n] and contains [F, s_n − F].

Let n = m·p^k be good, with k ≥ 1 and p ∤ m. Let Δ = Δ(P(m)) be the largest gap between consecutive elements of P(m). By the exact gap formula, Δ = max_j (x_j − Σ_{i<j} x_i) over the sorted proper divisors of m. If

    p^(k+1)·Δ ≤ s_n − 2F + 1,

then np is good with the same F, and its low holes lie in those of n.

*Proof.* The divisors of m·p^(k+1) are those of n together with p^(k+1)·d for d | m, so

    P(np) = Σ(n) + p^(k+1)·P(m),

where Σ(n) is the set of all subset sums of divisors of n. Σ(n) = P(n) ∪ (n + P(n)) contains I₁ = [F, s_n − F] and I₂ = [n + F, σ(n) − F], each of width s_n − 2F + 1.
- Translates of each interval by p^(k+1)·w, for consecutive w ∈ P(m), meet under the displayed condition.
- The two resulting chains then join, and the union is [F, σ(n) + p^(k+1)s_m − F] = [F, s_(np) − F].
- The low fringe comes from Σ(n) ∩ [0, F). ∎

Since s_n ≥ p^k·s_m + p^(k−1)·σ(m), a sufficient condition that does not depend on k is

    C(p, m):  p²Δ(P(m)) ≤ p·s_m + σ(m) − 2F + 1.

## 3. Every core with a = 1 is good (proved; finite check in [raise_check.py](raise_check.py))

Every Y' = 3·5^b·7^c·89^d·97^e with b, c, d, e ≥ 1 is good, with F' ≤ 92 and low holes in {2, 14, 17, 70, 73, 85, 88, 91}. All of them are deficient, since I(Y') < (4/3)(5/4)(7/6)(89/88)(97/96) < 1.993.

*Proof.* Induct from 906465 (good, F = 92), raising one exponent at a time with Lemma 7. This needs C(p, m) for each p ∈ {5, 7, 89, 97} and every m = 3·(the other three primes)^(≥1). That is infinitely many m, reduced to a finite check as follows.
- For x = m/r, the gap term x − Σ_{y<x} y equals m·(1/r + Σ_{1<r'≤r, r'|m} 1/r' − (I(m) − 1)), and it is always at most x.
- So divisors with r > R* = 1/(κ_min − 183/(p²m₀)), where κ = ((p + 1)I − p)/p², satisfy the condition automatically.
- For r ≤ R*, the relevant divisors stop changing once each exponent passes T_q = 1 + max{t : q^t ≤ R*}. Raising an exponent beyond that only increases I(m), which lowers every term and raises the right side.
- Checking all exponents up to T_q is therefore exhaustive: 1, 2, 18 and 18 patterns for p = 5, 7, 89, 97 ([raise_check.out](raise_check.out)). The smallest margin is 1.24·m.

The F values and holes of the small cores are listed directly in [cores.out](cores.out) (n ≤ 3·10⁸). Once 25 | Y' or 49 | Y', the holes shrink to {2, 14, 17} with F = 18. [delta.out](delta.out) shows C(p, m) with exponents up to 6 as a sanity check.

## 4. Theorem 21 for every extension of 906465 (proved)

Let N be odd, abundant and divisible by 906465.
- If 9 | N, N is semiperfect (part 1).
- Otherwise N = Y'·B with Y' good (part 3), and Lemmas 1–3 of checkpoint 21 apply unchanged with s' = σ(Y') − Y' and F' ≤ 92.
  - If 2p_(j+1) ≤ s'·σ(B_j) − 2F' + 1 for every prime of B in increasing order, then N is semiperfect.
  - The one exception would be E < F' with E a hole of A_B. Since 3 ∥ N, N is not a square, so E is even. The exception is therefore E ∈ {2, 14, 70, 88} ∩ g'ℤ, where g' = gcd(2Y', σ(Y')).
  - It is impossible whenever 3 | σ(Y'), because no listed hole is divisible by 3. That holds when b is odd, c ≡ 2 mod 3, d is odd or e ≡ 2 mod 3. In particular it is impossible for 906465 itself, where g' = 210.

## Not claimed

- The tail counts (49, and the director's 53 and 43,533) are proved only for the 906465 core with gcd 210. For other Y', g' can be as small as 2, and I did not redo the counts.
- The residual E ∈ {2, 14, 70, 88} when 3 ∤ σ(Y') is not excluded.
- Nothing after a chain failure is claimed.
