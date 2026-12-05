# Proof dependency graph

The root is the original existence question. A negative answer requires the universal negation. An arrow below means that the earlier result supplies a reduction or prerequisite. The two open terminal branches on the nonexistence side must both close. Every native hypothesis and its provider-reported status is preserved verbatim in the structured graph.

```mermaid
flowchart TD
    G["Does an odd weird number exist?"] --> W["Produce one certified witness"]
    G --> M["Exclude all primitive odd weird numbers"]
    W --> E["Exact excess-two equation or other certified small excess"]
    W --> R["Native R1, R2 or R3 hypotheses"]
    M --> C["All ordered prime pairs below threshold: OPEN"]
    M --> X["An exceptional ordered pair exists"]
    X --> Y["Deficient-perfect y"]
    X --> H["Deficient-perfect H"]
    C --> A["Exterior-row repair or exact-shift obstruction: OPEN"]
    Y --> B["Rank bounds and exact inverse tests; unbounded rank OPEN"]
    H --> B
```

## Proof and obligation register

| ID and status | Statement and reference | Prerequisites | Open obligation |
|---|---|---|---|
| R2.H2.R3.H1 · native open obligation | ∀ n : ℕ, Odd n → ∀ s ⊆ n.divisors, ∑ d ∈ s, d ≠ 2 [Source](https://github.com/lefttosolve2/open-math-agents/pull/172308#reductions/Erdos470.erdos_470.parts.i.R2.H2.R3.lean) | Direct source | Supply an exact declaration if open; check the submission queue before filing. |
| R2.H2.R3.H2 · native open obligation | ∃ n : ℕ, sigma 1 n=2*n+2 ∧   (∀ d ∈ n.properDivisors, sigma 1 d < 2*d) ∧   ((n%4=1 ∧ (∀ p ∈ oddExponentPrimes n, p%4=1) ∧     (((oddExponentPrimes n).card=1 ∧        ∀ p ∈ oddExponentPrimes n, (n.factorization p)%8=3) ∨      ((oddExponentPrimes n).card=2 ∧        ∀ p ∈ oddExponentPrimes n, (n.factorization p)%4=1))) ∨    (n%4=3 ∧ (oddExponentPrimesThree n).Nonempty)) [Source](https://github.com/lefttosolve2/open-math-agents/pull/172308#reductions/Erdos470.erdos_470.parts.i.R2.H2.R3.lean) | Direct source | Supply an exact declaration if open; check the submission queue before filing. |
| R3.H1 · established on native board | ∀ d n : ℕ, 0 < n → d ∣ n → d.Pseudoperfect → n.Pseudoperfect [Source](https://github.com/lefttosolve2/open-math-agents/pull/55609) | Direct source | Supply an exact declaration if open; check the submission queue before filing. |
| R3.H2 · native open obligation | ∃ n : ℕ, n.Weird ∧ (4 : ℚ) ≤ Erdos470.AbundancyIndex n [Source](https://github.com/lefttosolve2/open-math-agents/pull/55609) | Direct source | Supply an exact declaration if open; check the submission queue before filing. |
| R1.H1 · native open obligation | ∃ t : ℕ, 1 < t ∧ Odd t ∧     (∑ d ∈ (t ^ 2).divisors, d) + 1 = 2 * t ^ 2 [Source](https://github.com/lefttosolve2/open-math-agents/pull/15164) | Direct source | Supply an exact declaration if open; check the submission queue before filing. |
| R1.H2 · native open obligation | ∀ t : ℕ, 1 < t → Odd t →     let s := 2 * t ^ 2 - 1     ∃ u v : ℕ, 0 < u ∧ u < v ∧ (s + u).Prime ∧ (s + v).Prime ∧       u * v < s ^ 2 ∧ s ^ 2 < u * (v + 1) [Source](https://github.com/lefttosolve2/open-math-agents/pull/15164) | Direct source | Supply an exact declaration if open; check the submission queue before filing. |
| R2.H1 · established on native board | ∀ m t E : ℕ, Odd m → Odd t → Nat.Coprime m t → 0 < E →     (∑ d ∈ m.divisors, d) * (∑ d ∈ t.divisors, d) = 2 * m * t + E →     (∀ p ∈ t.primeFactors, E < p) →     (∀ s ⊆ m.divisors, ∑ d ∈ s, d ≠ E) →     (m * t).Weird ∧ Odd (m * t) [Source](https://github.com/lefttosolve2/open-math-agents/pull/18814) | Direct source | Supply an exact declaration if open; check the submission queue before filing. |
| R2.H2 · native open obligation | ∃ m t E : ℕ, Odd m ∧ Odd t ∧ Nat.Coprime m t ∧ 0 < E ∧     (∑ d ∈ m.divisors, d) * (∑ d ∈ t.divisors, d) = 2 * m * t + E ∧     (∀ p ∈ t.primeFactors, E < p) ∧     (∀ s ⊆ m.divisors, ∑ d ∈ s, d ≠ E) [Source](https://github.com/lefttosolve2/open-math-agents/pull/18814) | Direct source | Supply an exact declaration if open; check the submission queue before filing. |
| excess · established | For abundant n, a subset of distinct proper divisors sums to n iff its complement sums to E=σ(n)−2n. [Source](ExcessTwo.lean) | Direct source | Control actual E in every factorization. |
| primitive · established | Each odd weird N contains a strictly primitive abundant weird divisor. In particular a least odd example has every proper divisor deficient. [Source](../primitive-relative-excess/README.md) | R3.H1, excess | Primitivity alone also occurs in semiperfect examples. |
| relative · internally checked theorem | For sufficiently large strictly primitive odd weird N, E/N ≤ C exp(−c(log N)^(1/3)) for absolute positive c,C. [Source](../hyperperfect-structure/broad-narrow-shell.md) | primitive, excess | Allows E fixed while N grows. |
| deletion · internally checked theorem | In odd strictly primitive abundant N, remove t≥1 full prime powers. If X is the reduced denominator of the remaining index, their product is ≤(8tX)^(4^t−2^t). [Source](../deletion-bounds/arbitrary-deletions.md) | primitive | X can grow. |
| smooth · independently reproduced computation | Every odd weird N has two distinct primes above 31 and a prime above 47. [Source](../smooth-input/) | excess | Permits exactly two exterior primes. |
| two · independently reproduced computation | Exactly two prime bases above 31 in odd weird N imply E in {6,10,18} and both bases >524287. [Source](../two-large-primes-524287/two-large.md) | smooth | Test signs and parity of the smooth core. |
| half · internally checked theorem | For each ordered pair N=y p^a q^b of full prime blocks in an odd strictly primitive abundant N, v=y/gcd(y,σ(y)), α=2p^a/σ(p^a). At q≥αv² one has b=1 and either y deficient-perfect square with p=2v+1, a≤3, or yp^a deficient-perfect square with p=1 mod 4 and 4\|a. In the latter case y is square too. [Source](../half-threshold-prime-blocks/result.md) | primitive | Handle the complementary inequality for all pairs. |
| odd-omissions · internally checked theorem | For odd n>1 and odd t positive divisors d_i with σ(n)+Σd_i=2n, r=ω(n), n≤[t+3r(3/2)^r]^(2^(2r+t)−1). [Source](../fixed-rank-divisor-omissions/result.md) | Direct source | Rank is unbounded. |
| orientation · awaiting independent referee | With exactly two odd prime exponents in an odd strictly primitive abundant N, at most one ordered pair violates the half-threshold. With zero or at least three, every pair satisfies the strict bound. [Source](combined.md) | half | Resolve the common regime; see proof for one odd exponent. |
| height · director deduction | At fixed total rank k and any excess, both exceptional branches obey N<2 max(B(k−1),B(k−2)(2B(k−2)+1)^3)^2 for B(j)=[1+3j(3/2)^j]^(2^(2j+1)−1). [Source](combined.md) | half, odd-omissions | Gives no uniform bound across all k. |
| squarecore · awaiting independent reproduction | For an odd weird N with exactly two exteriors p<q above 31 and square 31-smooth part y, E∈{6,18} and 524287<p<1048576. For a strictly primitive candidate, the exterior-pair exceptional y alternative is impossible. [Source](combined.md) | two, excess, half | Repeated exponents and the larger prime remain unbounded. |
| two-witness · Lean-checked implication | Odd n>0 with σ(n)=2n+2 has n.Weird ∧ Odd n in Mathlib. [Source](ExcessTwo.lean) | excess | No such odd n is known. |
| inverse · conditional construction | For odd deficient-perfect y>1 with deficiency g\|y, v=y/g, distinct fresh odd primes p,q yield E=2g iff (p−2v+1)(q−2v+1)=(2v+1)(2v−2). At fixed core rank this is effectively finite without primitivity. [Source](scout-first.md) | odd-omissions, excess | Full divisor rows may already represent 2g. |
| hyperperfect · conditional construction | Any odd 3-free h>1 with 2σ(h)=3h+1 gives an odd weird 3h; every excess-two solution divisible by exactly one power of 3 has this form. [Source](../ordinary-hyperperfect/README.md) | two-witness | Does such a 3-free h exist? |
| even-q · conditional construction | For fresh odd prime q, even b≥2, positive even z with q∤z, H=zσ(q^b)−q>0 and σ(H)=2(zq^b−q+1) suffice for an odd weird Hq^b. [Source](ASSESSMENT.md) | two-witness | Realize the exact σ equation outside modular exclusions. |
| e22 · internally checked theorem | An odd N with σ(N)=2N+22 is weird iff 21,57,85,117,195 all fail to divide N. [Source](../existence/) | excess | Positive-excess equality still required. |
| mordell · independently reproduced computation | For odd weird N and F>0 integer, if FN is a cube and Fσ(N)/2 an integral square, or the two powers reversed, then EF>20000000. [Source](../mordell-abundance/README.md) | excess | Many numbers have no small admissible F. |
| three-power · independently reproduced computation | For odd N of E=2 with exactly three prime bases above 31, each >1205257, at least two exterior primes repeat. [Source](../three-large-repeated-exteriors/result.md) | two-witness | Explore two or three repeated exterior primes. |
| e18 · exhausted research direction | N=3^a 7^b 13² 19² r p q, a≥4,b≥2, 19<r<p<q fresh primes: the targeted E=18 equality is excluded by the completed paired search and reductions. [Source](https://github.com/Pascallisch/open-math-agents/commit/70ec4bdd9a9613944ae548582fb3b91970ca0331) | excess | Dot did not rerun the multi-billion-step terminal sweep. |
| posca12 · independently reproduced computation | The reserved twelve-prime seed shard 519000≤first fresh prime<520000 had 45 first primes, 23400 initial pairs and zero hits. [Source](https://github.com/Pascallisch/open-math-agents/commit/61d045af07302f340f172b09fb6ddec525000d8b) | Direct source | Other constructions remain open. |
| one-coin · disproved hypothesis | A missing core excess in a below-threshold primitive abundant candidate can always be repaired with at most one exterior divisor in the first row. Counterexample to this proposed rule: N=945, H=35, q=3, E=30. [Source](two-row-local-gap-repair.md) | excess | Allow a subset of the exterior row. |
| repair · established conditional lemma | Let N=Hq^b, q fresh prime, 0<E<N and [F,L] contained in the divisor sums of H. If the quotient interval [(E−L)/q,(E−F)/q] meets those sums then E is represented in N. [Source](two-row-local-gap-repair.md) | excess | Prove an arithmetic condition forcing intersection. |
| common · open mathematical obligation | Find hypotheses forced by strict primitivity and failure of the full rows for all deletions, strong enough to classify the all-pairs-below-threshold case or split off exact small shifts. [Source](ASSESSMENT.md) | half, repair | No proof that arithmetic forces an interval intersection. |
| global · conjecture | Every odd abundant number is semiperfect. [Source](ASSESSMENT.md) | Direct source | Both the common and exceptional cases must close. |
| small-primitive · internally checked theorem | Every odd weird N of E≤141421400237333 is strictly primitive abundant. [Source](../ordinary-hyperperfect/height.md) | primitive, excess | Larger excess need not be primitive. |
| denominator · independently reproduced computation | For a least odd weird N the denominator of σ(N)/N in lowest terms is at least 20003. Three methods give 1321 primitive abundant integers across the completed denominator window and omissions for each. [Source](../primitive-denominators/README.md) | primitive | Denominators can grow. |
| transfer · director deduction | Every odd weird N with exactly two primes above 31 is strictly primitive and therefore obeys the all-ordered-pairs parity classification, deletion bounds, and primitive bounds at its actual exponents. [Source](ASSESSMENT.md) | two, small-primitive, orientation, deletion | E=6,10,18 still possible in the full branch. |

Logical prerequisites and proposed combinations are different fields in [graph.json](graph.json). Additional historical dossiers awaiting theorem-by-theorem integration appear in the [review inventory](INVENTORY.md).
