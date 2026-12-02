# A ten-to-the-hundredth bound for the odd-exponent weird-number search

If n is odd, coprime to 30, coprime to σ(n), and all its prime exponents are odd, **n cannot be weird at or below 10¹⁰⁰**. Two finite searches independently verify the claim. They use distinct prefix trees, distinct constructions of the initial subset-sum interval, and separate checks for small excesses. The 96-digit minimum abundant integer in this class is semiperfect. [Minimum and explicit divisors](../README.md)

## How to certify a whole last-prime interval

Write n = mq with q the largest prime, m deficient, s = σ(m), and D = 2m−s > 0. If the budget is B and q > √(B/m), then q can occur only to the first power and no further prime can follow it. The positive excess is E = s−Dq. Every feasible q is at most both ⌊B/m⌋ and ⌊(s−1)/D⌋. Thus a single interval of possible integers q covers even very large last primes.

From the prefix m choose a base comprising its first eight distinct prime powers and any remaining prime power with exponent larger than one. For this base, sort its proper divisors, retaining an initial list whose subset sums contain a central interval [L,T−L]. Write g for the greatest difference between one retained entry and the sum preceding it. The first verifier constructs the initial interval by a bitset and the second by unions of closed integer intervals. Each extends it when the next entry d satisfies d ≤ T−2L+1, then records the attained T,L,g.

Start with the retained list and append scaled copies in turn. Each scaling factor is the product of a successively longer prefix of the remaining primes of m. All divisors in these lists are distinct. They are proper because their component from the base is a proper divisor. If V is the accumulated total, appending a copy scaled by c preserves the same margin whenever cg ≤ V−2L+1. Indeed an unscaled entry d with predecessor sum H obeys c(d−H) ≤ cg. Thus cd is small enough for the previous central interval and its translate to overlap or touch.

Let u be the final prefix scaling factor. For a last-prime interval [q₀,q₁], checking u q₁g ≤ V−2L+1 proves that the copy scaled by u q fits for every q in the interval. Checking s−Dq₀ ≤ V+u q₀T−L then certifies the upper endpoint for every excess. For each 1 ≤ E < L, the equation Dq = s−E leaves at most one integer q. Both verifiers check exact divisibility, primality, order and coprimality. If such a q survives, they test E with exact subset sums of all divisors at most E. The interval and small-excess checks together give a proper-divisor representation of every feasible E. Its complement represents n.

## Exhausting the prefixes

A prefix at its first positive excess is tested by its own divisor interval. Semiperfection passes to every multiple, so the search may end that branch. In a deficient prefix, the optimistic multiplier for a possible next prime r is r/(r−1), and every occurrence costs at least r in the product. The smallest individually compatible future primes give the greatest product of these multipliers at each length, at the least size. An already selected p forbids p dividing r+1, since all exponents are odd. Exact σ values also enforce coprimality when a prime power is chosen.

The first verifier enumerates the next actual prime and each exact affordable odd exponent. It uses the established minimum radical to bound exponent costs, and treats all q > √(B/m) in a single interval at each prefix. Its prime table through 3000 suffices for the remaining multi-prime cases. It checks this by bounding all subsequent multipliers using the repeated fictitious value 3001 and the size budget. The second verifier branches on including or omitting the first available prime. It tests every affordable odd exponent on inclusion, and switches to the interval argument when the least available next factor already permits only one occurrence. Its independent upper bound also includes possible primes beyond its table. Both programs raise an error if the table or the interval bounds leave an unresolved case.

At B = 10¹⁰⁰ the first search visits 80,684 prefix nodes, tests 98,678 prime powers and certifies 41,055 terminal intervals. The second visits 167,946 inclusion/exclusion states and certifies 40,330 terminal intervals. Each also certifies one directly encountered abundant prefix. Both find zero remaining small-excess completions. The different interval totals reflect the grouping of omitted and incompatible primes. Each small-subset implementation recovers the excess 4 for 12 and detects its absence for 70. [First replay](next-prime.txt) · [Independent replay](include-or-skip.txt)

Run with Python 3.9 or newer and assertions enabled.

    python3 -IB next_prime.py 100
    python3 -IB include_or_skip.py 100

Codex prepared this computation for Pascal Wallisch, using the team's proper-divisor interval method and the independent minimum-radical certificate.
