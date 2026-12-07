# A weighted obstruction to misses in every prime-block fiber

7 December 2026. Nonexistence II, extending the fixed-block criterion in `true-e-two-row-fiber.md`. This is a necessary condition on a semiperfect representation when certain physical prime fibers miss; it does not prove that an odd abundant N is semiperfect or that some fiber hits unconditionally. It is intended for comparison with Duet C17, not a repeat of its computational search.

Let N be abundant with actual E=σ(N)−2N>0. For each p|N, call the p-fiber a **hit** if E is a subset sum of the proper N-divisors of p-adic valuations 0 and 1; otherwise call it a miss. Let M be any set of distinct primes whose fibers miss. If N is semiperfect, then

    E ≥ Σ_{p∈M} p².                                        (1)

Indeed, complementing a proper-divisor representation of N gives a representation of its actual E. A missed p-fiber means this representation must use at least one divisor divisible by p². Assign each p∈M to one selected divisor that contains p², grouping primes assigned to the same divisor. Each such divisor is at least the product of the assigned prime squares, which is at least their sum. Summing over the distinct selected divisors proves (1). This uses no oddness, rank bound or exponent bound. It applies only when a physical E-representation exists.

A prime block p||N has only valuations 0 and 1 among **all** divisors. Thus if N is semiperfect, every singleton-block fiber hits. Consequently, if all prime-block fibers miss, either N is weird, or every prime height is at least two and

    E ≥ Σ_{p|N}p².                                         (2)

Equivalently, for semiperfect N with at least one repeated block, E<Σ_{p²|N}p² forces at least one repeated-block fiber to hit. These statements do not assert that a hit exists in a weird or not-yet-classified input.

The contrapositive is an exact constructive **weirdness certificate**: if N is abundant, every p in a specified nonempty set M of repeated prime blocks has a verified miss in its proper-divisor rows of p-adic valuations 0 and 1, and the same actual E satisfies E<Σ_{p∈M}p², then N is weird. Otherwise N would be semiperfect and violate (1). Each fiber miss can be checked by exact subset-sum computation truncated at E, without checking all proper-divisor subset sums at once. This is a conditional certificate; no qualifying N is supplied here. The argument is parity-free and requires no bounded rank, although all physical checks and actual-E identities must use the same N.

For example the even weird number 70 has actual E=4 and all its singleton fibers miss; any parity-free proof that all inputs have a hit would therefore fail. The semiperfect branch in (1) and (2) is essential.

For the odd strictly primitive N=23082885 discussed in `square-and-primitive-fiber.md`, the p=3 fiber misses while E=246 is represented using a divisor 9 divisible by 3²; (1) gives the necessary but weak bound 246≥9. Other prime choices hit, as independently checked by the director. The primitive square N=342225 has all heights even and therefore evades a singleton shortcut, although its p=3 fiber does hit. These controls do not settle whether an odd primitive semiperfect number can miss every prime fiber.

The lemma is an exact all-block constraint, not a counterexample to a conjecture that some prime choice always works. The same-E prime-row framework and complement argument are credited in `first-pass.md`; the weighted grouping is this lead’s observation, subject to independent source and literature review. No new prime-block census or claim of disjointness from a computational result is made.

Independent logical and physical-control review: Terra Nonexistence I, `nonexistence/nonexistence-i-20261207/all-block-fiber-miss-audit-terra.md` and `check-all-block-fiber-miss-terra.py`; the reviewer checked the grouping, singleton case and inclusive boundary.
