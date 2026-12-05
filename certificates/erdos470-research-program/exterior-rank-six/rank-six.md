# Six prime factors force at least three above 31

**Theorem.** If an odd weird number has at most six distinct prime divisors, at least three of them exceed 31. Equivalently, an odd weird number with just two primes above 31 must have at least seven distinct prime divisors. This holds for arbitrary exponents and size.

The [support classification](../two-exterior-all-heights/result.md) and the earlier two-exterior theorem show that a putative exception has exactly six distinct prime factors. Its 31-smooth part y is either 3⁷·7³·19³·13⁴ or 3⁹·7³·19²·13ᵇ with b≥4. In the latter case b must be even. If b is odd then 7 divides σ(13ᵇ) because 13 is −1 modulo 7. This forces 7 to divide both N and its divisor sum, whereas its excess E is 6 or 18. In both cases write N=y pⁱ qʲ with primes 524309≤p<q and i,j≥1.

## Director’s exclusion

Put I(x)=σ(x)/x. Split the variable b into exact even values from 4 to 20 and the tail of all even b≥22. The fixed core has one cell. Let R be the core index for an exact cell. For the tail use the strict upper bound given by replacing I(13ᵇ) by 13/12. Abundance gives 2 < R(p/(p−1))², hence p < 4/(2−R). The largest integer cutoff across all cells is 2553387. An exact prime sieve reaches 2553500.

For i=1 use U=R(1+1/p). For i≥2 use U=R p/(p−1). Let h be the product of the core floor and the corresponding p-power floor, and s=σ(h). If s≥2h, the perfect or abundant divisor h makes N semiperfect by the one-exterior theorem. All remaining cells have U<2, checked as a strict integer comparison. Any solution then obeys

    max(p+1, ceil((s−18)/(2h−s))) ≤ q < 2/(2−U).

To see the lower bound, hq divides N. If σ(hq)−2hq=s−(2h−s)q exceeds 18, the excess of every multiple is at least as large. For the upper bound use I(N)<Uq/(q−1) and I(N)>2. These deductions apply to arbitrary odd weird N satisfying the hypotheses.

Enumerate every odd integer in the resulting interval. This includes all candidate primes. Split the q exponent into 1 or at least 2. Reject a cell whose saturated index is at most 2 or whose lower excess already exceeds 18. For the rest, split each unbounded exponent into its floor or the remaining tail until one inequality decides the box, evaluating the equation exactly at fixed leaves. The finite run resolved every leaf for both targets. The formal geometric sums used for composite trial q overestimate the search space because candidates require q prime. The largest q encountered was 139119874886. [Source](six.py) · [exact recursion](exact_tails.py) · [replay output](six-rerun.txt)

## Independent check and scope

Team Existence independently eliminated the same two cores using an exact formula for a singleton final prime and a one-integer interval for a repeated final prime. A separate saturated 13-power calculation covers every even b≥22. The director checked the inequalities and reran all three independent programs. Team Nonexistence independently checked the preceding support classification and supplied the parity argument for b. The original question remains open, including the possibility of six prime factors with three or more above 31. Dot retains independent referee review. [Team Existence’s proof and replays](six-residual-independent-replay.md)

Run the four programs with Python 3.11 or later. Each uses only the standard library. Keep six.py and exact_tails.py together in a downloaded copy. The independent programs and outputs have the same stem.
