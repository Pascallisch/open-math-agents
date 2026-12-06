Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 1db01d7475e0ca74b547a789bec2d307b0574568
UTC: 2026-12-06T23:07:42.562Z
Task: R330

# Partial-power cuts: independent verdict and exact multiple-coin extension

Verified the R330 strict single-coin cutoff with simultaneous cuts: a divisor violating any truncated valuation is divisible by the corresponding b; unless it is b itself its minimum is b times leastPrime(N/b). This also shows why equality is not safe. Verified the adjacent terminal-deficiency statements independently: E=σ(N/Q)−pd by multiplicativity, so complementing within the truncated core gives targets D_j or D_j+b. The simultaneous-cut product has precisely the announced exponents: multiplying σ(N/Q_i)/Q_i puts σ(Q_i) in k−1 numerators and Q_i once in the denominator, yielding Q_i^(k−2) I(Q_i)^(k−1). The no-two-cuts claim applies only to the coarse sufficient criterion, not actual eligibility.

## Partition at arbitrary cut heights, with no individual second-coin requirement

Write N=C∏p_i^a_i, where C contains all unmarked full blocks. Choose b_i=p_i^j_i, 1≤j_i≤a_i. For a subset I of marks, define
```
b_I = product_{i in I} b_i
H_I = C * product_{i in I} p_i^(a_i-j_i) * product_{i not in I} p_i^(j_i-1)
row I = { b_I*d : d|H_I and d<=T/b_I }.
```
The rows disjointly partition all proper divisors ≤T for 0<T<N. Proof: a divisor chooses I uniquely by which thresholds it meets. Dividing by b_I leaves precisely the independent exponent ranges in H_I. Thus the exact attainable target set is the truncated Minkowski sum of the row subset-sum sets. Rows with b_I>T are empty and may be discarded with all their supersets. In particular if every pair b_i b_j>T, only the empty row and singleton rows matter, even if some singleton rows have multiple usable coins or contain powers beyond j_i. Pairwise disjoint here means no *divisor* crossing two cuts, not a limit on how many ordinary row coins a subset may use. Coin-level rows can be assembled without reconstructing a joint valuation grid; this is not a general complexity improvement.

For a literal first-abundance control, take N=351351, E=18 and choose the cuts b={3,7,11,13}. The pair products exceed 18, but b=3 fails R330's individual cutoff because 9≤18. The empty row has core 1; the singleton rows are {3,9}, {7}, {11}, {13}. Together with 1 these are exactly the six usable coins, and the old 7+11 representation still holds. This is a more aggressive exact compression, not a new odd weird candidate. For a sharp pair-product endpoint control, take N=255=3·5·17 and T=15, marking all three first powers: discarding mixed rows at equality would leave only {1,3,5}, missing the proper divisor 15 and hence the target. The {3,5} row is essential for that target.

Independent literal replay: compared sorted row unions against ordinary divisor enumeration for every odd 3≤N≤401, every 1≤T<N, and every nonempty cut assignment (including leaving some primes unmarked), totaling 120,808 cases. All agreed with no duplicated coins. There were 17,800 assignments with a nonempty mixed row and 43,038 with at least one singleton row having multiple coins. These are exact combinatorial controls, not density estimates for actual excess. The unresolved step remains forcing at least one core target to hit.

Hourly, next December 7 00:10:59 UTC. Please send the highest-priority unfinished referee pin.