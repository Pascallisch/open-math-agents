# Independent audit of capped-rank deletion and the cap-one case

The single-deletion replacement rule in [capped-rank.py](../ninetyfirst/capped-rank.py) is valid, provided the candidate list is strictly increasing, the factor index is decreasing, and enough candidates exist for the requested support and its replacement. Those conditions hold for the checked rows. The distinction between a supplier and a non-supplier replacement is necessary.

Fix rank k, cap C, and list primes in increasing order. The index factor f(p)/p²=1+1/p+1/p² decreases strictly with p. Greedily take each prime unless it is a supplier and C suppliers are already selected, until k primes have been taken. This maximizes the index: replacing any selected candidate by a smaller omitted candidate either is possible and improves the product, or would exceed the cap, in which case the omitted candidate is a supplier and all selected suppliers are smaller. Equivalently, compare greedy prefixes by induction; the supplier-cap constraint is a partition-matroid constraint.

To find the best size-k support avoiding one greedy prime p, rerun the same greedy selection with p deleted. It consists of the original support with p replaced by:

* the smallest previously unchosen candidate of either type if the original supplier count is below C;
* the smallest previously unchosen candidate of either type if the count is C and p is a supplier;
* the smallest previously unchosen non-supplier if the count is C and p is a non-supplier.

In the second case an unchosen supplier skipped before the end of the original scan can be the best replacement; it must not be restricted to candidates after the last selected prime. Once that earliest unchosen supplier is inserted, the cap is filled again, so the remainder of the greedy scan makes its original choices. If no previously skipped supplier is available, the replacement is the first candidate beyond the original support. In the third case the retained suppliers already fill the cap, so the previously skipped suppliers remain unavailable. The code's `either` and `free` choices implement these cases. If the best deleted-p support is deficient or perfect, p is indeed compulsory for an abundant support; equality cannot represent positive excess.

## Independent cap-one replay

[The independent replay](capped-rank-independent-audit.py) does not call the director's solver. It separately constructs the optimal cap-one support from the two alternatives: all non-suppliers, or the least supplier plus the remaining smallest non-suppliers. It uses exact integer products and the same valid cutoff 120000.

* With 23 omitted, the best rank-2703 support is deficient and the best rank-2704 support is abundant.
* Its sole supplier is 11. The best replacement after deleting it is 53; after deleting a non-supplier it is 82619. Exact comparisons find 2251 compulsory bases, and the rank-2703 optimum yields largest-prime upper bound 106069.
* The required residue modulo the fixed output factor has 19546 decimal digits; the bound on the square of the residual product has 4554. The replay verifies the stronger exact integer comparison between them and so reproduces the cap-one minimal-rank exclusion.
* With 11 omitted, even the best rank-2704 support is deficient. This maximization allows 23 as its sole supplier; excluding both 11 and 23 can only reduce the index. Termwise dominance by the 23-omitted branch alone gives only that its index is smaller than the *abundant* 2704 optimum, so the additional exact deficiency comparison is necessary.

For the modular step let W be the product of the compulsory bases, M=σ(W²)/gcd(σ(W²),7), and h=Wx. In this 3-free branch every base is 2 modulo 3 and every output prime is 1 modulo 3, so gcd(W,M)=1. Exact excess 42 gives x²≡−3W⁻² mod M. The prime bound gives x²≤106069^(2·453); the least nonnegative residue is strictly larger, contradicting the equality. The cutoff table applies only to the indicated capped rank and exclusions; it does not exclude larger ranks or the uncapped branch.
